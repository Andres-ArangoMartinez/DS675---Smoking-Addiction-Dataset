# %%
import pandas as pd, numpy as np, json, hashlib, warnings, itertools, joblib
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from xgboost import XGBRegressor
from threadpoolctl import threadpool_limits
D=Path('/content') if Path('/content').exists() else Path('/mnt/data'); O=D/'model_results'; O.mkdir(exist_ok=True)
m=json.loads((D/'manifest.json').read_text()); G=m['predictor_groups']; key=['Participant_ID','target_day']; y='Overall_Craving_Score'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rawpath=D/Path(m['source_csv']).name
assert sha(rawpath)==m['source_sha256']
for f,s in m['files'].items():assert sha(D/f)==s['sha256'],f
def read(f):return pd.read_csv(D/f).set_index(key).sort_index()
F,K,B=map(read,['features.csv','kaggle_features.csv','history_baselines.csv']); T=read('targets.csv')[y]; M=pd.read_csv(D/'fold_memberships.csv')
for a in [F,K,B,T]:assert a.index.is_unique
assert F.index.equals(K.index) and F.index.equals(B.index) and T.index.isin(F.index).all()
assert (len(F),len(T),len(M))==(23990,23721,45479)
for a in [F,K,B]:assert (a.origin_day==a.index.get_level_values('target_day')-1).all() and not np.isinf(a.select_dtypes('number')).any().any()
assert np.isfinite(T).all() and not M.duplicated(['fold','role']+key).any()
def period(a,l,h):return a.loc[a.index.get_level_values('target_day').isin(range(l,h+1))]
assert len(period(T,2,20))==18789 and len(period(T,21,25))==4932 and F.index.get_level_values('target_day').max()==25
print('Hashes, keys, counts, cutoff passed',flush=True)
# %%
raw=pd.read_csv(rawpath).query('Day_Number<=25').copy()
def reconstruct(r):
 r=r.sort_values(['Participant_ID','Day_Number']).copy(); g=r.groupby('Participant_ID')
 for b in [y,'Pouches_Per_Day','Daily_Anxiety_Score']:
  for i in range(3):r[f'{b}_lag{i}']=g[b].shift(i)
  for w in [3,7]:
   for stat in ['mean','std','count']:r[f'{b}_{stat}_{w}d']=g[b].transform(lambda s:getattr(s.rolling(w,min_periods=1),stat)(**({'ddof':0} if stat=='std' else {})))
 r['persistence']=g[y].ffill();r['historical_median']=g[y].transform(lambda s:s.expanding().median())
 r['First_Pouch_Minutes']=r.First_Pouch_Time.str.split(':').str[0].astype(int)*60+r.First_Pouch_Time.str.split(':').str[1].astype(int)
 r['Craving_Diurnal_Ratio']=r.Morning_Cravings_Score/(r.Evening_Cravings_Score+1e-6);r['Anxiety_Diurnal_Ratio']=r.Morning_Anxiety_Score/(r.Evening_Anxiety_Score+1e-6)
 r['Stress_x_Craving_Peak']=r.Perceived_Stress_Score*r.Craving_Intensity_Peak;r['Sleep_Composite']=r.Sleep_Quality_Score*r.Sleep_Duration_Hours;r['target_day']=r.Day_Number+1
 return r.set_index(key)
R=reconstruct(raw)
for a,cols in [(F,G['add_both']),(K,G['kaggle_ridge']),(B,['persistence','historical_median'])]:
 for c in cols:
  v=R.loc[a.index,c]
  if pd.api.types.is_numeric_dtype(a[c]):np.testing.assert_allclose(a[c],v,atol=1e-7,rtol=1e-8,equal_nan=True,err_msg=c)
  else:assert a[c].fillna('MISSING').equals(v.fillna('MISSING')),c
np.testing.assert_allclose(T,raw.rename(columns={'Day_Number':'target_day'}).set_index(key).loc[T.index,y])
changed=raw.copy()
for c in changed.columns.difference(['Participant_ID','Day_Number']):
 if pd.api.types.is_numeric_dtype(changed[c]): changed.loc[changed.Day_Number>10,c]=999
 elif c=='First_Pouch_Time': changed.loc[changed.Day_Number>10,c]='00:00'
 else: changed.loc[changed.Day_Number>10,c]='__PERTURBED__'
