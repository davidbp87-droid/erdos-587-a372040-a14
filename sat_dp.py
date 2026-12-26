import sys,math,time,itertools
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]);K=int(sys.argv[2])
t0=time.time()
# x_i var = i (2..K). y(i,t) aux id: base + i*(nK+1)+t, i=0..K, t=0..nK
T=n*K; base=K+1
def Y(i,t): return base+i*(T+1)+t
clauses=[]
# y(0,0)=1, y(0,t>0)=0 ; values start at 2: y(1,t)=y(0,t) handled by transitions with x_1 nonexistent
clauses.append([Y(0,0)])
for t in range(1,T+1): clauses.append([-Y(0,t)])
for i in range(1,K+1):
    tmax=min(T,n*i)
    for t in range(T+1):
        if t>tmax:
            clauses.append([-Y(i,t)]); continue
        # y(i-1,t) -> y(i,t)
        clauses.append([-Y(i-1,t),Y(i,t)])
        if i>=2 and t>=i:
            # x_i & y(i-1,t-i) -> y(i,t)
            clauses.append([-i,-Y(i-1,t-i),Y(i,t)])
            # y(i,t) -> y(i-1,t) or x_i ; y(i,t) -> y(i-1,t) or y(i-1,t-i)
            clauses.append([-Y(i,t),Y(i-1,t),i])
            clauses.append([-Y(i,t),Y(i-1,t),Y(i-1,t-i)])
        else:
            clauses.append([-Y(i,t),Y(i-1,t)])
for t in range(2,math.isqrt(T)+1):
    clauses.append([-Y(K,t*t)])
clauses.append([K])  # x_K
top=base+(K+1)*(T+1)
enc=CardEnc.equals(lits=list(range(2,K+1)),bound=n,top_id=top,encoding=EncType.seqcounter)
clauses+=enc.clauses
print(f'n={n} K={K} clauses={len(clauses)} vars~{enc.nv} gen={time.time()-t0:.1f}s',flush=True)
with Cadical195(bootstrap_with=clauses) as s:
    sat=s.solve()
    print(f'SAT={sat} time={time.time()-t0:.1f}',flush=True)
    if sat:
        model=set(s.get_model()); A=[i for i in range(2,K+1) if i in model]
        print('set',A)
        bad=[S for r in range(1,n+1) for S in itertools.combinations(A,r) if math.isqrt(sum(S))**2==sum(S)]
        print('bad',len(bad))
