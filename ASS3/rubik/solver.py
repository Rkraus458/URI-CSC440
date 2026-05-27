from typing import List
from typing import Optional

import rubik


def shortest_path(
        start: rubik.Position,
        end: rubik.Position,
) -> Optional[List[rubik.Permutation]]:
    """
    Using 2-way BFS, finds the shortest path from start to end.
    Returns a list of Permutations representing that shortest path.
    If there is no path to be found, return None instead of a list.
    """

    if start == end:
        return []

    # maps each visited position to the list of moves needed to reach it
    fwd_visited = {start: []}
    bwd_visited = {end: []}

    fwd_frontier = {start}
    bwd_frontier = {end}

    while fwd_frontier or bwd_frontier:

        # expand forward frontier one level
        next_fwd_frontier = set()
        for position in fwd_frontier:
            for move in rubik.quarter_twists:
                neighbor = rubik.perm_apply(move, position)
                if neighbor not in fwd_visited:
                    fwd_visited[neighbor] = fwd_visited[position] + [move]
                    next_fwd_frontier.add(neighbor)

        fwd_frontier = next_fwd_frontier

        # check if the forward frontier has reached any backward-visited position
        intersection = fwd_frontier & bwd_visited.keys()
        if intersection:
            meeting = next(iter(intersection))
            return _reconstruct(fwd_visited, bwd_visited, meeting)

        # expand backward frontier one level
        # store perm_inverse(move) so the backward moves can be read forward later
        next_bwd_frontier = set()
        for position in bwd_frontier:
            for move in rubik.quarter_twists:
                neighbor = rubik.perm_apply(move, position)
                if neighbor not in bwd_visited:
                    bwd_visited[neighbor] = bwd_visited[position] + [rubik.perm_inverse(move)]
                    next_bwd_frontier.add(neighbor)

        bwd_frontier = next_bwd_frontier

        # check if the backward frontier has reached any forward-visited position
        intersection = bwd_frontier & fwd_visited.keys()
        if intersection:
            meeting = next(iter(intersection))
            return _reconstruct(fwd_visited, bwd_visited, meeting)

    # no path found — start and end are in disconnected parts of the state space
    return None


def _reconstruct(
        fwd_visited: dict,
        bwd_visited: dict,
        meeting: rubik.Position,
) -> List[rubik.Permutation]:
    # fwd_visited[meeting] = moves from start -> meeting
    # bwd_visited[meeting] = inverted moves from end -> meeting, so reverse it to get meeting -> end
    forward_moves = fwd_visited[meeting]
    backward_moves = list(reversed(bwd_visited[meeting]))
    return forward_moves + backward_moves