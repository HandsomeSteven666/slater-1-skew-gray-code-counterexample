"""Standard-library constructive certificate; no search code imported.

Read finite direction words from dense_seeds.json, check every seed and finite
repair, then reconstruct Construction E and single-copy repairs. All checks
remain enabled under python -OO. Default verifies all four seed families one
step, including a 252124-vertex Q18 cycle. --max-k 2 also checks Q20.
"""
import argparse,hashlib,json
from fractions import Fraction
from pathlib import Path

def need(ok,message):
    if not ok:raise ValueError(message)

def walk(ds,initial=0):
    vertices=[initial]
    for d in ds:vertices.append(vertices[-1]^(1<<(d-1)))
    return vertices

def verify(vs,n,cycle=False):
    need(len(vs)==len(set(vs)),'Repeated vertex')
    need(all(0<=v<1<<n for v in vs),'Outside cube')
    ds=[]
    for a,b in zip(vs,vs[1:]+(vs[:1] if cycle else [])):
        x=a^b;need(x>0 and x&(x-1)==0,'Not a cube edge');ds.append(x.bit_length())
    nd=ds[1:]+(ds[:1] if cycle else [])
    need(all(abs(a-b)==1 for a,b in zip(ds,nd)),'Illegal turn')
    return ds

def forbidden(L,R):
    m=L+R+1;high=sum(1<<i for i in range(L+1,m))
    return [high+sum(1<<i for i in range(L-j,L)) for j in range(1,L+1)]

def check_seed(A,L,R):
    n=L+R+1;ds=verify(A,n)
    need(A[0]==0 and ds[0]==n and ds[-1]==1,'Seed ports')
    need(ds[:R+1]==list(range(n,L,-1)),'Seed prefix')
    need(set(A).isdisjoint(forbidden(L,R)),'Seed forbidden vertex')

def E_step(A,L,R):
    n=L+R+1;upper=1<<(n+1)
    B=([0]+[(v<<1)|upper for v in A]
       +[(v<<1)|1|upper for v in reversed(A)]
       +[(v<<1)|1 for v in A]+[v<<1 for v in reversed(A[1:])])
    verify(B,n+2,True)
    core=B[:-(R-1)] if R>1 else B[:]
    F=forbidden(L,R)
    AP=core+[v<<1 for v in F]+[(F[-1]<<1)|1]
    check_seed(AP,L+1,R+1)
    need(len(AP)==4*len(A)+L-R+2,'E recurrence')
    return AP,B

def run_certificate(rec,max_k):
    m=rec['n'];L=rec['L'];R=rec['R'];s=rec['vertex_count']
    A0=walk([int(c,16) for c in rec['direction_hex']]);check_seed(A0,L,R)
    need(len(A0)==s and L-R+2==0,'Seed count/zero q')
    deleted=rec['deleted_indices'];need(len(set(deleted))==len(deleted),'Duplicate deletion')
    P0=[v for i,v in enumerate(A0) if i not in set(deleted)];pd=verify(P0,m)
    T=rec['connector_vertices'];td=verify(T,m)
    need(P0[0]==A0[0] and P0[-1]==A0[-1] and pd[0]==m and pd[-1]==1,'Repair ports')
    need(T[0]==forbidden(L,R)[-1] and td[0]==1 and td[-1]==m,'Connector ports')
    need(set(P0).isdisjoint(T),'Connector collision')
    need(T[-1] not in set(A0)|set(forbidden(L,R)),'Connector endpoint not persistent hole')
    delta=len(deleted);t=len(T)-1;c=Fraction(s,1<<m);h=2*t-2*m-4-2*delta
    need(delta==rec['delta'] and t==rec['t'] and h==rec['linear_intercept'],'Finite counts')
    doubled=list(reversed(A0))+[v^(1<<m) for v in A0];verify(doubled,m+1)
    rows=[];A=A0
    for k in range(1,max_k+1):
        A,B=E_step(A,L,R);L+=1;R+=1;r=m+2*k
        need(len(A)==s*4**k and len(B)==s*4**k,'Odd family count')
        off=2*s*4**(k-1)+k
        right_inner=sum(1<<j for j in range(m+k,m+2*k-1))
        embed=lambda v:(v<<k)|1|right_inner
        need(A[off:off+s]==[embed(v) for v in A0],'Selected full tile')
        global_deleted={off+i for i in deleted}
        P=[v for i,v in enumerate(A) if i not in global_deleted];pd=verify(P,r)
        need(pd[0]==r and pd[-1]==1,'High repair ports')
        extension=list(range(2,k+1))+[d+k for d in td]+list(range(m+k+1,m+2*k+1))
        S=P+walk(extension,P[-1])[1:];sd=verify(S,r)
        need(sd[0]==r and sd[-1]==r,'Same-high-port result')
        C=S+[v^(1<<r) for v in reversed(S)];verify(C,r+1,True)
        count=c*(1<<(r+1))+2*(r+1)+h
        need(len(C)==count,'Even family formula')
        rows.append({'k':k,'odd_n':r,'odd_path_and_cycle_vertices':len(A),'even_n':r+1,'even_cycle_vertices':len(C),'even_coverage':str(Fraction(len(C),1<<(r+1)))})
    return {'result':'PASS','seed_n':m,'seed_size':s,'density':str(c),'delta':delta,'t':t,'linear_intercept':h,'double_path_n':m+1,'double_path_vertices':len(doubled),'stages':rows}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seeds',type=Path,default=Path(__file__).with_name('dense_seeds.json'));p.add_argument('--max-k',type=int,default=1);p.add_argument('--output',type=Path);a=p.parse_args()
    need(a.max_k>=1,'max-k positive')
    data=json.loads(a.seeds.read_text());results=[run_certificate(r,a.max_k) for r in data['seeds']]
    out={'result':'PASS','seed_file_sha256':hashlib.sha256(a.seeds.read_bytes()).hexdigest(),'checks':results}
    if a.output:a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
