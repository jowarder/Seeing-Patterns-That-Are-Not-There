"""Recreate the equal-probability contour. Run montecarlo.py first."""
import numpy as np,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).parent
mc=json.loads((P/'mc_results.json').read_text())
ns=np.unique(np.rint(np.geomspace(20,5000,33)).astype(int).tolist()+[50,100,200,500,1000,2000])
rng=np.random.default_rng(20261220)
def mean(n,k):
 for r in mc:
  if (n,k)==(r['N'],r['K']):return r['mean_pct']
 return np.ptp(rng.multinomial(n,np.ones(k)/k,20000),axis=1).mean()*100*k/n
grid=np.array([[mean(n,k) for n in ns] for k in range(2,25)])
np.savetxt(P/'contour_grid.csv',np.column_stack([ns,grid.T]),delimiter=',',header='n,'+','.join('k'+str(i) for i in range(2,25)),comments='')

from pathlib import Path
import numpy as np, matplotlib as mpl, csv,datetime as dt,json
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.ticker import NullLocator
out=Path(__file__).resolve().parent
src=out
grid=np.loadtxt(src/'contour_grid.csv',delimiter=',',skiprows=1)
dates=[dt.datetime.fromisoformat(r['date']+'T'+r['time']) for r in csv.DictReader(open(src/'osha_sir_locked.csv'))]
N=len(dates)
means={r['K']:r['mean_pct'] for r in json.load(open(src/'mc_results.json')) if r['N']==N}
mpl.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42,'axes.linewidth':.75})
fig=plt.figure(figsize=(10,5.88))
ax=fig.add_axes([.08,.12,.745,.73])
x=np.log10(grid[:,0]);y=np.arange(2,26)
# Extend only the upper plotting margin with independent K=25 reference draws.
rng=np.random.default_rng(20261221)
upper=[np.ptp(rng.multinomial(int(n),np.ones(25)/25,20000),axis=1).mean()*2500/n for n in grid[:,0]]
v=np.vstack([grid[:,1:].T,upper])
levels=[0,15,30,50,75,100,150,250,400]
cols=['#35428a','#4367aa','#5087ba','#72accb','#9dcede','#e9f5dc','#fee6a5','#fda45c']
cm=ListedColormap(cols)
cs=ax.contourf(x,y,v,levels,cmap=cm,norm=BoundaryNorm(levels,len(cols)))
ax.set_xlim(x.min(),x.max());ax.set_ylim(2,25)
ax.set_facecolor('#ffffff')

ticks=[20,50,100,200,500,1000,2000,5000]
ax.set_xticks(np.log10(ticks),[f'{n:,}' for n in ticks]);ax.set_yticks([2,4,7,12,16,20,24])
ax.set_xticks(np.log10([i*10**j for j in range(1,4) for i in range(2,10) if 20<i*10**j<5000]),minor=True)
ax.tick_params(labelsize=9,length=3);ax.grid(ls=':',alpha=.18,color='#666666',lw=.6)
ax.set_xlabel(r'Total number of incidents in dataset, $N$ (log scale)',fontsize=11)
ax.set_ylabel(r'Number of time buckets, $K$',fontsize=11)
fig.text(.452,.946,'Expected range of multinomial bucket counts',ha='center',va='center',fontsize=11,fontfamily='DejaVu Sans')
fig.text(.452,.91,r'(as a percentage of the mean bucket size, $\mu=N/K$)',ha='center',va='center',fontsize=9.5,fontfamily='DejaVu Sans')
for lev,k in [(15,4.1),(30,5.9),(50,8.6),(75,10),(100,13.6),(150,16),(250,20)]:
 c=ax.contour(x,y,v,[lev],colors='black',linewidths=1.35 if lev==100 else .55,linestyles='solid' if lev==100 else 'dashed')
 pts=c.allsegs[0][0];xx=np.interp(k,pts[:,1],pts[:,0]) if pts[0,1]<pts[-1,1] else np.interp(k,pts[::-1,1],pts[::-1,0])
 ax.clabel(c,fmt='%d%%',fontsize=9,inline=True,inline_spacing=3,manual=[(xx,k)])
for k,label,left,top in [(24,'Hourly',835,23.0),(12,'Monthly',720,14.25),(7,'Weekday',720,7.65)]:
 vals=np.bincount([{7:t.weekday(),12:t.month-1,24:t.hour}[k] for t in dates],minlength=k)
 obs=np.ptp(vals)*100*k/N
 assert abs(v[k-2,grid[:,0]==N][0]-means[k])<1e-5
 pt=(np.log10(N),k)
 ax.plot(*pt,'o',ms=9,mfc='white',mec='black',mew=.65,zorder=6,clip_on=False)
 ax.plot(*pt,'o',ms=4.2,color='black',zorder=7,clip_on=False)
 msg=r'$\mathbf{'+label+r'}\ (K='+str(k)+r')$'+'\n'+rf'$\mu={N/k:.1f}$'+'\n'+rf'$E[R/\mu]\approx {means[k]:.1f}\%$'+'\n'+f'Observed {obs:.1f}%'
 ax.annotate(msg,pt,(np.log10(left),top),va='top',ha='left',fontsize=8.5,linespacing=1.04,bbox=dict(boxstyle='square,pad=.23',fc='white',ec='#444444',lw=.55,alpha=.96),arrowprops=dict(arrowstyle='-',lw=.65,color='black',shrinkB=4),zorder=5)
ax.text(np.log10(23),23.95,'Larger ranges',weight='bold',fontsize=7.8)
ax.text(np.log10(4600),3.1,'Smaller ranges',ha='right',weight='bold',fontsize=7.8,color='white')
cb=fig.colorbar(cs,cax=fig.add_axes([.865,.21,.019,.53]),ticks=levels,spacing='uniform')
cb.ax.tick_params(labelsize=9,length=3);cb.ax.set_title(r'$E[R/\mu]$ (%)',fontsize=10,pad=8)
for ext,dpi in [('png',600),('pdf',300),('preview.png',130)]:
 fig.savefig(out/('Figure1.'+ext),dpi=dpi,facecolor='white')




