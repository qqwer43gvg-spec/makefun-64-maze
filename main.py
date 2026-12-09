#!/usr/bin/env python3
"""Fast shortest-path solver for batches of grid mazes.

Reads the single ``<id>.in`` file in ``/input`` and writes one answer per
maze to ``/output/<id>.out``. When ``/input`` holds no ``.in`` file, the
same format is read from standard input and answers are printed, which
makes the solver easy to test locally.

Each maze is solved with a bidirectional breadth-first search over a
flat, wall-padded grid, so neighbour lookups are plain index arithmetic
with no bounds checks. Two bytearrays hold the wall map plus each
side's visited set (1 means wall or visited by that side, 0 means open
and unseen by it), and the smaller frontier is expanded one level at a
time, so the search usually explores far less than the whole maze.
"""

import os
import sys

# Translation table mapping maze bytes to grid flags: '.' (46) is open
# (0), 'S' (83) and 'E' (69) get their own flags (2 and 3) so the start
# and target can be located with one C-speed scan each after parsing,
# and everything else, notably '#', is blocked (1).
_TABLE = bytes(
    0 if i == 46 else 2 if i == 83 else 3 if i == 69 else 1 for i in range(256)
)


def _expand(own, other, frontier, width, meeting):
    """Expand one BFS level from ``frontier``.

    ``own``/``other`` are the two sides' wall-plus-visited bytearrays.
    Returns ``(next_frontier, answer)`` where ``answer`` is ``meeting``
    if a step lands on a cell the other side has visited, else ``None``.
    No per-cell distance table is needed: a visited cell of the other
    side that is adjacent to this frontier cannot already have been
    expanded by that side (expanding it would either have met this
    search or claimed the frontier cell), so it lies in the other
    frontier, at exactly the other side's current depth. Every meeting
    step in this level therefore completes a path of length
    ``meeting`` -- this side's new depth plus the other side's depth --
    and the first one found is already shortest.
    """
    nxt = []
    append = nxt.append
    for pos in frontier:
        n = pos - 1
        if not own[n]:
            if other[n]:
                return nxt, meeting
            own[n] = 1
            append(n)
        n = pos + 1
        if not own[n]:
            if other[n]:
                return nxt, meeting
            own[n] = 1
            append(n)
        n = pos - width
        if not own[n]:
            if other[n]:
                return nxt, meeting
            own[n] = 1
            append(n)
        n = pos + width
        if not own[n]:
            if other[n]:
                return nxt, meeting
            own[n] = 1
            append(n)
    return nxt, None


def _shortest(blocked, width, start, target):
    """Fewest 4-directional steps from start to target, or -1."""
    from_start = blocked
    from_target = bytearray(blocked)
    # Normalise the start/target flags (2/3) to plain visited/open.
    from_start[start] = 1
    from_target[start] = 0
    from_start[target] = 0
    from_target[target] = 1
    front_start = [start]
    front_target = [target]
    depth_start = depth_target = 0
    while front_start and front_target:
        # Expanding the smaller frontier keeps both searches narrow and
        # lets a small enclosed region run out quickly, proving the
        # exit unreachable without exploring the whole maze.
        if len(front_start) <= len(front_target):
            depth_start += 1
            front_start, answer = _expand(
                from_start, from_target, front_start, width,
                depth_start + depth_target,
            )
        else:
            depth_target += 1
            front_target, answer = _expand(
                from_target, from_start, front_target, width,
                depth_start + depth_target,
            )
        if answer is not None:
            return answer
    return -1


def solve(data):
    """Return the list of answers for one input batch (bytes)."""
    lines = [line for line in data.splitlines() if line]
    if not lines:
        return []
    count = int(lines[0].split()[0])
    idx = 1
    answers = []
    append_answer = answers.append
    table = _TABLE
    for _ in range(count):
        rows, cols = map(int, lines[idx].split()[:2])
        idx += 1
        width = cols + 2
        # Padded grid: a one-cell blocked border on every side, so the
        # search never needs bounds checks.
        blocked = bytearray(b"\x01" * ((rows + 2) * width))
        for row in range(rows):
            line = lines[idx]
            idx += 1
            if len(line) != cols:
                line = line[:cols]
            base = (row + 1) * width + 1
            blocked[base:base + cols] = line.translate(table)
        append_answer(_shortest(blocked, width, blocked.find(2), blocked.find(3)))
    return answers


def main():
    input_name = None
    try:
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                input_name = name
                break
    except OSError:
        pass

    if input_name is not None:
        with open(os.path.join("/input", input_name), "rb") as handle:
            answers = solve(handle.read())
        os.makedirs("/output", exist_ok=True)
        output_path = os.path.join("/output", input_name[:-3] + ".out")
        with open(output_path, "w") as handle:
            handle.write("".join(f"{answer}\n" for answer in answers))
    else:
        answers = solve(sys.stdin.buffer.read())
        sys.stdout.write("".join(f"{answer}\n" for answer in answers))


if __name__ == "__main__":
    main()
