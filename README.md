# Traveling Salesman Problem (TSP): Route Optimization

## Project Overview
This project explores and compares different algorithmic strategies to solve the Traveling Salesman Problem, applied here to optimizing a gardener's route visiting multiple points of interest. The study demonstrates the transition from an exact resolution method to heuristic and metaheuristic methods capable of handling larger datasets.

## Technical & Algorithmic Skills

### 1. Exact Methods (Brute Force & Backtracking)
- **Exhaustive Search:** Implementation of a recursive algorithm exploring all possible permutations to find the global optimum.
- **Pruning (Backtracking):** Search optimization by halting the exploration of branches where the partial distance already exceeds the best global distance found, significantly reducing computation time on small datasets.

### 2. Heuristic Approaches (Global and Local)
- **Greedy Algorithm (Nearest Neighbor):** Rapid construction of a high-quality initial solution.
- **Local Search:** Implementation of sliding window optimization strategies and local permutations (point swaps, sub-route reversals) to iteratively improve the solution.

### 3. Metaheuristics: Simulated Annealing
- **Probabilistic Algorithm:** Implementation of simulated annealing to allow the algorithm to temporarily accept worse solutions in order to escape local minima.
- **Neighborhood Functions:** Testing and comparison of several mutation operators:
  - Swapping two random points.
  - Swapping with the neighboring point.
  - Reversing the travel direction on a given segment (2-opt).
  - Random shuffling within a window of points.
- **Results:** Achieved near-optimal results (e.g., distance of 621.8) rivaling reference solvers like the *Concorde TSP Solver* (proven optimal distance at 619.0).

## Technologies Used
- **Python 3**
- **NumPy:** For efficient generation and manipulation of spatial coordinates.
- **Matplotlib:** For graphical visualization of the optimized routes.

## Repository Structure
- `main.py`: Algorithmic core containing the implementation of the exhaustive search, heuristics, and simulated annealing.
- `util.py`: Utility functions for Euclidean distance calculation, data file reading, and graph plotting.
- `exemple1.txt` / `exemple2.txt`: Test datasets (point coordinates).
- `rapport.pdf`: Comprehensive analysis of algorithmic complexity, limitations of each method, and comparison with the Concorde solver.
