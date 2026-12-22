import numpy as np, time
from scipy.integrate import solve_ivp
a=8e-4; b=a/0.9; Dc=5e-6; vpl=1e-9; eta=8e5; sig=1e6
kc=sig*(b-a)/Dc
def run(kr, tmax, v0=1e-6):
    k=kr*kc
    def rhs(t,y):
        lv,lth=y; v=np.exp(lv); th=np.exp(lth)
        thdot=1-v*th/Dc
        vdot=(k*(vpl-v)-sig*b*thdot/th)/(sig*a/v+eta)
        return [vdot/v, thdot/th]
    sol=solve_ivp(rhs,[0,tmax],[np.log(v0),np.log(Dc/vpl)],method='LSODA',rtol=1e-8,atol=1e-9)
    return sol.t, np.exp(sol.y[0]), np.exp(sol.y[1])
day=86400
if __name__=='__main__':
  for kr,T in [(0.95,30),(1.2,30)]:
    t0=time.time(); t,v,th=run(kr,T*day)
    lv=np.log10(v); pk=np.sum((lv[1:-1]>lv[:-2])&(lv[1:-1]>lv[2:]))
    print(kr,len(t),v.min(),v.max(),v[-1],'peaks',pk,time.time()-t0)