cols=list(dict.fromkeys(G['add_both']+G['kaggle_ridge']+['persistence','historical_median'])); early=period(F,2,11).index
pd.testing.assert_frame_equal(R.loc[early,cols],reconstruct(changed).loc[early,cols])
a=F.loc[F[y+'_lag1'].isna() & F[y+'_lag0'].notna() & F[y+'_lag2'].notna()].iloc[0]; pid,d=a.name; w=raw.loc[(raw.Participant_ID==pid)&raw.Day_Number.between(d-3,d-1),y];np.testing.assert_allclose([w.mean(),w.std(ddof=0),w.count()],a[[y+'_mean_3d',y+'_std_3d',y+'_count_3d']].astype(float));print('Missing history:',pid,d,w.tolist())
a=period(F,2,2).iloc[0];assert pd.isna(a[y+'_lag1']) and pd.isna(a[y+'_lag2']) and a[y+'_count_3d']==1;print('Boundary:',a.name,a[y+'_lag0']);print('Reconstruction checks passed',flush=True)
# %%
# Compact predetermined grid for CPU; grid order breaks exact within-family ties.
grids={'Ridge':[{'alpha':a} for a in [.01,.1,1,10,100,1000]],'Random Forest':[dict(n_estimators=60,max_depth=d,min_samples_leaf=l,max_features=.7) for d,l in itertools.product([6,12,None],[5,20])],'XGBoost':[dict(n_estimators=n,max_depth=d,learning_rate=lr,min_child_weight=5,subsample=.9,colsample_bytree=.9) for n,d,lr in itertools.product([100,250],[2,4],[.03,.1])]}
cat=['Age_Group','Gender','Occupation_Status','Craving_Triggers','Attempted_To_Resist_Craving','Successfully_Resisted','Major_Stress_Event_Today']
def build(f,p,cols):
 c=[x for x in cols if x in cat]; n=[x for x in cols if x not in cat]; steps=[('impute',SimpleImputer(strategy='median'))]
 if f=='Ridge':steps.append(('scale',StandardScaler()))
 pre=ColumnTransformer([('num',Pipeline(steps),n),('cat',Pipeline([('impute',SimpleImputer(strategy='constant',fill_value='__MISSING__')),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))]),c)])
 est={'Ridge':lambda:Ridge(**p),'Random Forest':lambda:RandomForestRegressor(**p,random_state=42,n_jobs=4),'XGBoost':lambda:XGBRegressor(**p,objective='reg:squarederror',tree_method='hist',random_state=42,n_jobs=4)}[f]()
 return Pipeline([('pre',pre),('model',est)])
folds=[];seen=set()
for s in m['counts']['folds']:
 i=s['fold'];fit=pd.MultiIndex.from_frame(M.loc[(M.fold==i)&(M.role=='fit'),key]); val=pd.MultiIndex.from_frame(M.loc[(M.fold==i)&(M.role!='fit'),key]); l,h=s['validation_target_days']; fc=period(F,l,h).index
 assert len(fit)==s['fit_rows'] and len(val)==s['validation_rows'] and max(fit.get_level_values('target_day'))<l and not set(fit)&set(val) and not seen&set(val) and set(val)==set(fc)&set(T.index) and fit.isin(T.index).all();seen.update(val);folds.append((i,fit,val,fc))
assert len(seen)==9888
_,fit,val,fc=folds[0];cols=G['reference'];x=F.loc[fit,cols];pre=build('Ridge',{'alpha':1},cols).named_steps['pre'];pre.fit(x);c=y+'_lag2';j=[a for a in cols if a not in cat].index(c);p=pre.named_transformers_['num'];med=x[c].median();assert np.isclose(p.named_steps['impute'].statistics_[j],med) and np.isclose(p.named_steps['scale'].scale_[j],x[c].fillna(med).std(ddof=0));assert list(pre.named_transformers_['cat'].named_steps['encode'].categories_[0])==sorted(x.Age_Group.unique());changed=F.copy();changed.loc[fc,c]=999;pre2=build('Ridge',{'alpha':1},cols).named_steps['pre'];pre2.fit(changed.loc[fit,cols]);np.testing.assert_array_equal(pre.transform(x),pre2.transform(x));print('Preprocessing passed',med,flush=True)
# %%
def metrics(a,b):return dict(MAE=mean_absolute_error(a,b),RMSE=np.sqrt(mean_squared_error(a,b)),R2=r2_score(a,b))
def score(p,keys):
 a=p.rename('prediction').to_frame().join(T,how='inner').loc[keys];assert len(a)==len(keys);return metrics(a[y],a.prediction)
