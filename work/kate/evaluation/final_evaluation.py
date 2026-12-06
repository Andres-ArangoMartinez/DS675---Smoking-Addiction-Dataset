# Run after development-stage configuration is frozen. No tuning on test data.
from pathlib import Path
import json, hashlib, warnings, joblib
import numpy as np, pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.base import clone
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits
D=Path('/content') if Path('/content').exists() else Path('/mnt/data')
O=D/'model_results'; E=D/'test_export'; E.mkdir(exist_ok=True)
Q=D/'final_results'; Q.mkdir(exist_ok=True)
key=['Participant_ID','target_day']; y='Overall_Craving_Score'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((D/'manifest.json').read_text()); freeze=json.loads((O/'frozen_configuration.json').read_text()); G=freeze['groups']
assert G==m['predictor_groups'] and freeze['source_sha256']==m['source_sha256']
rawpath=D/Path(m['source_csv']).name; assert sha(rawpath)==m['source_sha256']
for f,s in m['files'].items(): assert sha(D/f)==s['sha256']
def read(p): return pd.read_csv(p,float_precision='round_trip').set_index(key).sort_index()
F,K,T=read(D/'features.csv'),read(D/'kaggle_features.csv'),read(D/'targets.csv')[y]
assert len(T)==23721 and T.index.is_unique and T.index.isin(F.index).all() and F.index.equals(K.index)
# Construct predictors from origins through day 29 only. Day 30 is not needed.
r=pd.read_csv(rawpath); assert not r.duplicated(['Participant_ID','Day_Number']).any()
raw=r.loc[r.Day_Number<=29].copy().sort_values(['Participant_ID','Day_Number']); g=raw.groupby('Participant_ID')
for b in [y,'Pouches_Per_Day','Daily_Anxiety_Score']:
 for i in range(3): raw[f'{b}_lag{i}']=g[b].shift(i)
 for w in [3,7]:
  for stat in ['mean','std','count']:
   raw[f'{b}_{stat}_{w}d']=g[b].transform(lambda s:getattr(s.rolling(w,min_periods=1),stat)(**({'ddof':0} if stat=='std' else {})))
raw['persistence']=g[y].ffill(); raw['historical_median']=g[y].transform(lambda s:s.expanding().median())
raw['First_Pouch_Minutes']=raw.First_Pouch_Time.str.split(':').str[0].astype(int)*60+raw.First_Pouch_Time.str.split(':').str[1].astype(int)
raw['Craving_Diurnal_Ratio']=raw.Morning_Cravings_Score/(raw.Evening_Cravings_Score+1e-6)
raw['Anxiety_Diurnal_Ratio']=raw.Morning_Anxiety_Score/(raw.Evening_Anxiety_Score+1e-6)
raw['Stress_x_Craving_Peak']=raw.Perceived_Stress_Score*raw.Craving_Intensity_Peak
raw['Sleep_Composite']=raw.Sleep_Quality_Score*raw.Sleep_Duration_Hours
raw['origin_day']=raw.Day_Number; raw['target_day']=raw.Day_Number+1
R=raw.set_index(key).sort_index()
# Compare reconstruction to supplied development exports before using test predictors.
for a,cols in [(F,G['add_both']),(K,G['kaggle_ridge']),(read(D/'history_baselines.csv'),['persistence','historical_median'])]:
 for c in cols:
  if pd.api.types.is_numeric_dtype(a[c]): np.testing.assert_allclose(a[c],R.loc[a.index,c],rtol=1e-8,atol=1e-7,equal_nan=True)
  else: pd.testing.assert_series_equal(a[c].fillna('__MISSING__'),R.loc[a.index,c].fillna('__MISSING__'),check_dtype=False)
