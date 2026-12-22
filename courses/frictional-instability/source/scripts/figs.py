import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sim import run, vpl, day
plt.rcParams.update({'font.family':'serif','font.size':9,'mathtext.fontset':'cm','axes.linewidth':0.8})

def vplot(kr,v0,T,fname,title):
    t,v,_=run(kr,T*day,v0=v0)
    fig,ax=plt.subplots(figsize=(3.6,2.7))
    ax.semilogy(t/day,v,'k',lw=1)
    ax.axhline(vpl,color='0.5',ls='--',lw=0.8)
    ax.text(T*0.98,vpl*1.6,r'$v_{pl}$',ha='right',va='bottom',color='0.35')
    ax.set_xlabel('time (days)'); ax.set_ylabel(r'slip rate $v$ (m/s)')
    ax.set_title(title,fontsize=9); ax.set_xlim(0,T); ax.set_ylim(1e-11,1e-3)
    fig.tight_layout(); fig.savefig(fname,dpi=300); plt.close(fig)
vplot(0.95,2e-9,30,'figures/stick_slip.png',r'$k/k_c=0.95$: stick-slip')
vplot(1.2,2e-9,15,'figures/stable_sliding.png',r'$k/k_c=1.2$: stable sliding')

# velocity-step (rigid slider, aging law)
a,b,Dc,fs=0.010,0.015,10e-6,0.6
v1,v2=1e-6,1e-5
segs=[(v1,100e-6),(v2,150e-6),(v1,150e-6)]
th=Dc/v1; d=0.0; D=[];M=[];V=[]
for v,L in segs:
    n=4000; dd=L/n
    for i in range(n):
        # exact aging-law update at constant v over slip increment dd
        th=Dc/v+(th-Dc/v)*np.exp(-dd/Dc)
        d+=dd; D.append(d); V.append(v); M.append(fs+a*np.log(v/v1)+b*np.log(v1*th/Dc))
D=np.array(D)*1e6; M=np.array(M); V=np.array(V)
# insert vertical jumps
fig=plt.figure(figsize=(3.6,5.4))
gs=fig.add_gridspec(4,1,height_ratios=[0.6,1.3,0.45,1.6],hspace=0.08)
ax0=fig.add_subplot(gs[0]); ax1=fig.add_subplot(gs[1],sharex=ax0); ax2=fig.add_subplot(gs[3])
ax0.semilogy(D,V,'k',lw=1); ax0.set_ylabel(r'$v$ (m/s)'); plt.setp(ax0.get_xticklabels(),visible=False)
ax0.set_ylim(5e-7,2e-5)
ax0.text(50,1.5e-6,r'$v^1_{pl}$',ha='center'); ax0.text(175,4.5e-6,r'$v^2_{pl}=10\,v^1_{pl}$',ha='center',va='center',fontsize=8)
ax0.text(325,1.5e-6,r'$v^1_{pl}$',ha='center')
ax1.plot(D,M,'k',lw=1); ax1.set_ylabel(r'$\mu$'); ax1.set_xlabel(r'slip ($\mu$m)')
ax1.set_xlim(0,400); ax0.set_xlim(0,400)
ax1.axhline(fs,color='0.6',ls=':',lw=0.8)
# zoom on first step
m=(D>80)&(D<200)
Dz=D[m]; Mz=M[m]
ax2.plot(Dz,Mz,'k',lw=1.2)
mu0=fs; mupk=fs+a*np.log(10); muss=fs+(a-b)*np.log(10)
ax2.axhline(mu0,color='0.6',ls=':',lw=0.8); ax2.axhline(muss,color='0.6',ls=':',lw=0.8)
ax2.annotate('',xy=(97,mupk),xytext=(97,mu0),arrowprops=dict(arrowstyle='<->',lw=0.8))
ax2.text(94,(mu0+mupk)/2,r'$a\ln\frac{v^2_{pl}}{v^1_{pl}}$',ha='right',va='center')
ax2.annotate('',xy=(185,muss),xytext=(185,mu0),arrowprops=dict(arrowstyle='<->',lw=0.8))
ax2.text(182,(mu0+muss)/2,r'$(a-b)\ln\frac{v^2_{pl}}{v^1_{pl}}$',ha='right',va='center',fontsize=8)
ax2.annotate('',xy=(100,muss-0.006),xytext=(110,muss-0.006),arrowprops=dict(arrowstyle='<->',lw=0.8))
ax2.text(105,muss-0.0075,r'$\sim D_c$',ha='center',va='top')
ax2.set_xlim(80,200); ax2.set_ylim(muss-0.012,mupk+0.006)
ax2.set_xlabel(r'slip ($\mu$m)'); ax2.set_ylabel(r'$\mu$')
for ax in (ax0,ax1,ax2): ax.tick_params(labelsize=8)
fig.subplots_adjust(left=0.2,right=0.96,top=0.98,bottom=0.08); fig.savefig('figures/rate-and-state-friction-intro.png',dpi=300); plt.close(fig)
