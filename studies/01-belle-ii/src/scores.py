from worlds import *
for code,g,M,U in cases:
 p=get('MAP_sm'+code+'.json')
 m,u,s=point(code)
 x=np.array([p[k][0] for k in H+N]+[(s-1)*20,u])
 a=np.concatenate([p[k] for k in slices])
 base,f,dc,dr=shape(x);b=base*f
 w=np.r_[1,s+u*line(m,g)]
 scale=np.ones(180);scale[sig]=P@w
 mu=agg(b*scale*a)
 z=(1-obs/mu)[ix]
 ga=z*b*scale+(a-1)/st**2
 db=z*scale*a
 h=up@(db*f);l=dn@(db*f)
 gh=.5*(h-l)+dc*(h+l)
 gn=(inc@(db*b))*dr
 gp=design(m,g)@(P.T@((z*a*b)[sig]));gp[0]*=.05
 print(code,'weight',max(w),'folded',max(scale),'u score',gp[1])
 for label,t,y in [('shared',x[:-1],np.r_[gh,gn,gp[0]]+x[:-1]),('gamma',a,ga),('standardized',a*st,ga*st)]:
  print(label,-t@y/(t@t),*[np.linalg.norm(y+r*t)/np.sqrt(len(y)) for r in (0,.25)],max(abs(y+.25*t)))
