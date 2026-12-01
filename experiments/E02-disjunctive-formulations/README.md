# E02 — Big-M vs Indicator vs Convex Hull

## Research question

How do alternative representations of a disjunction affect MILP relaxation strength and computational performance, when the integer-feasible decisions and objective are identical?

## A small motivating example

A factory chooses one of two operating modes. In mode 0, two nonnegative production quantities x and y must satisfy x ≤ 8, y ≤ 2 and x+y ≤ 9. In mode 1, the limits are x ≤ 3, y ≤ 7 and x+y ≤ 8. Both quantities have common bounds 0 ≤ x ≤ 8 and 0 ≤ y ≤ 7.

Let z be binary: zero selects mode 0 and one selects mode 1.

### Formulation A: Big-M

For each mode-0 inequality aᵀv ≤ b, impose aᵀv ≤ b + Mz. For each mode-1 inequality, impose aᵀv ≤ b + M(1−z).

Use valid coefficients computed from the opposite mode. Also test a deliberately loose coefficient (100 times max(1,M)) to investigate relaxation degradation.

### Formulation B: Indicator constraints

Use the same common variable bounds and conditional inequalities with native Gurobi indicators. An indicator is not a promise that the solver avoids internal reformulations.

### Formulation C: Disaggregated convex hull

Introduce nonnegative mode-specific vectors v⁰ and v¹, and impose v = v⁰ + v¹. Scale every mode-0 inequality by (1−z) and every mode-1 inequality by z. Apply scaled variable bounds to both copies.

For bounded nonempty mode polyhedra, the continuous relaxation of this isolated disjunction projects to their convex hull. Coupling several disjunctions with shared resource constraints may destroy global ideality.

## Controlled benchmark

Replicate the disjunction across several production units and impose a shared resource capacity. Maximize weighted production value net of mode activation cost.

- Instance sizes: 20, 50, 100, 200 units.
- Seeds: 42–46.
- Same objective, common constraints, generated coefficients and solver settings for all variants.
- One solver thread; 30-second time limit; relative MIP gap 0.0001.
- Record objective, best bound, gap, status, runtime, node count, model dimensions and root relaxation where meaningful.
- Compare explicit LP relaxations for Big-M and hull. Do not use Model.relax() on a native indicator model as if it preserved the indicator logic.
- Verify feasible solutions independently against the selected mode and shared capacity.

## Hypotheses

Tighter valid Big-M coefficients should improve or preserve the mathematical LP bound relative to looser coefficients. A hull relaxation should be at least as strong as a valid Big-M relaxation for the isolated disjunction. Runtime is empirical: more variables and constraints can outweigh stronger bounds. Native indicator performance depends on solver implementation and instance characteristics.

## Run

```bash
python experiments/E02-disjunctive-formulations/benchmark.py --sizes 20 50 100 200 --seeds 42 43 44 45 46 --output results.csv
```

Requires gurobipy and a valid Gurobi license. Run the solver-independent tests with:

```bash
cd experiments/E02-disjunctive-formulations
python -m unittest -v
```

## Status

Protocol and implementation draft. No measured Gurobi benchmark results yet. Results must be produced by executing the benchmark on a licensed environment.

## Further reading

- Balas, *Disjunctive Programming*.
- Vielma, *Mixed Integer Linear Programming Formulation Techniques* (2015).
- Gurobi documentation: indicator constraints and numerical guidelines.
