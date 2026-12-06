# Reusable E01 framework

`framework.py` exposes `solve(mode, capacity, demand, unit_cost, ...)` for all nine modes. Demand is an arbitrary nonempty sequence; unit cost can be scalar or per entity. Optional weights, shortage caps, minimum allocations and solver parameters are supported.

```python
from framework import solve
result = solve("quadratic", capacity=70, demand=[10,30,50],
               unit_cost=[2,4,6], weights=[1,2,3], penalty=0.5)
```

Run `python experiments/E01-hard-vs-soft-constraints/benchmark_framework.py` from the repository root. It defines 29 planned solver checks including heterogeneous inputs, forced excess and infeasible shortage caps. Original analytical scripts are retained for regression validation.

This is a reusable single-resource allocation model, not a generic arbitrary-constraint transformation library. Piecewise breakpoints remain fixed fractions of demand; solver execution, numerical checks, and competing constraint families remain pending. Only optimal solutions return allocation metrics; other solver statuses are returned without incumbent metrics. No measured results are claimed.
