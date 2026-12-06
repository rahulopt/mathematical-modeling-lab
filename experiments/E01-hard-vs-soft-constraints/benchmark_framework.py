"""Run all nine modes on benchmark and heterogeneous instances."""
from framework import MODES, solve

CASES = [
    dict(capacity=800,demand=[200]*5,unit_cost=8),
    dict(capacity=1000,demand=[200]*5,unit_cost=8),
    dict(capacity=70,demand=[10,30,50],unit_cost=[2,4,6],weights=[1,2,3]),
]

def main():
    for case in CASES:
        for mode in MODES:
            r=solve(mode,**case)
            if mode=="hard" and case["capacity"]<sum(case["demand"]):
                assert r["status"]=="INFEASIBLE",r
            else:
                assert r["status"]=="OPTIMAL",r
                if mode=="hard":
                    assert r["total_shortage"]<1e-5,r
                if mode=="minimax" and case["demand"]==[200]*5:
                    assert abs(r["worst_shortage"]-(1000-case["capacity"])/5)<1e-4,r
            print(mode,case,r)
    r=solve("asymmetric",20,[10],2,minimum=[15])
    assert r["status"]=="OPTIMAL" and abs(r["excess"][0]-5)<1e-5,r
    r=solve("linear",5,[10],2,caps=[2])
    assert r["status"]=="INFEASIBLE",r
    print("29 framework checks passed")

if __name__=="__main__":
    main()
