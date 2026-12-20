"""Run with Python 3 and NumPy. Run beside trials.csv and osha_sir_locked.csv."""
from pathlib import Path
import sys,csv,datetime as dt,math,re
import numpy as np
root=Path(__file__).resolve().parent
rows=list(csv.reader(open(root/'trials.csv',encoding='utf8')))[1:]
assert len(rows)==120
flags=np.array([r[2:8] for r in rows])
assert set(flags.flat)=={'Yes','No'}
x=(flags=='Yes').astype(int)
other=np.array([int(r[8]) for r in rows])
print('Model, six category totals, temporal total, any temporal, any excluding cluster, cluster only, non-time item total')
for j in [0,30,60,90,None]:
 sl=slice(j,j+30) if j is not None else slice(None)
 if j is not None:
  assert len(set(r[0] for r in rows[sl]))==1 and [int(r[1]) for r in rows[sl]]==list(range(1,31))
 a=x[sl]; any5=a[:,:5].any(1).sum();any4=a[:,:4].any(1).sum()
 print(rows[j][0] if j!=None else 'Combined',a.sum(0),a[:,:5].sum(),any5,any4,any5-any4,other[sl].sum())
dates=[dt.datetime.fromisoformat(r['date']+'T'+r['time']) for r in csv.DictReader(open(root/'osha_sir_locked.csv',encoding='utf-8-sig'))]
assert len(dates)==200 and all(t.year==2024 for t in dates)
day=np.array([t.timetuple().tm_yday-1 for t in dates])
rng=np.random.default_rng(20261218)
B=100000
for k,idx,prob in [(7,day%7,np.bincount(np.arange(366)%7)/366),(12,[t.month-1 for t in dates],np.array([31,29,31,30,31,30,31,31,30,31,30,31])/366),(24,[t.hour for t in dates],np.ones(24)/24)]:
 obs=np.bincount(idx,minlength=k);sim=np.ptp(rng.multinomial(200,prob,B),axis=1)
 print(k,obs,'observed %, mean %, 95th %, fraction >= observed',np.ptp(obs)*k/2,sim.mean()*k/2,np.percentile(sim,95)*k/2,np.mean(sim>=np.ptp(obs)))
def windows(counts,k):
 cs=np.pad(counts.cumsum(axis=1),((0,0),(1,0)))
 return cs[:,k:]-cs[:,:-k]
daily=np.bincount(day,minlength=366)
print('Feb 12-25',daily[42:56].sum(),'daily maximum',daily.max())
widths=[5,7,14]
maxima={k:[] for k in widths}
for _ in range(B//1000):
 d=rng.multinomial(200,np.ones(366)/366,1000)
 for k in widths:maxima[k].extend(windows(d,k).max(1))
for k in widths:
 obs=windows(daily[None,:],k)[0];m=int(obs.max());p=k/366
 fixed=sum(math.comb(200,j)*p**j*(1-p)**(200-j) for j in range(m,201))
 print(k,'max',m,'starts (0-based)',np.where(obs==m)[0],'fixed tail',fixed,'scan tail',np.mean(np.array(maxima[k])>=m))
np.savetxt(root/'scan_maxima.csv',np.column_stack(list(maxima.values())),fmt='%d',delimiter=',',header='days5,days7,days14',comments='')
