# E01 — Hard Constraints vs Soft Constraints

## Research question

When does relaxing a demand constraint restore feasibility, and how does the shortage penalty influence allocation?

## Setup

Five regions each require 200 units. Allocation costs 8 per unit. Capacity is initially 800 units. Quantities are continuous and nonnegative. Allocation cannot exceed demand.

## Model A: hard demand

Minimize allocation cost, subject to exact demand fulfillment and the shared capacity limit.

$$
\min \; 8\sum_{i=1}^{5} x_i
$$

$$
x_i=d_i,\qquad x_i\geq 0
$$

$$
\sum_{i=1}^{5}x_i\leq C
$$

## Model B: soft demand

Introduce nonnegative shortage variables. Keep capacity hard.

$$
\min \; \sum_{i=1}^{5}(8x_i+\lambda s_i)
$$

$$
x_i+s_i=d_i,\qquad x_i,s_i\geq 0
$$

$$
\sum_{i=1}^{5}x_i\leq C
$$

## Analytical prediction

Let X be total allocation. Total shortage is 1000 minus X. The objective becomes:

$$
1000\lambda+(8-\lambda)X
$$

If the penalty is below 8, allocating nothing is optimal. At 8, all feasible allocations are equally optimal. Above 8, maximizing allocation is optimal.

| Penalty | Expected allocation | Expected shortage | Expected objective |
|---:|---:|---:|---:|
| 0 | 0 | 1000 | 0 |
| 5 | 0 | 1000 | 5000 |
| 8 | Any from 0 to 800 | 1000 minus allocation | 8000 |
| 10 | 800 | 200 | 8400 |
| 50 | 800 | 200 | 16400 |

At capacity 800, the hard model is infeasible. At capacity 1000, the hard model is feasible with objective 8000, and the soft model achieves full demand whenever the penalty strictly exceeds 8.

Identical costs mean that the regional allocation is not uniquely determined under scarce capacity. Do not interpret the linear penalty as a fairness guarantee.

## Execution

From the repository root, activate the virtual environment and run:

```bash
python experiments/E01-hard-vs-soft-constraints/experiment.py
```

The script solves both models at capacities 800 and 1000, checks the analytical predictions, and prints regional allocations and shortages. Requires Gurobi and a compatible license.

## Status

Analytical predictions and implementation draft; local solver validation pending. No measured results yet.
