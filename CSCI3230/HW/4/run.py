"""Run your search functions and optionally export a Solution Path as SVG.

You do not need to edit this file.
"""

import argparse
import html
from pathlib import Path
import sys

from grid_world import GridSearchProblem, manhattanHeuristic


COLORS = {
    "free": "#FFFFFF", "obstacle": "#363A40", "start": "#C85750",
    "goal": "#67A769", "terrain": "#EAC17B", "grid": "#AEB3B9",
    "route": "#2966CD", "expanded": "#8C939B",
}


def render_svg(problem, path, filename):
    """Make an SVG with coordinates, terrain, and a returned solution path."""
    cell = 27
    x0, y0 = 55, 25
    grid_w = problem.width * cell
    grid_h = problem.height * cell
    canvas_w = x0 + grid_w + 240
    # Leave enough vertical space for the legend, even on a small grid.
    legend_count = 4 + (problem.cost_mode == "terrain")
    legend_height = y0 + 45 + 57 * (legend_count - 1) + 26 + 20
    if path is not None:
        legend_height = y0 + 54 + 57 * legend_count + 50 + 25
    canvas_h = max(y0 + grid_h + 47, legend_height)
    pieces = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_w}" '
        f'height="{canvas_h}" viewBox="0 0 {canvas_w} {canvas_h}">',
        '<rect width="100%" height="100%" fill="white"/>',
    ]
    def point(s):
        x, y = s
        return x0 + (x + .5) * cell, y0 + (problem.height - y - .5) * cell

    for y in range(problem.height):
        for x in range(problem.width):
            state = (x, y)
            color = COLORS["obstacle"] if not problem.isFree(state) else COLORS["free"]
            if problem.cost_mode == "terrain" and problem.isDifficult(state):
                color = COLORS["terrain"]
            if state == problem.start:
                color = COLORS["start"]
            if state == problem.goal:
                color = COLORS["goal"]
            rect_x = x0 + x * cell
            rect_y = y0 + (problem.height - y - 1) * cell
            pieces.append(f'<rect x="{rect_x}" y="{rect_y}" width="{cell}" height="{cell}" '
                          f'fill="{color}" stroke="{COLORS["grid"]}" stroke-width="0.65"/>')

    # Mark actually expanded states, not every generated candidate.
    if path is not None:
        route_set = set(path)
        for state in dict.fromkeys(problem.expanded_states):
            if state not in route_set:
                px, py = point(state)
                pieces.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="2.0" '
                              f'fill="{COLORS["expanded"]}" opacity="0.75"/>')
        if len(path) > 1:
            xy = ' '.join(f'{x:.2f},{y:.2f}' for x, y in map(point, path))
            pieces.append(f'<polyline points="{xy}" fill="none" stroke="white" '
                          f'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
            pieces.append(f'<polyline points="{xy}" fill="none" stroke="{COLORS["route"]}" '
                          f'stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round"/>')

    pieces.append(f'<rect x="{x0}" y="{y0}" width="{grid_w}" height="{grid_h}" '
                  f'fill="none" stroke="#333" stroke-width="1.2"/>')
    for x in range(problem.width):
        px = x0 + (x + .5) * cell
        pieces.append(f'<text x="{px}" y="{y0 + grid_h + 18}" text-anchor="middle" '
                      f'font-size="10" font-family="Arial" fill="#303030">{x}</text>')
    for y in range(problem.height):
        py = y0 + (problem.height - y - .5) * cell + 4
        pieces.append(f'<text x="{x0 - 10}" y="{py}" text-anchor="end" '
                      f'font-size="10" font-family="Arial" fill="#303030">{y}</text>')

    legend_x = x0 + grid_w + 27
    legend = [("Free", COLORS["free"]), ("Obstacle", COLORS["obstacle"])]
    if problem.cost_mode == "terrain":
        legend.append(("Difficult (Cost 5)", COLORS["terrain"]))
    legend.extend([(f"Start {problem.start}", COLORS["start"]),
                   (f"Goal {problem.goal}", COLORS["goal"])])
    for i, (label, color) in enumerate(legend):
        yy = y0 + 45 + 57 * i
        pieces.append(f'<rect x="{legend_x}" y="{yy}" width="26" height="26" '
                      f'fill="{color}" stroke="#444" stroke-width="1"/>')
        pieces.append(f'<text x="{legend_x+35}" y="{yy+18}" font-size="15" '
                      f'font-family="Arial" fill="#303030">{html.escape(label)}</text>')
    if path is not None:
        yy = y0 + 54 + 57 * len(legend)
        pieces.append(f'<line x1="{legend_x}" y1="{yy}" x2="{legend_x+29}" y2="{yy}" '
                      f'stroke="{COLORS["route"]}" stroke-width="4"/>')
        pieces.append(f'<text x="{legend_x+35}" y="{yy+5}" font-size="15" '
                      f'font-family="Arial" fill="#303030">Solution</text>')
        yy += 50
        pieces.append(f'<circle cx="{legend_x+13}" cy="{yy}" r="3" '
                      f'fill="{COLORS["expanded"]}"/>')
        pieces.append(f'<text x="{legend_x+35}" y="{yy+5}" font-size="15" '
                      f'font-family="Arial" fill="#303030">Expanded only</text>')
    pieces.append('</svg>')
    Path(filename).write_text('\n'.join(pieces), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description="Grid Search Assignment 4")
    parser.add_argument('--algorithm', choices=['dfs-rec','dfs','bfs','ucs','astar'])
    parser.add_argument('--mode', choices=['unit','terrain'], default=None)
    parser.add_argument('--map-only', action='store_true', help='Render a map without running search')
    parser.add_argument('--save', type=Path, help='Optional output path for the SVG figure')
    args = parser.parse_args()

    if not args.map_only and args.algorithm is None:
        parser.error('Provide --algorithm or --map-only')
    mode = args.mode or ('terrain' if args.algorithm in ('ucs','astar') else 'unit')
    problem = GridSearchProblem(cost_mode=mode)
    if args.map_only:
        if not args.save:
            parser.error('--map-only requires --save map.svg')
        render_svg(problem, None, args.save)
        print(f"Map saved to {args.save}")
        return

    import search
    funcs = {
        'dfs-rec': search.recursiveDepthFirstSearch,
        'dfs': search.depthFirstSearch,
        'bfs': search.breadthFirstSearch,
        'ucs': search.uniformCostSearch,
        'astar': search.aStarSearch,
    }
    try:
        if args.algorithm == 'astar':
            actions = funcs[args.algorithm](problem, heuristic=manhattanHeuristic)
        else:
            actions = funcs[args.algorithm](problem)
        if not isinstance(actions, list) or not all(isinstance(action, str) for action in actions):
            raise TypeError('Search functions must return a list of action strings')
        final_state, total_cost, path = problem.traceActions(actions)
        print(f"Algorithm: {args.algorithm} | Cost mode: {mode}")
        print(f"Actions: {len(actions)} | Total cost: {total_cost}")
        print(f"Expanded states: {len(problem.expanded_states)}")
        print(f"Reached Goal: {problem.isGoalState(final_state)}")
        if args.save:
            render_svg(problem, path, args.save)
            print(f"Map saved to {args.save}")
        if not problem.isGoalState(final_state):
            print('Returned actions did not reach the Goal. Check your search function.',
                  file=sys.stderr)
            sys.exit(1)
    except (NotImplementedError, ValueError, TypeError, OSError) as exc:
        print(f"Cannot complete run: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
