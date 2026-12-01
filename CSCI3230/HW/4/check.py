"""Public checks for Assignment 4. Run this file to test your search functions.

These checks cover selected requirements only; additional cases may be used for
marking. You do not need to edit this file.
"""

from collections import Counter

from grid_world import GridSearchProblem, manhattanHeuristic, nullHeuristic
import search


def make_small_grid():
    # The first row represents y = 0. This grid contains a cycle.
    return [[0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0]]


def make_weighted_grid():
    # The four-step direct route crosses costly cells; a six-step detour avoids them.
    return [[0] * 5 for _ in range(3)]


def edge_cases(cost_mode='unit'):
    return [
        ('start-goal', GridSearchProblem(grid=[[0]], start=(0, 0),
                                        goal=(0, 0), cost_mode=cost_mode),
         {'expected_actions': 0, 'expected_cost': 0}),
        ('unreachable', GridSearchProblem(grid=[[0, 1, 0]], start=(0, 0),
                                         goal=(2, 0), cost_mode=cost_mode),
         {'allow_no_solution': True}),
    ]


def dfs_order_case():
    # With no route to the Goal, DFS should finish the Up branch before
    # exploring the Right branch. This grid has no ambiguous parent choices.
    grid = [[0, 0, 1, 0], [0, 1, 1, 1], [0, 1, 1, 1]]
    return ('depth-first-order', GridSearchProblem(grid=grid, start=(0, 0), goal=(3, 0)),
            {'allow_no_solution': True,
             'expected_prefix': [(0, 0), (0, 1), (0, 2), (1, 0)]})


def horizontal_heuristic(state, problem):
    return abs(state[0] - problem.goal[0])


def vertical_heuristic(state, problem):
    return abs(state[1] - problem.goal[1])


def heuristic_case(name, heuristic, second_state):
    # Both heuristics are consistent lower bounds. The second expansion has
    # a unique minimum f-value, so the check does not depend on tie-breaking.
    problem = GridSearchProblem(grid=[[0] * 3 for _ in range(3)],
                                start=(0, 0), goal=(2, 2))
    return (name, problem, {'expected_cost': 4, 'heuristic': heuristic,
                           'expected_prefix': [(0, 0), second_state]})


def check_result(fn, problem, expected_actions=None, expected_cost=None,
                 heuristic=None, allow_no_solution=False, expected_prefix=None):
    heuristic_calls = []
    if heuristic is None:
        actions = fn(problem)
    else:
        def tracked_heuristic(state, current_problem):
            heuristic_calls.append(state)
            return heuristic(state, current_problem)

        actions = fn(problem, heuristic=tracked_heuristic)
        if not heuristic_calls:
            raise AssertionError('Use the supplied heuristic(state, problem).')

    if not isinstance(actions, list):
        raise AssertionError('Return a list of action strings.')
    if not all(isinstance(action, str) for action in actions):
        raise AssertionError('Each action must be a string.')
    final, cost, _ = problem.traceActions(actions)
    if allow_no_solution:
        if actions:
            raise AssertionError('Return [] when the Goal is unreachable.')
    elif not problem.isGoalState(final):
        raise AssertionError('The action sequence did not reach the Goal.')
    if expected_actions is not None and len(actions) != expected_actions:
        raise AssertionError(f'Expected {expected_actions} actions, got {len(actions)}.')
    if expected_cost is not None and cost != expected_cost:
        raise AssertionError(f'Expected total cost {expected_cost}, got {cost}.')

    expanded = problem.expanded_states
    if len(expanded) != len(set(expanded)):
        counts = Counter(expanded)
        repeated = [state for state, count in counts.items() if count > 1]
        raise AssertionError(f'Expanded a state more than once: {repeated[:4]}.')
    if expected_prefix is not None and expanded[:len(expected_prefix)] != expected_prefix:
        raise AssertionError(f'Expected initial expansions {expected_prefix}, '
                             f'got {expanded[:len(expected_prefix)]}. '
                             'Check your Fringe priority and Successor Order.')
    return len(actions), cost


def check_one(name, fn, cases):
    print(f'\n{name}')
    passed = 0
    for case_name, problem, kwargs in cases:
        try:
            check_result(fn, problem, **kwargs)
        except Exception as exc:
            print(f'  [FAIL] {case_name}: {type(exc).__name__}: {exc}')
        else:
            print(f'  [PASS] {case_name}')
            passed += 1
    print(f'  Result: {passed}/{len(cases)} checks passed.')
    return passed, len(cases)


def main():
    checks = []
    for name, fn in [('Q1(a) Recursive DFS', search.recursiveDepthFirstSearch),
                     ('Q1(b) Iterative DFS', search.depthFirstSearch)]:
        checks.append(check_one(name, fn, [
            ('main', GridSearchProblem(cost_mode='unit'), {}),
            ('small', GridSearchProblem(grid=make_small_grid(), start=(0, 0), goal=(4, 2)), {}),
            *edge_cases(),
            dfs_order_case(),
        ]))
    checks.append(check_one('Q2 BFS', search.breadthFirstSearch, [
        ('main', GridSearchProblem(cost_mode='unit'), {'expected_actions': 60}),
        ('small', GridSearchProblem(grid=make_small_grid(), start=(0, 0), goal=(4, 2)),
         {'expected_actions': 6}),
        *edge_cases(),
    ]))
    terrain_small = {(1, 0), (2, 0), (3, 0)}
    checks.append(check_one('Q3 UCS', search.uniformCostSearch, [
        ('main', GridSearchProblem(cost_mode='terrain'), {'expected_cost': 64}),
        ('small-weighted', GridSearchProblem(grid=make_weighted_grid(), start=(0, 0), goal=(4, 0),
                                            cost_mode='terrain', terrain_cells=terrain_small),
         {'expected_cost': 6}),
        ('small-unit', GridSearchProblem(grid=make_small_grid(), start=(0, 0), goal=(4, 2)),
         {'expected_cost': 6}),
        *edge_cases('terrain'),
    ]))
    checks.append(check_one('Q4 A*', search.aStarSearch, [
        ('main-manhattan', GridSearchProblem(cost_mode='terrain'),
         {'expected_cost': 64, 'heuristic': manhattanHeuristic}),
        ('main-zero', GridSearchProblem(cost_mode='terrain'),
         {'expected_cost': 64, 'heuristic': nullHeuristic}),
        ('small-weighted', GridSearchProblem(grid=make_weighted_grid(), start=(0, 0), goal=(4, 0),
                                            cost_mode='terrain', terrain_cells=terrain_small),
         {'expected_cost': 6, 'heuristic': manhattanHeuristic}),
        *edge_cases('terrain'),
        heuristic_case('horizontal-heuristic', horizontal_heuristic, (1, 0)),
        heuristic_case('vertical-heuristic', vertical_heuristic, (0, 1)),
    ]))
    passed = sum(p for p, n in checks)
    total = sum(n for p, n in checks)
    groups = sum(p == n for p, n in checks)
    print(f'\nPublic checks passed: {passed}/{total} cases; {groups}/{len(checks)} algorithm groups.')
    if passed != total:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
