"""Competitive swap solver — extends baseline with denser pool coverage.

Improvements over the stock reference MinerSolver:
  - Extra high-liquidity Uniswap V3 pools on Ethereum + Base
  - Wider factory fee-tier discovery for the traded pair
  - Route selection compares Uni V3-only vs Aerodrome-only candidates and
    keeps the higher simulated output (inherited baseline logic, richer pool set)
"""

from __future__ import annotations

import logging
import os
from typing import Any

from minotaur_subnet.sdk.intent_solver import SolverMetadata
from strategies.dex_aggregator.baseline_solver import BaselineSwapSolver

logger = logging.getLogger(__name__)

# Additional V3 pools with meaningful liquidity (Ethereum mainnet fork / Base).
_EXTRA_KNOWN_POOLS: dict[int, list[str]] = {
    1: [
        "0x4585FE77225b41b697C938B0181102c0E1e9a8A",  # WETH/USDC 0.05%
        "0x60594a405d601fa2e6d65d8d8037e76a6cb740bb",  # WETH/USDC 0.05% alt
        "0x7BeA398b3B670C8F9eB18F4B2bD0aE9b87589462",  # WETH/USDC 0.3%
        "0x11b815efB8f581194ae79006d24E0d814B7697f",  # WETH/USDT 0.05%
        "0x3416cF6C708Da44DB2624D63ea0aAC511bA9cC6",  # USDC/USDT 0.01%
        "0x99ac8cA7087fA4A2A1FB6357269965A2014ABc35",  # USDC/USDT 0.05%
    ],
    8453: [
        "0xB4885Bc6339BF5E21e270ebA34b2e2C4dBD6F431",  # WETH/USDC 0.05%
        "0x4C36391dEc4a252B9f02F4e06B90c514696e0b94",  # WETH/USDC 0.3%
        "0x6cDcb36608D60fCaDAbda4fC670AAbBf88325c9a",  # USDC/USDbC 0.01%
        "0x70eaF52A4D462bBC9628a427D94148670572b66A",  # WETH/cbETH
    ],
}

_EXTRA_FEE_TIERS: list[int] = [100, 500, 3000, 10000, 20000]


class MinoCompetitiveSolver(BaselineSwapSolver):
    """Baseline routing with expanded pool universe and benchmark hooks."""

    def initialize(self, config: dict[str, Any]) -> None:
        super().initialize(config)
        self._augment_known_pools()
        self._benchmark_seen: dict[str, float] = {}

    def _augment_known_pools(self) -> None:
        """Merge extra pools into the baseline static discovery list."""
        from strategies.dex_aggregator import baseline_solver as bl

        for chain_id, addrs in _EXTRA_KNOWN_POOLS.items():
            existing = bl._KNOWN_POOLS.setdefault(chain_id, [])
            seen = {a.lower() for a in existing}
            for addr in addrs:
                low = addr.lower()
                if low not in seen:
                    existing.append(addr)
                    seen.add(low)
        # Prefer probing the 0.01% tier on Base when factory-searching.
        if _EXTRA_FEE_TIERS:
            bl._FEE_TIERS = sorted(set(bl._FEE_TIERS) | set(_EXTRA_FEE_TIERS))

    def on_benchmark_start(self, intent_count: int) -> None:
        self._benchmark_seen.clear()
        logger.info("mino-competitive: benchmark batch size=%d", intent_count)

    def on_benchmark_end(self, results: list[dict[str, Any]]) -> None:
        if results:
            scores = [float(r.get("score", 0) or 0) for r in results]
            logger.info(
                "mino-competitive: batch avg_score=%.4f max=%.4f n=%d",
                sum(scores) / len(scores),
                max(scores),
                len(scores),
            )

    def metadata(self) -> SolverMetadata:
        base = super().metadata()
        author = os.environ.get(
            "MINOTAUR_SOLVER_AUTHOR",
            "5FNoFfyuCdfZAU3Xe6XyWYLz4A4K4DRduY8S4Btafyubf",
        )
        return SolverMetadata(
            name=os.environ.get("MINOTAUR_SOLVER_NAME", "mino-competitive-solver"),
            version=os.environ.get("MINOTAUR_SOLVER_VERSION", "1.0.0"),
            author=author,
            description=(
                "Extended BaselineSwapSolver: extra Uni V3 pools on ETH/Base, "
                "wider fee-tier discovery, cross-DEX executable routing."
            ),
            supported_chains=base.supported_chains,
            supported_intent_types=base.supported_intent_types,
        )
