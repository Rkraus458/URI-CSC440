# CSC 440 — Design and Analysis of Algorithms
**University of Rhode Island**

> Algorithm design and analysis, advanced data structures, computational complexity. Sorting,
> searching including hashing and balanced trees, string pattern matching, graph and network
> algorithms, NP-completeness and intractability.

**Language:** Python 3

---

## Assignments

### ASS1 — String Matching
Implementation and benchmarking of string-matching algorithms.

- `matching.py` — Algorithm implementations
- `two.txt`, `ten.txt`, `hundred.txt`, `thousand.txt`, `pandemic.txt` — Test datasets at varying scales

### ASS2 — Convex Hull
Computing the convex hull of a set of 2D points with visualization and benchmarking.

- `convex_hull.py` — Convex hull algorithm
- `draw_hull.py` — Matplotlib visualization
- `benchmarks.py` / `bench.py` — Performance benchmarking
- `tests.py` — Test suite
- `a2.md` — Write-up and analysis

### ASS3 — Rubik's Cube Solver
Solving a simplified Rubik's Cube using heuristic search algorithms.

- `rubik/rubik.py` — Cube state representation and move operations
- `rubik/solver.py` — Search-based solver (A* / BFS)
- `rubik/test_solver.py` — Test suite

### ASS4 — Huffman Encoding
Lossless text compression using Huffman coding.

- `a4/huffman.py` — Huffman tree construction and encoding/decoding
- `a4/longtext.txt` / `shorttext.txt` — Sample input texts
- `a4/a4.md` — Analysis and write-up

### ASS5 — Additional Assignment
- `a5.md` — Write-up and analysis

## Running

```bash
python3 matching.py
python3 convex_hull.py
python3 rubik/solver.py
python3 a4/huffman.py
```
