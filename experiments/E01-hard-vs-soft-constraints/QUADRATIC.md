# E01-C — Quadratic shortage penalty

Keep the original five regions, demand 200 each, unit allocation cost 8 and hard capacity C. Minimize

$$
8\sum_i x_i + \lambda\sum_i s_i^2
$$

subject to $x_i+s_i=200$, $x_i,s_i\geq0$, and $\sum_i x_i\leq C$.

For positive lambda, strict convexity and symmetry imply equal regional shortages. The optimal allocation per region is

$$
x_i^*=\min\left(C/5,\max(0,200-4/\lambda)\right).
$$

At zero penalty, allocation is zero. The marginal shortage penalty is $2\lambda s_i$. Unlike a linear penalty, a quadratic penalty discourages concentrating shortages. This is a convex QP, not an MILP.

## Analytical predictions (not measured)

| Capacity | Lambda | Allocation per region | Shortage per region | Objective |
|---:|---:|---:|---:|---:|
| 800 | 0 | 0 | 200 | 0 |
| 800 | 0.02 | 0 | 200 | 4000 |
| 800 | 0.05 | 120 | 80 | 6400 |
| 800 | 0.1 | 160 | 40 | 7200 |
| 800 | 0.625 | 160 | 40 | 11400 |
| 1000 | 0.1 | 160 | 40 | 7200 |

Even with sufficient capacity, a finite quadratic penalty can leave shortages because the marginal penalty approaches zero near full fulfillment. Use a hard target or lexicographic objective if full fulfillment is mandatory whenever feasible.

## Execution

From the repository root, run:

```bash
python experiments/E01-hard-vs-soft-constraints/quadratic.py
```

The script checks 24 capacity/penalty combinations against the closed-form solution, feasibility and independently recomputed objective. Requires Gurobi and a valid license. Solver validation pending. Compare allocation, shortages and common business metrics against the linear baseline; raw objectives with different penalty units are not directly comparable.
