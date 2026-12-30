from refine import *
g=float(sys.argv[1])
d=np.load('restored'+str(g)+'.npz');m=d['m'];w=d['w']
T,H0,y,a,wt=simulate(m,.1,3500,71245)
np.testing.assert_allclose(w,wt)
b=np.load('domain'+str(g)+'.npz')['z']
z=d['z']
adj=np.minimum(d['aud'][:,2],0)
q=np.maximum(z[:,:,0],b[:,:,0]+adj[:,None])
threshold=q[0].max()
gain=(q[1:].max(1)>threshold)&(z[1:,:,0].max(1)<=threshold)
ids=np.argsort(w*gain)[-24:]+1
pairs=set(zip(ids,q[ids].argmax(1)))|set(zip(*np.where(b[:,:,2]>.003)))|set(zip(*np.where(z[0:1,:,1]>=19.9999)))
rows=[]
for i,j in sorted(pairs):
 D,x=scipy_fit(np.zeros(53),m[j],g,y[i],a[i],True)
 x[-1]=b[i,j,1]/50
 v,c=scipy_fit(x,m[j],g,y[i],a[i],factor=50)
 val=D+adj[i]-v
 rows.append([i,j,m[j],q[i,j],val,val-q[i,j],b[i,j,2],50*c[-1]])
 if b[i,j,2]>.003:q[i,j]=max(z[i,j,0],val)
np.savetxt('expandedcheck'+str(g)+'.csv',rows,delimiter=',',header='index,mass_index,mass,q,scipy,diff,gradient,u')
r=np.array(rows)
print(g,len(rows),'max diff converged',abs(r[r[:,6]<=.003,5]).max(),'flagged',r[r[:,6]>.003])
for mask in [m<=3,m<=3.5,m<=4,m<=4.78]:
 q0=q[0,mask].max();Q=q[1:,mask].max(1)
 v=w*(Q>q0)
 u=w*(z[1:,mask,0].max(1)>q0)
 print('to',max(m[mask]),'obs',q0,'p',v.mean(),v.std()/np.sqrt(len(w)),'delta',(v-u).mean(),(v-u).std()/np.sqrt(len(w)),'fraction new max at cap',np.sum((v-u)*(b[1:,mask,1][np.arange(len(w)),q[1:,mask].argmax(1)]>=999.999))/np.sum(v-u))
np.save('expanded'+str(g),q)
