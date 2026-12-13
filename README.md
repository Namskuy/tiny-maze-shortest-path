# Tiny Maze Shortest Path — Fewest Python Bytes Wins (v2)

[![Make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Namskuy/tiny-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Namskuy/tiny-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Bismillah. Entry for the Make.fun bounty
["Tiny Maze Shortest Path: Fewest Python Bytes Wins"](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d).
Python 3.13, stdlib only, no network. Reads T ASCII mazes from
`/input/<id>.in` (or `MAKEFUN_INPUT_DIR`), writes the shortest
4-direction step count from `S` to `E` (or `-1` if unreachable) per
maze to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).

## Solution

`main.py` — **421 bytes**, grade-local compressed size **305.222**
(v1 was 425 bytes / 462.943). The v2 improvement is structural: this
repo was created with plain `git init` — NO `makefun init`, so there
is no `.makefun/freshness.json` (which cost v1 ≈ 149.7 compressed
bytes). True BFS over the rows joined into one string with `'#'`
separators: the `'#'` between rows blocks wrap-around steps, a fake
final `'#'` row pads the string so a step off the top row or past the
last cell can only read `'#'`, and the search runs **backward from E
to S** (same distance on an undirected grid). Level sets with a visited
set — no duplicates, no whole-visited rescan. Token list consumed by
`del` (no index counter); output written by append-mode reopen per
maze (no held file handle). Golfed by the kit's real size model, not
raw bytes: inline `os.getenv` / `os.listdir` (verbatim repetition
beats aliases under the model), `g.find`, plain `C+1` offsets,
`g[j]>'#'` check.

## Verify

- Kit public examples: 3/3 byte-exact, run twice, byte-identical
  (Python 3.13, `python3.13 -P -s main.py`); p1-practice ≈ 0.10 s per
  run against the 4 s cap. `grade-local` on the scored commit:
  score 100, 3/3 passed.
- Differential vs an independent plain BFS reference AND a brute-force
  relaxation oracle: 305 random/serpentine/spiral mazes, 0 mismatches;
  289 small mazes cross-checked reference-vs-oracle, 0 mismatches.
  Full funnel + test log: `FUNNEL.md` and `TEST-LOG.md` beside this file.
- Edges covered: unreachable, S adjacent E, 1×2 / 2×1 both ways,
  corner-touch only, wrap traps, E before S, 1×100 and 100×1 corridors
  (open and blocked), diagonal wall line, open 100×100 (198).
- Stress: 100 mazes of 100×100 open in ≈ 1.04 s per run (cap 4 s).
- Env fallback verified live: with no env vars set it reads `/input`
  and writes `/output`.

No Antigravity verdict exists for this entry (quota exhausted until
~15 Dec 2026); judged by bytes + tests. Gemini / GLM / Dahl not used.

Honest note: 305.222 is a large improvement over v1 (462.943) but is
still above the prize band (top 3 was 178.954 at funnel time, rank 1
154.230) — the funnel proves this program shape plateaus near 305.
See FUNNEL.md for the full board, the decomposition, and the options
not taken (fallbacks, LICENSE, owner.json placement).