def train(f,p,a,cols,fit,fc):
 model=build(f,p,cols)
 with warnings.catch_warnings(record=True) as ws,threadpool_limits(limits=4):
  warnings.simplefilter('always');model.fit(a.loc[fit,cols],T.loc[fit]);tr=model.predict(a.loc[fit,cols]);pred=model.predict(a.loc[fc,cols])
 assert np.isfinite(pred).all() and np.isfinite(tr).all() and len(pred)==len(fc)
 return model,pd.Series(pred,index=fc),mean_absolute_error(T.loc[fit],tr),' | '.join(str(w.message) for w in ws),any(issubclass(w.category,ConvergenceWarning) for w in ws)
logs=[];rank=[]
# Fresh run by default. Saved results are separate from this notebook's execution.
resume=[]
cache={(r['stage'],r['family'],r['candidate'],r['fold']):r for r in resume}
def candidate(f,j,p,fs,stage):
 scored=[]
 for i,fit,val,fc in fs:
  r=dict(stage=stage,family=f,candidate=j,fold=i,params=json.dumps(p),fit_rows=len(fit),forecast_rows=len(fc),score_rows=len(val))
  old=cache.get((stage,f,j,i))
  if old is not None and old['status']=='ok':
   path=O/f'{stage}_{f.replace(chr(32),chr(95))}_{j}_{i}.csv'; saved=pd.read_csv(path,float_precision='round_trip').set_index(key).prediction; assert len(saved)==len(fc) and np.isfinite(saved).all() and np.isclose(score(saved,val)['MAE'],old['validation_MAE']); scored.append(saved.loc[val]);logs.append(old);continue
  try:
   _,pred,tr,w,bad=train(f,p,F,G['reference'],fit,fc);path=O/f'{stage}_{f.replace(" ","_")}_{j}_{i}.csv';pred.rename('prediction').to_csv(path);saved=pd.read_csv(path,float_precision='round_trip').set_index(key).prediction;mae=score(saved,val)['MAE'];r.update(train_MAE=tr,validation_MAE=mae,gap=mae-tr,warnings=w,status='warning' if bad else 'ok');
   if not bad:scored.append(saved.loc[val])
  except Exception as e:r.update(status='failed',error=repr(e))
  logs.append(r)
 pd.DataFrame(logs).to_csv(O/'candidate_fold_metrics.csv',index=False)
 if stage=='tuning' and len(scored)==3:
  pp=pd.concat(scored);assert pp.index.is_unique and set(pp.index)==seen;rank.append(dict(family=f,candidate=j,pooled_MAE=score(pp,pp.index)['MAE']))
for f,grid in grids.items():candidate(f,0,grid[0],folds[:1],'trial')
assert all(r['status']=='ok' and (r['fit_rows'],r['forecast_rows'],r['score_rows'])==(8901,3000,2964) for r in logs);print(pd.DataFrame(logs).to_string(index=False),flush=True)
for f,grid in grids.items():
 for j,p in enumerate(grid):candidate(f,j,p,folds,'tuning')
 print('Completed',f,flush=True)
ranks=pd.DataFrame(rank).sort_values(['family','pooled_MAE','candidate']);ranks.to_csv(O/'candidate_ranking.csv',index=False);best=ranks.groupby('family').first();assert set(best.index)==set(grids);print(best,flush=True)
# %%
fit=period(T,2,20).index;fc=period(F,21,25).index;val=period(T,21,25).index; rows=[]
for f in grids:
 j=int(best.loc[f,'candidate']);_,p,tr,w,bad=train(f,grids[f][j],F,G['reference'],fit,fc);assert not bad;p.rename('prediction').to_csv(O/f'outer_family_{f}.csv');rows.append(dict(family=f,candidate=j,train_MAE=tr,**score(p,val)))
pd.DataFrame(rows).to_csv(O/'family_selection.csv',index=False);print(pd.DataFrame(rows),flush=True);s=min(rows,key=lambda r:(r['MAE'],list(grids).index(r['family'])));family=s['family'];params=grids[family][s['candidate']];variants=['reference','add_psychology','add_habits','add_both','kaggle_ridge'];preds={};rows=[]
for v in variants:
 f,p,a=('Ridge',{'alpha':1},K) if v=='kaggle_ridge' else (family,params,F);model,pred,tr,w,bad=train(f,p,a,G[v],fit,fc);assert not bad;preds[v]=pred;joblib.dump(model,O/f'development_{v}.joblib');rows.append(dict(method=v,train_MAE=tr,**score(pred,val)))
