"""Search problem for a 23-by-23 grid, including optional difficult terrain.

Coordinates are (x, y): x increases to the right, y increases upward.
The CSV contains 23 rows in ascending y order (y=0 first).
0 = free cell, 1 = obstacle. Actions are Up, Right, Down, Left.
"""

import csv
from pathlib import Path

MAP_FILE = Path(__file__).with_name("map.csv")
DIRECTIONS = (("Up", 0, 1), ("Right", 1, 0), ("Down", 0, -1), ("Left", -1, 0))
DEFAULT_START = (0, 0)
DEFAULT_GOAL = (12, 12)


class GridSearchProblem:
    def __init__(self, grid=None, start=DEFAULT_START, goal=DEFAULT_GOAL,
                 cost_mode="unit", terrain_cells=None):
        if grid is None:
            with MAP_FILE.open(newline="", encoding="utf-8") as handle:
                grid = [[int(cell) for cell in row] for row in csv.reader(handle)]
        if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
            raise ValueError("The grid must be a nonempty rectangle")
        if any(value not in (0, 1) for row in grid for value in row):
            raise ValueError("Grid entries must be 0 (free) or 1 (obstacle)")
        if cost_mode not in ("unit", "terrain"):
            raise ValueError("cost_mode must be 'unit' or 'terrain'")

        self.grid = [list(row) for row in grid]
        self.height = len(grid)
        self.width = len(grid[0])
        self.start = tuple(start)
        self.goal = tuple(goal)
        self.cost_mode = cost_mode
        if terrain_cells is None:
            terrain_cells = {(x, y) for x in range(3, 10) for y in range(4, 11)}
        self.terrain_cells = {tuple(cell) for cell in terrain_cells}
        self.expanded_states = []
        if not self.isFree(self.start) or not self.isFree(self.goal):
            raise ValueError("Start and Goal must be free cells")

    def isFree(self, state):
        x, y = state
        return 0 <= x < self.width and 0 <= y < self.height and self.grid[y][x] == 0

    def isDifficult(self, state):
        return self.isFree(state) and state in self.terrain_cells

    def getStartState(self):
        return self.start

    def isGoalState(self, state):
        return state == self.goal

    def getSuccessors(self, state):
        """Return (next_state, action, step_cost), in Up/Right/Down/Left order.

        This records a state expansion for test and visualization purposes.
        """
        if not self.isFree(state):
            raise ValueError(f"Cannot expand an obstacle or out-of-bounds state: {state}")
        self.expanded_states.append(state)
        successors = []
        x, y = state
        for action, dx, dy in DIRECTIONS:
            next_state = (x + dx, y + dy)
            if self.isFree(next_state):
                step_cost = self.stepCost(next_state)
                successors.append((next_state, action, step_cost))
        return successors

    def stepCost(self, next_state):
        if not self.isFree(next_state):
            raise ValueError(f"Cannot enter: {next_state}")
        return 5 if self.cost_mode == "terrain" and self.isDifficult(next_state) else 1

    def traceActions(self, actions):
        """Return (final_state, total_cost, visited_path), validating each move."""
        actions = list(actions)
        moves = {name: (dx, dy) for name, dx, dy in DIRECTIONS}
        state = self.start
        path = [state]
        total_cost = 0
        for action in actions:
            if action not in moves:
                raise ValueError(f"Invalid action: {action!r}")
            dx, dy = moves[action]
            next_state = (state[0] + dx, state[1] + dy)
            if not self.isFree(next_state):
                raise ValueError(f"{action} from {state} enters an obstacle/boundary")
            total_cost += self.stepCost(next_state)
            state = next_state
            path.append(state)
        return state, total_cost, path

    def getCostOfActions(self, actions):
        return self.traceActions(actions)[1]


def nullHeuristic(state, problem):
    return 0


def manhattanHeuristic(state, problem):
    gx, gy = problem.goal
    x, y = state
    return abs(x - gx) + abs(y - gy)
