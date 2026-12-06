"""E01-C: quadratic shortage penalty, using the existing E01 instance."""
import math
from experiment import DEMAND, COST

PENALTIES = (0, 0.01, 0.02, 0.05, 0.1, 0.625)
TOL = 1e-4

def expected(capacity, penalty):
    """Closed form for identical demands and allocation costs."""
    if not math.isfinite(capacity) or capacity < 0 or not math.isfinite(penalty) or penalty < 0:
        raise ValueError("capacity and penalty must be finite and nonnegative")
    n = len(DEMAND)
    d = DEMAND[0]
    assert all(v == d for v in DEMAND)
    a = 0.0 if penalty == 0 else min(capacity/n, max(0.0, d-COST/(2*penalty)))
    s = d-a
    return a, s, n*(COST*a+penalty*s*s)

def solve(capacity, penalty):
    expected(capacity, penalty)
    import gurobipy as gp
    from gurobipy import GRB
    with gp.Model("E01_quadratic") as m:
        m.Params.OutputFlag = 0
        m.Params.Threads = 1
        m.Params.Seed = 42
        x = m.addVars(len(DEMAND), lb=0, name="allocation")
        s = m.addVars(len(DEMAND), lb=0, name="shortage")
        m.addConstr(x.sum() <= capacity, name="capacity")
        m.addConstrs((x[i]+s[i] == d for i,d in enumerate(DEMAND)), name="demand")
        m.setObjective(COST*x.sum()+penalty*gp.quicksum(s[i]*s[i] for i in range(len(DEMAND))), GRB.MINIMIZE)
        m.optimize()
        if m.Status != GRB.OPTIMAL:
            raise RuntimeError(f"Unexpected solver status: {m.Status}")
        return dict(status="OPTIMAL", objective=m.ObjVal,
                    allocation=[x[i].X for i in range(len(DEMAND))],
                    shortage=[s[i].X for i in range(len(DEMAND))],
                    runtime=m.Runtime)

def validate(result, capacity, penalty):
    a, b, obj = expected(capacity, penalty)
    x, s = result["allocation"], result["shortage"]
    assert result["status"] == "OPTIMAL"
    assert len(x) == len(s) == len(DEMAND)
    assert sum(x) <= capacity+TOL
    for xi, si, d in zip(x,s,DEMAND):
        assert xi >= -TOL and si >= -TOL
        assert abs(xi+si-d) <= TOL
        assert abs(xi-a) <= TOL and abs(si-b) <= TOL
    assert math.isclose(result["objective"], obj, rel_tol=1e-7, abs_tol=TOL)
    assert math.isclose(result["objective"], sum(COST*xi+penalty*si**2 for xi,si in zip(x,s)), rel_tol=1e-7, abs_tol=TOL)

def main():
    for capacity in (0, 800, 1000, 1200):
        for penalty in PENALTIES:
            result = solve(capacity, penalty)
            validate(result, capacity, penalty)
            print(f"capacity={capacity} penalty={penalty} {result} PASS")
    print("All 24 quadratic solver cases validated.")

if __name__ == "__main__":
    main()
