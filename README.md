# Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over every map in a test, tuned for raw speed in
pure Python: all integers parsed in one C-level sweep, roads packed
into single ints `(v << 20) | w`, heap entries packed as
`(distance << 13) | node`, and the reachable count plus distance sum
accumulated as each node settles.

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/viseweb3/roadnetworks-makefun-20261218/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/viseweb3/roadnetworks-makefun-20261218/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## How it works

- Reads the only file in `/input` (`<id>.in`), writes `/output/<id>.out`.
- One Dijkstra per map seeded with every hub at distance 0, so each
  node's settled distance is its shortest distance from the nearest hub.
- Directed roads, parallel roads, self-loops and zero-length roads all
  fall out of the packed-edge relaxation; unreachable nodes never settle
  and are excluded from both the count and the sum.

## Run

```bash
python3 main.py
```

Verified against all three kit examples (brief, edges, practice)
byte-for-byte; the 20-map practice test solves in about 50 ms locally.
