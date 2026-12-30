from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
f=np.load(out/'inputs.npz')
E,S,mask=f['E'],f['S'],f['support']
def basis(m,g):
 m=np.array(m)[:,None]
 a=E[:-1]-m*m;b=E[1:]-m*m;d=m*g
 return np.arctan2(d*(b-a),d*d+a*b)/((np.pi/2+np.arctan(m/g))*S)
m=np.sort(np.r_[np.arange(1,48)/10,2.11,2.22,4.78])
def unit(a):return a/np.linalg.norm(a,axis=1)[:,None]
def bank(m,g):return np.c_[np.zeros(len(m)),basis(m,g)]
for u,g in enumerate([.1,.5]):
 np.testing.assert_allclose(basis([.1,2.1,4.5,4.78],g),f['test'][u],atol=1e-11,rtol=1e-10)
rows=[]
for i,M in enumerate(mask):
 n=int(M.sum());w=np.vstack([np.ones(101),bank(m,.1),bank(m,.5)])[:,M]
 def rank(a):
  h=np.linalg.svd(unit(a),compute_uv=False)
  return [sum(h>h[0]*eps) for eps in [1e-6,1e-10,1e-13]]
 # polynomial coefficients in u with SM scale fixed at 1
 x=unit(w);G=x[1:,:,None]*x[1:,None,:];H=x[:1,:,None]*x[1:,None,:]
 a=np.concatenate([np.ones((1,n,n)),H+H.transpose(0,2,1),G])
 b=a[:,*np.triu_indices(n)]
 rows.append([i,n,n*(n+1)//2,*rank(w),*rank(b)])
np.savetxt(out/'ranks.csv',rows,delimiter=',',fmt='%d',header='row,n,full,linear6,linear10,linear13,quad6,quad10,quad13')
print(np.sum(rows,axis=0))
# independent diagonal ambiguity witness: preserve total and all 50 narrow mass marginal polynomials? just anchors
j=np.argmax(mask.sum(1));M=mask[j]
a=bank(m,.1)[:,M]
sub=np.vstack([np.ones(M.sum()),a[::5],a[::5]**2])
v=np.linalg.svd(unit(sub),full_matrices=True)[2][len(sub):]
D=a*a
res=(D@v.T)@v
idx=np.argmax(np.abs(res).sum(1)/D.sum(1))
d=res[idx]/abs(res[idx]).max()
pair=np.array([1+d,1-d])
np.testing.assert_allclose(unit(sub)@d,0,atol=1e-11)
curves=(D@pair.T)/D.sum(1)[:,None]
np.savetxt(out/'anchor.csv',np.c_[m,curves],delimiter=',',header='mass,plus,minus')
np.savez(out/'witness.npz',row=j,weights=pair,anchors=m[::5])
print(j,m[idx],curves[idx],curves[::5].min(),curves[::5].max())

