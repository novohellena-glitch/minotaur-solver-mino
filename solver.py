"""Mino competitive solver for Bittensor Subnet 112 (Minotaur).

Fork of subnet112/minotaur-solver with expanded pool discovery on top of
the reference BaselineSwapSolver. Submit this repo via:

  python -m minotaur_subnet.miner.main submit \\
    --repo-url https://github.com/YOUR_USER/minotaur-solver-mino.git \\
    --commit-hash $(git rev-parse HEAD) \\
    --hotkey hotkey1 \\
    --validator-url https://api.minotaursubnet.com
"""

from __future__ import annotations

from strategies.dex_aggregator.competitive import MinoCompetitiveSolver

SOLVER_CLASS = MinoCompetitiveSolver