S=R.loc[R.index.get_level_values('target_day').isin(range(26,31))]
assert S.index.is_unique and S.groupby(level='target_day').size().to_dict()=={d:1000 for d in range(26,31)}
assert S.persistence.notna().all() and S.historical_median.notna().all()
for name,cols in [('features.csv',G['add_both']),('kaggle_features.csv',G['kaggle_ridge']),('history_baselines.csv',['persistence','historical_median'])]: S[['origin_day']+cols].to_csv(E/name)
tf,tk,tb=[read(E/n) for n in ['features.csv','kaggle_features.csv','history_baselines.csv']]
for a in [tf,tk,tb]: assert a.index.equals(tf.index) and (a.origin_day==a.index.get_level_values('target_day')-1).all() and not np.isinf(a.select_dtypes('number')).any().any()
variants=['reference','add_psychology','add_habits','add_both','kaggle_ridge']; pp={}; trainlog=[]
for v in variants:
 a,b=(K,tk) if v=='kaggle_ridge' else (F,tf)
 # Clone the actual development pipeline; discards all learned preprocessing and coefficients.
 model=clone(joblib.load(O/f'development_{v}.joblib'))
 assert model.named_steps['model'].get_params()['alpha']==(freeze['adapted_ridge'] if v=='kaggle_ridge' else freeze['params'])['alpha']
 with warnings.catch_warnings(record=True) as ws,threadpool_limits(limits=4):
  warnings.simplefilter('always'); model.fit(a.loc[T.index,G[v]],T); pp[v]=model.predict(b[G[v]]); tr=model.predict(a.loc[T.index,G[v]])
 assert not any(issubclass(w.category,ConvergenceWarning) for w in ws)
 trainlog.append(dict(method=v,fit_rows=len(T),train_MAE=mean_absolute_error(T,tr),warnings=' | '.join(str(w.message) for w in ws)))
 joblib.dump(model,Q/f'final_{v}.joblib')
pp.update(training_mean=T.mean(),persistence=tb.persistence,historical_median=tb.historical_median)
pred=pd.DataFrame(pp,index=tf.index); assert pred.shape==(5000,8) and np.isfinite(pred).all().all()
pred.to_csv(Q/'test_forecasts_before_outcomes.csv'); pred=read(Q/'test_forecasts_before_outcomes.csv')
pd.DataFrame(trainlog).to_csv(Q/'final_fit_log.csv',index=False)
# Only now extract and join test targets.
yt=r.loc[r.Day_Number.between(26,30),['Participant_ID','Day_Number',y]].rename(columns={'Day_Number':'target_day'}).dropna(subset=[y]).set_index(key).sort_index()[y]
assert yt.index.is_unique and len(yt)==4930 and yt.index.isin(pred.index).all() and np.isfinite(yt).all()
yt.to_csv(E/'targets.csv'); yt=read(E/'targets.csv')[y]
manifest=dict(stage='test',source_sha256=sha(rawpath),frozen_configuration_sha256=sha(O/'frozen_configuration.json'),target_days=[26,30],prediction_horizon_days=1,predictor_groups=G,forecast_key=key,files={p.name:dict(sha256=sha(p),rows=len(pd.read_csv(p))) for p in E.glob('*.csv')})
(E/'manifest.json').write_text(json.dumps(manifest,indent=2))
joined=pred.join(yt,how='inner'); joined.to_csv(Q/'scored_predictions.csv'); rows=[]; diff=[]; adds=variants[1:4]
for day,a in [('overall',joined)]+list(joined.groupby(level='target_day')):
 for v in pred: rows.append(dict(day=day,method=v,n=len(a),MAE=mean_absolute_error(a[y],a[v]),RMSE=np.sqrt(mean_squared_error(a[y],a[v])),R2=r2_score(a[y],a[v])))
 for v in adds: diff.append(dict(day=day,variant=v,delta_MAE=np.mean(abs(a[y]-a.reference)-abs(a[y]-a[v]))))
err=pd.DataFrame({v:abs(joined[y]-joined.reference)-abs(joined[y]-joined[v]) for v in adds}); sums=err.groupby(level='Participant_ID').sum(); counts=err.groupby(level='Participant_ID').size().reindex(sums.index).to_numpy(); draw=np.random.default_rng(42).integers(0,len(sums),size=(2000,len(sums))); boot=sums.to_numpy()[draw].sum(axis=1)/counts[draw].sum(axis=1)[:,None]; ci=np.percentile(boot,[2.5,97.5],axis=0)
metrics=pd.DataFrame(rows); differences=pd.DataFrame(diff); intervals=pd.DataFrame(dict(variant=adds,delta_MAE=err.mean().values,lower=ci[0],upper=ci[1])); metrics.to_csv(Q/'test_metrics.csv',index=False); differences.to_csv(Q/'test_differences.csv',index=False); intervals.to_csv(Q/'test_bootstrap.csv',index=False); pd.DataFrame(boot,columns=adds).to_csv(Q/'bootstrap_replicates.csv',index=False)
counts_table=pd.DataFrame({'forecastable':pred.groupby(level='target_day').size(),'scored':yt.groupby(level='target_day').size()}); counts_table.to_csv(Q/'test_counts.csv'); print(counts_table); print(metrics.query('day=="overall"').to_string(index=False)); print(differences.to_string(index=False)); print(intervals.to_string(index=False)); print('Participants:',len(sums))
