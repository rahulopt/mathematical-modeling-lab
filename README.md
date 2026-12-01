# Mathematical Modeling Lab

**One Problem. Multiple Formulations. Deeper Insights.**

A computational research lab exploring mathematical optimization formulations, alternative modeling approaches, solver performance and numerical stability through reproducible experiments.

## Research principles

- Prove or test equivalence before comparing alternative formulations.
- Distinguish equivalent reformulations from changes in objectives, feasible sets or policies.
- Separate mathematical relaxation bounds from solver root-node bounds after presolve and cuts.
- Use shared instances, documented seeds, solver versions, hardware, parameters and time limits.
- Report statuses, incumbents, bounds, gaps, node counts, runtime, model size and numerical residuals when available. Never treat a timeout as proof of infeasibility.
- Report negative results, limitations and counterexamples. Do not invent benchmark results.

## Roadmap

### Constraint formulations

| ID | Experiment | Status |
|---|---|---|
| [E01](experiments/E01-hard-vs-soft-constraints/README.md) | Hard vs soft constraints | Implementation drafted; local validation pending |
| [E02](experiments/E02-disjunctive-formulations/README.md) | Big-M vs indicator constraints vs convex hull | Protocol drafted; benchmark pending |
| E03 | Big-M vs convex hull: general disjunctions | Planned |
| E04 | Tight vs loose Big-M | Planned |
| E05 | Equality vs inequality reformulations | Planned |
| E06 | Redundant constraints and valid inequalities | Planned |
| E07 | Logical and disjunctive constraints | Planned |
| E08 | SOS1 and SOS2 | Planned |

### Penalty formulations

| ID | Experiment | Status |
|---|---|---|
| E09 | Linear penalty | Planned |
| E10 | Quadratic penalty | Planned |
| E11 | Piecewise linear penalty | Planned |
| E12 | Fixed violation penalty | Planned |
| E13 | Fixed plus severity-based penalty | Planned |
| E14 | Asymmetric penalty | Planned |
| E15 | L1 vs L2 vs L-infinity penalties | Planned |
| E16 | Absolute deviation | Planned |

### Objectives

| ID | Experiment | Status |
|---|---|---|
| E17 | Weighted sum | Planned |
| E18 | Lexicographic optimization | Planned |
| E19 | Epsilon-constraint method | Planned |
| E20 | Goal programming | Planned |
| E21 | Minimax optimization | Planned |
| E22 | Pareto frontier | Planned |
| E23 | Objective scaling and normalization | Planned |

### Formulation strength

| ID | Experiment | Status |
|---|---|---|
| E24 | Strong vs weak MILP | Planned |
| E25 | Symmetry breaking | Planned |
| E26 | Binary vs general integer variables | Planned |
| E27 | Aggregated vs disaggregated formulations | Planned |
| E28 | Extended formulations | Planned |
| E29 | McCormick envelopes | Planned |
| E30 | Binary product linearization | Planned |
| E31 | Time-indexed vs event-based formulations | Planned |

### Classical problems

| ID | Experiment | Status |
|---|---|---|
| E32 | Assignment | Planned |
| E33 | Transportation | Planned |
| E34 | Minimum cost network flow | Planned |
| E35 | Facility location | Planned |
| E36 | Set covering vs set partitioning | Planned |
| E37 | Bin packing | Planned |
| E38 | Knapsack | Planned |
| E39 | Vehicle routing | Planned |
| E40 | Workforce scheduling | Planned |

### Uncertainty

| ID | Experiment | Status |
|---|---|---|
| E41 | Deterministic vs stochastic programming | Planned |
| E42 | Robust optimization | Planned |
| E43 | Budgeted uncertainty | Planned |
| E44 | Chance constraints | Planned |
| E45 | CVaR | Planned |
| E46 | Distributionally robust optimization | Planned |
| E47 | Adjustable robust optimization | Planned |

### Computational techniques

| ID | Experiment | Status |
|---|---|---|
| E48 | Benders decomposition | Planned |
| E49 | Dantzig-Wolfe decomposition | Planned |
| E50 | Column generation | Planned |
| E51 | Lagrangian relaxation | Planned |
| E52 | Warm vs cold start | Planned |
| E53 | Rolling horizon | Planned |
| E54 | Relax-and-fix | Planned |
| E55 | Fix-and-optimize | Planned |
| E56 | ML-assisted optimization | Planned |

## Repository organization

```text
experiments/       # self-contained experiment protocols and implementations
benchmarks/        # shared benchmark tooling (planned)
datasets/          # generated or appropriately licensed inputs (planned)
results/           # measured outputs only (planned)
research-notes/    # derivations and observations (planned)
tests/             # shared validation (planned)
```

## Experiment protocol

Every experiment should include a research question, hypothesis, mathematical formulation, equivalence conditions, controlled design, reproducibility instructions, measured results, limitations and conclusions. Gurobi is the initial solver; cross-solver replication with CPLEX is planned.

## Status

Early development. E01 is the first experiment being validated; E02 is an existing implementation draft. No performance claims have been established yet.
