"""E01 extensions; run locally with a licensed Gurobi installation."""
from experiment import DEMAND, COST

MODES = ("piecewise", "fixed", "fixed_severity", "asymmetric", "minimax", "lexicographic")

def solve(mode, capacity=800, demand=DEMAND, weights=None, penalty=10,
          fixed=100, over_penalty=20, caps=None):
    import gurobipy as gp
    from gurobipy import GRB
    if mode not in MODES:
        raise ValueError(mode)
    n = len(demand)
    weights = [1.0]*n if weights is None else list(weights)
    if not n or len(weights)!=n or any(w<=0 for w in weights):
        raise ValueError("positive weights required")
    if min(capacity, penalty, fixed, over_penalty, *demand)<0:
        raise ValueError("nonnegative inputs required")
    if caps is not None and (len(caps)!=n or min(caps)<0):
        raise ValueError("invalid caps")
    with gp.Model(mode) as m:
        m.Params.OutputFlag=0
        m.Params.Threads=1
        m.Params.Seed=42
        x=m.addVars(n, lb=0, name="allocation")
        s=m.addVars(n, lb=0, ub={i:min(demand[i],caps[i]) if caps is not None else demand[i] for i in range(n)}, name="shortage")
        o=m.addVars(n, lb=0, ub=capacity if mode=="asymmetric" else 0, name="excess")
        m.addConstr(x.sum()<=capacity)
        m.addConstrs(x[i]+s[i]-o[i]==demand[i] for i in range(n))
        cost=COST*x.sum()
        weighted=gp.quicksum(weights[i]*s[i] for i in range(n))
        if mode=="piecewise":
            p=m.addVars(n,lb=0)
            for i,d in enumerate(demand):
                if d==0:
                    m.addConstr(p[i]==0)
                else:
                    m.addGenConstrPWL(s[i],p[i],[0,d*.1,d*.3,d],[0,penalty*d*.1,penalty*d*.5,penalty*d*2.6])
            m.setObjective(cost+gp.quicksum(weights[i]*p[i] for i in range(n)))
        elif mode in ("fixed","fixed_severity"):
            z=m.addVars(n,vtype=GRB.BINARY)
            m.addConstrs(s[i]<=demand[i]*z[i] for i in range(n))
            m.setObjective(cost+fixed*gp.quicksum(weights[i]*z[i] for i in range(n))+(penalty*weighted if mode=="fixed_severity" else 0))
        elif mode=="asymmetric":
            m.setObjective(cost+penalty*weighted+over_penalty*o.sum())
        elif mode=="minimax":
            t=m.addVar(lb=0)
            m.addConstrs(t>=weights[i]*s[i] for i in range(n))
            m.setObjectiveN(t,0,priority=2,abstol=0,reltol=0)
            m.setObjectiveN(cost,1,priority=1,abstol=0,reltol=0)
        else:
            m.setObjectiveN(weighted,0,priority=2,abstol=0,reltol=0)
            m.setObjectiveN(cost,1,priority=1,abstol=0,reltol=0)
        m.ModelSense=GRB.MINIMIZE
        m.optimize()
        if m.Status!=GRB.OPTIMAL:
            return {"status":int(m.Status)}
        a=[x[i].X for i in range(n)]
        b=[s[i].X for i in range(n)]
        e=[o[i].X for i in range(n)]
        assert sum(a)<=capacity+1e-5
        assert all(abs(a[i]+b[i]-e[i]-demand[i])<=1e-5 for i in range(n))
        if caps is not None:
            assert all(b[i]<=caps[i]+1e-5 for i in range(n))
        return dict(status="OPTIMAL",allocation=a,shortage=b,excess=e,
                    allocation_cost=COST*sum(a),total_shortage=sum(b),
                    worst_shortage=max(b),violated=sum(v>1e-5 for v in b),runtime=m.Runtime)

def main():
    for mode in MODES:
        for capacity in (800,1000):
            r=solve(mode,capacity)
            assert r["status"]=="OPTIMAL",r
            if mode in ("lexicographic","minimax","asymmetric","fixed_severity","piecewise"):
                assert abs(r["total_shortage"]-(1000-capacity))<1e-4,r
            if mode=="minimax":
                assert abs(r["worst_shortage"]-(1000-capacity)/5)<1e-4,r
            print(mode,capacity,r)
    print("Baseline checks passed.")

if __name__=="__main__":
    main()
