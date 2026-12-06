# E01 remaining formulations

Run from repository root:

```bash
python experiments/E01-hard-vs-soft-constraints/violations.py
```

All models retain hard shared capacity and demand balance. Default demand is five regions of 200, unit allocation cost 8.

| Mode | Objective | Notes |
|---|---|---|
| piecewise | allocation cost + convex piecewise shortage cost | slopes 1, 2, 3 times penalty; breakpoints 10% and 30% of demand |
| fixed | allocation cost + weighted fixed charge per activated shortage | binary activation; no severity cost |
| fixed_severity | fixed charge plus linear shortage and allocation cost | MILP |
| asymmetric | allocation cost + separate shortage and excess costs | permits excess; positive excess cost and no benefit mean excess is not expected in this baseline |
| minimax | minimize maximum weighted shortage, then allocation cost | hierarchical objective |
| lexicographic | minimize weighted total shortage, then allocation cost | hierarchical objective |

Fixed-charge activation uses the demand as a tight upper bound. At zero fixed charge the activation variable need not uniquely indicate violation; report actual shortage counts instead. Gurobi hierarchical LP objectives use reduced-cost fixing; validate priority preservation explicitly.

## Validation plan

The script includes 12 baseline solver cases and balance/capacity checks. Further scenarios for local validation: shortage caps (including infeasible caps), unequal demand, priority weights, relative shortage weights (inverse demand for positive demand), penalty sensitivity, and count versus severity tradeoffs. Multiple competing soft constraint families and minimum feasibility relaxation require separate extensions; they are not implemented here. Asymmetric excess behavior needs a case with an additional minimum allocation requirement or excess benefit to exercise both sides.

Compare common physical metrics and allocation cost, not raw objectives across different penalty units. No measured solver results yet. Existing hard/linear and quadratic scripts remain unchanged.
