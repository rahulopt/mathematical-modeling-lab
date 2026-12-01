"""Controlled comparison of equivalent bounded disjunctions."""
import argparse
import csv
import math
import random
from pathlib import Path

MODES = (((1,0,8),(0,1,2),(1,1,9)),
         ((1,0,3),(0,1,7),(1,1,8)))
VERTICES = (((0,0),(8,0),(8,1),(7,2),(0,2)),
            ((0,0),(3,0),(3,5),(1,7),(0,7)))
VARIANTS = ("tight_m","loose_m","indicator","hull")

def big_m(mode, row):
    a,b,rhs=row
    return max(0,max(a*x+b*y-rhs for x,y in VERTICES[1-mode]))

def instance(n,seed):
    rng=random.Random(seed)
    return [(rng.randint(3,15),rng.randint(3,15),
             rng.randint(1,8),rng.randint(1,4),rng.randint(1,4))
            for _ in range(n)], 15*n

def validate(data,capacity,solution,tol=1e-5):
    if len(solution)!=len(data):
        return False
    use=0
    for (_,_,_,u,v),(x,y,z) in zip(data,solution):
        if not all(math.isfinite(w) for w in (x,y,z)):
            return False
        mode=round(z)
        if mode not in (0,1) or abs(z-mode)>tol or min(x,y)<-tol or x>8+tol or y>7+tol:
            return False
        if any(a*x+b*y>r+tol for a,b,r in MODES[mode]):
            return False
        use+=u*x+v*y
    return use<=capacity+tol

def build(data,capacity,variant,relax=False):
    import gurobipy as gp
    from gurobipy import GRB
    if variant not in VARIANTS or (relax and variant=="indicator"):
        raise ValueError("Unsupported formulation or relaxation")
    n=len(data)
    m=gp.Model(variant)
    x=m.addVars(n,lb=0,ub=8,name="x")
    y=m.addVars(n,lb=0,ub=7,name="y")
    z=m.addVars(n,lb=0,ub=1,vtype=GRB.CONTINUOUS if relax else GRB.BINARY,name="z")
    for i in range(n):
        if variant=="hull":
            copies=[]
            for k in (0,1):
                w=z[i] if k else 1-z[i]
                a0=m.addVar(lb=0,name=f"x_{k}_{i}")
                b0=m.addVar(lb=0,name=f"y_{k}_{i}")
                m.addConstr(a0<=8*w)
                m.addConstr(b0<=7*w)
                for a,b,r in MODES[k]:
                    m.addConstr(a*a0+b*b0<=r*w)
                copies.append((a0,b0))
            m.addConstr(x[i]==copies[0][0]+copies[1][0])
            m.addConstr(y[i]==copies[0][1]+copies[1][1])
        else:
            for k in (0,1):
                for a,b,r in MODES[k]:
                    lhs=a*x[i]+b*y[i]
                    if variant=="indicator":
                        m.addGenConstrIndicator(z[i],k,lhs,GRB.LESS_EQUAL,r)
                    else:
                        M=big_m(k,(a,b,r))
                        if variant=="loose_m":
                            M=100*max(1,M)
                        m.addConstr(lhs<=r+M*(z[i] if k==0 else 1-z[i]))
    m.addConstr(gp.quicksum(u*x[i]+v*y[i] for i,(_,_,_,u,v) in enumerate(data))<=capacity)
    m.setObjective(gp.quicksum(p*x[i]+r*y[i]-f*z[i] for i,(p,r,f,_,_) in enumerate(data)),GRB.MAXIMIZE)
    m.update()
    return m,x,y,z

def run(n,seed,variant,limit=30):
    import gurobipy as gp
    from gurobipy import GRB
    data,cap=instance(n,seed)
    row=dict(n=n,seed=seed,variant=variant,solver_version=".".join(map(str,gp.gurobi.version())),time_limit=limit,threads=1)
    if variant!="indicator":
        lp,*_=build(data,cap,variant,relax=True)
        with lp:
            lp.Params.OutputFlag=0
            lp.Params.Threads=1
            lp.Params.TimeLimit=limit
            lp.optimize()
            row["lp_bound"]=lp.ObjVal if lp.Status==GRB.OPTIMAL else None
    else:
        row["lp_bound"]=None
    m,x,y,z=build(data,cap,variant)
    with m:
        m.Params.OutputFlag=0
        m.Params.Threads=1
        m.Params.Seed=seed
        m.Params.TimeLimit=limit
        m.Params.MIPGap=0.0001
        m.optimize()
        row.update(status=m.Status,runtime=m.Runtime,nodes=m.NodeCount,
                   variables=m.NumVars,linear_constraints=m.NumConstrs,
                   general_constraints=m.NumGenConstrs,bound=m.ObjBound,
                   objective=None,gap=None,valid=None)
        if m.SolCount:
            solution=[(x[i].X,y[i].X,z[i].X) for i in range(n)]
            row.update(objective=m.ObjVal,gap=m.MIPGap,valid=validate(data,cap,solution))
    return row

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sizes",nargs="+",type=int,default=[20,50,100,200])
    p.add_argument("--seeds",nargs="+",type=int,default=list(range(42,47)))
    p.add_argument("--time-limit",type=float,default=30)
    p.add_argument("--output",default="results.csv")
    a=p.parse_args()
    if min(a.sizes)<1 or a.time_limit<=0:
        p.error("Sizes and time limit must be positive")
    path=Path(a.output)
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="") as f:
        writer=None
        for n in a.sizes:
            for seed in a.seeds:
                for variant in VARIANTS:
                    row=run(n,seed,variant,a.time_limit)
                    if writer is None:
                        writer=csv.DictWriter(f,fieldnames=list(row))
                        writer.writeheader()
                    writer.writerow(row)
                    f.flush()
                    print(row,flush=True)

if __name__=="__main__":
    main()
