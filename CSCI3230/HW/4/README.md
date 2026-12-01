# CSCI3230 / ESTR3108 — Assignment 4: Grid Search

Read `Assignment4.pdf` before starting. This assignment covers Recursive DFS, Iterative DFS, BFS, UCS, and A* Search. Complete the five search functions in `search.py` only.

## 1. Files

| File | Purpose | Edit? |
| --- | --- | --- |
| `search.py` | Five search functions to complete for Q1–Q4 | **Yes** |
| `grid_world.py` | Grid Search Problem API, legal moves, step costs and heuristics | No |
| `map.csv` | 23×23 occupancy grid (`0` = free, `1` = obstacle) | No |
| `run.py` | Run a search and optionally export an SVG visualization | No |
| `check.py` | Public correctness checks | No |
| `Assignment4.pdf` | Full assignment instructions and submission requirements | No |
| `README.md` | Quick start and command examples | No |

Use **Python 3.9 or newer**. No third-party packages are required. Extract all files into the same folder and open a terminal in that folder. If your system uses `python3` instead of `python`, substitute `python3` in the commands below.

## 2. View the maps

You can view both maps before implementing any search functions:

```bash
python run.py --map-only --mode unit --save unit_map.svg
python run.py --map-only --mode terrain --save terrain_map.svg
```

Open the generated SVG files in a web browser.

## 3. Implement the search functions

- Start: `(0, 0)`; Goal: `(12, 12)` on the supplied map. Your code must also work on other valid grids; do not hard-code the map, Start or Goal.
- Coordinates are `(x, y)`, with positive `x` to the right and positive `y` upward.
- Successor Order: **Up, Right, Down, Left**. Each action moves one cell; diagonal moves are not allowed.
- Q1–Q2: each legal move costs `1`.
- Q3–Q4: entering a free cell within `3 <= x <= 9` and `4 <= y <= 10` on the supplied map costs `5`; other free cells cost `1`. Obstacles remain blocked. Use the step costs returned by `getSuccessors` rather than hard-coding them.
- Q4: use the supplied `heuristic(state, problem)` argument. The default is Manhattan distance to the Goal.
- Return a **list of action strings**, not coordinates or expanded states. Return `[]` if the Goal is unreachable or Start is already Goal.
- Use the provided problem interface. Do not change function signatures or edit the supporting files.

The five functions initially raise `NotImplementedError`. This is expected: replace the corresponding placeholder when you implement each function.

## 4. Run your algorithms

```bash
python run.py --algorithm dfs-rec
python run.py --algorithm dfs
python run.py --algorithm bfs
python run.py --algorithm ucs
python run.py --algorithm astar
```

DFS and BFS use Unit Costs by default; UCS and A* use Difficult-Terrain Costs. To inspect your returned path, append `--save` with an SVG filename, for example:

```bash
python run.py --algorithm astar --save astar_solution.svg
```

The output reports the number of actions, total path cost, number of expanded states and whether the Goal was reached. In the SVG, the blue line shows the returned path and gray dots show expanded states outside that path. Check the reported Goal status before interpreting the path as a solution.

## 5. Check your work

```bash
python check.py
```

The checker reports each test case separately. It checks legal action sequences, selected optimal path lengths and costs, boundary cases, repeated Expansion, and selected DFS and A* search behavior. Unimplemented functions will report `NotImplementedError` until you complete them.

Different valid DFS paths and priority tie-breaking choices are allowed, provided your implementation follows the assignment requirements. Passing the public checks does not guarantee full marks; additional cases and implementation requirements may be assessed. Do not modify the checker or use hard-coded answers to pass its tests.

## 6. Submission

Submit **only** your completed `search.py`, renamed as `<ID>_search.py`, where `<ID>` is your student ID (for example, `1155123456_search.py`).

Include the academic honesty declaration from `Assignment4.pdf` as comments at the beginning of your Python file, and fill in your name and student ID.

Keep the filename `search.py` while testing locally. Rename the file for submission only. Do not submit a ZIP file, SVG files or any other project files.

Submit through Blackboard by the deadline stated in `Assignment4.pdf`.
