"""E01: hard and soft demand constraints with analytical validation."""
import math

DEMAND = [200] * 5
COST = 8
PENALTIES = [0, 5, 8, 10, 50]

def expected(capacity, penalty):
    """Return minimum objective and allowed total allocation interval."""
    upper = min(capacity, sum(DEMAND))
    lo, hi = (0, 0) if penalty < COST else ((upper, upper) if penalty > COST else (0, upper))
    return penalty * sum(DEMAND) + (COST - penalty) * lo, lo, hi

def solve(capacity, penalty=None):
    import gurobipy as gp
    from gurobipy import GRB
    with gp.Model("E01") as m:
        m.Params.OutputFlag = 0
        m.Params.Threads = 1
        m.Params.Seed = 42
        x = m.addVars(len(DEMAND), lb=0, name="allocation")
        m.addConstr(x.sum() <= capacity, name="capacity")
        s = None
        if penalty is None:
            m.addConstrs((x[i] == d for i,d in enumerate(DEMAND)), name="demand")
            m.setObjective(COST*x.sum(), GRB.MINIMIZE)
        else:
            s = m.addVars(len(DEMAND), lb=0, name="shortage")
            m.addConstrs((x[i]+s[i] == d for i,d in enumerate(DEMAND)), name="demand")
            m.setObjective(COST*x.sum()+penalty*s.sum(), GRB.MINIMIZE)
        m.optimize()
        if m.Status == GRB.INFEASIBLE:
            return {"status":"INFEASIBLE"}
        if m.Status != GRB.OPTIMAL:
            raise RuntimeError(f"Unexpected solver status: {m.Status}")
        return dict(status="OPTIMAL", objective=m.ObjVal,
                    allocation=[x[i].X for i in range(len(DEMAND))],
                    shortage=[s[i].X if s is not None else 0 for i in range(len(DEMAND))])

def validate(result, capacity, penalty=None):
    if penalty is None and capacity < sum(DEMAND):
        assert result["status"] == "INFEASIBLE", result
        return
    assert result["status"] == "OPTIMAL", result
    x,s = result["allocation"],result["shortage"]
    tol = 1e-5
    assert all(a >= -tol and b >= -tol and abs(a+b-d) <= tol
               for a,b,d in zip(x,s,DEMAND)), result
    assert sum(x) <= capacity+tol, result
    obj,lo,hi = expected(capacity, penalty) if penalty is not None else (COST*sum(DEMAND),sum(DEMAND),sum(DEMAND))
    assert lo-tol <= sum(x) <= hi+tol, result
    assert math.isclose(result["objective"],obj,abs_tol=tol,rel_tol=0), result

def main():
    for cap in (800,1000):
        print(f"\nCapacity={cap}; demand={sum(DEMAND)}")
        for p in [None]+PENALTIES:
            result=solve(cap,p)
            validate(result,cap,p)
            print(f"penalty={p if p is not None else 'HARD'} | {result} | PASS")
    print("\nAll 12 solver cases validated.")

if __name__=="__main__":
    main()
