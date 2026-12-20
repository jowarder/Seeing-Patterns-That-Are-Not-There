import csv,math
from pathlib import Path
rows=list(csv.reader(open(Path(__file__).with_name('trials.csv'),encoding='utf8')))[1:]
assert len(rows)==120
for i in [0,30,60,90,None]:
 g=rows[i:i+30] if i is not None else rows
 n=len(g)
 print(g[0][0] if n==30 else 'Combined')
 a=[r[2:7].count('Yes') for r in g]
 for j,label in enumerate(['Hour','Date','Weekday','Month','Cluster','Other','Any temporal']):
  v=sum(r[2+j]=='Yes' for r in g) if j<6 else sum(t>0 for t in a)
  p=v/n
  if n==30:
   z=1.95996398454
   m=(p+z*z/(2*n))/(1+z*z/n)
   h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
   print(label,v,round(100*p,1),round(100*max(0,m-h),1),round(100*min(1,m+h),1))
  else:print(label,v,round(100*p,1))
 b=sum(int(r[8]) for r in g)
 print('Trials, temporal Yes, all No, any outside cluster, cluster only',n,sum(a),a.count(0),sum('Yes' in r[2:6] for r in g),sum(r[6]=='Yes' and 'Yes' not in r[2:6] for r in g))
 print('Temporal mean, temporal %, other mean, overall mean',round(sum(a)/n,2),round(20*sum(a)/n,1),round(b/n,2),round((sum(a)+b)/n,2))
