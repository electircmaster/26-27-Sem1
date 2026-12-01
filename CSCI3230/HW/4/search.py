"""Assignment 4: implement the search algorithms below.

Every function must return a list of actions, such as ["Up", "Right"].
Return [] if no path exists (or Start is already Goal).

Use problem.getStartState(), problem.isGoalState(state), and
problem.getSuccessors(state), which returns (next_state, action, step_cost).
You may use the Python standard library. Do not modify grid_world.py.
"""

from grid_world import nullHeuristic, manhattanHeuristic


def recursiveDepthFirstSearch(problem):
    """Q1(a). Recursive graph-search DFS; do not expand a State twice."""
    raise NotImplementedError("Complete Q1(a): recursiveDepthFirstSearch")


def depthFirstSearch(problem):
    """Q1(b). Iterative graph-search DFS with an explicit Stack."""
    raise NotImplementedError("Complete Q1(b): depthFirstSearch")


def breadthFirstSearch(problem):
    """Q2. BFS, returning a path with the fewest actions."""
    raise NotImplementedError("Complete Q2: breadthFirstSearch")


def uniformCostSearch(problem):
    """Q3. UCS, returning a path with the minimum total step cost."""
    raise NotImplementedError("Complete Q3: uniformCostSearch")


def aStarSearch(problem, heuristic=manhattanHeuristic):
    """Q4. A* with f(n) = g(n) + heuristic(n, problem)."""
    raise NotImplementedError("Complete Q4: aStarSearch")