preds.update(training_mean=pd.Series(T.loc[fit].mean(),index=fc),persistence=B.loc[fc,'persistence'],historical_median=B.loc[fc,'historical_median'])
for v in ['training_mean','persistence','historical_median']:rows.append(dict(method=v,**score(preds[v],val)))
wide=pd.DataFrame(preds);assert wide.shape==(5000,8) and np.isfinite(wide).all().all();wide.to_csv(O/'outer_predictions.csv');pd.DataFrame(rows).to_csv(O/'outer_metrics.csv',index=False);print(pd.DataFrame(rows),flush=True)
freeze=dict(family=family,params=params,groups=G,adapted_ridge={'alpha':1},seed=42,preprocessing='median numeric; constant categorical; full OHE; Ridge numeric standardization',scoring='unclipped equal row weighting',source_sha256=m['source_sha256'],grids=grids);(O/'frozen_configuration.json').write_text(json.dumps(freeze,indent=2))
# %%
# Separate test export required; deliberately disabled.
RUN_FINAL=False
if RUN_FINAL:
 E=D/'test_export';tm=json.loads((E/'manifest.json').read_text());assert tm['source_sha256']==m['source_sha256'];assert json.loads((O/'frozen_configuration.json').read_text())==freeze
 for name in ['features.csv','kaggle_features.csv','history_baselines.csv']:assert sha(E/name)==tm['files'][name]['sha256']
 tf,tk,tb=[pd.read_csv(E/name).set_index(key).sort_index() for name in ['features.csv','kaggle_features.csv','history_baselines.csv']]
 for a in [tf,tk,tb]:assert a.index.is_unique and a.index.equals(tf.index) and (a.origin_day==a.index.get_level_values('target_day')-1).all()
 assert tf.groupby(level='target_day').size().to_dict()=={d:1000 for d in range(26,31)}
 pp={}
 for v in variants:
  f,p,a,b=('Ridge',{'alpha':1},K,tk) if v=='kaggle_ridge' else (family,params,F,tf);model=build(f,p,G[v]);model.fit(a.loc[T.index,G[v]],T);pp[v]=model.predict(b[G[v]]);joblib.dump(model,O/f'final_{v}.joblib')
 pp.update(training_mean=T.mean(),persistence=tb.persistence,historical_median=tb.historical_median);pred=pd.DataFrame(pp,index=tf.index);assert pred.shape==(5000,8) and np.isfinite(pred).all().all();pred.to_csv(O/'test_forecasts_before_outcomes.csv')
 assert sha(E/'targets.csv')==tm['files']['targets.csv']['sha256'];yt=pd.read_csv(E/'targets.csv').set_index(key)[y];assert yt.index.is_unique and len(yt)==4930 and yt.index.isin(pred.index).all() and np.isfinite(yt).all();joined=pred.join(yt,how='inner');rows=[];diff=[];adds=variants[1:4]
 for day,a in [('overall',joined)]+list(joined.groupby(level='target_day')):
  for v in pred:rows.append(dict(day=day,method=v,n=len(a),**metrics(a[y],a[v])))
  for v in adds:diff.append(dict(day=day,variant=v,delta_MAE=np.mean(abs(a[y]-a.reference)-abs(a[y]-a[v]))))
 err=pd.DataFrame({v:abs(joined[y]-joined.reference)-abs(joined[y]-joined[v]) for v in adds});sums=err.groupby(level='Participant_ID').sum();counts=err.groupby(level='Participant_ID').size().reindex(sums.index).to_numpy();draw=np.random.default_rng(42).integers(0,len(sums),size=(2000,len(sums)));boot=sums.to_numpy()[draw].sum(axis=1)/counts[draw].sum(axis=1)[:,None];ci=np.percentile(boot,[2.5,97.5],axis=0);pd.DataFrame(rows).to_csv(O/'test_metrics.csv',index=False);pd.DataFrame(diff).to_csv(O/'test_differences.csv',index=False);pd.DataFrame(dict(variant=adds,delta_MAE=err.mean().values,lower=ci[0],upper=ci[1])).to_csv(O/'test_bootstrap.csv',index=False)
