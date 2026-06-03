# minotaur-solver-mino

Competitive Minotaur (SN112) miner submission built on [subnet112/minotaur-solver](https://github.com/subnet112/minotaur-solver).

## What is different

- `MinoCompetitiveSolver` extends `BaselineSwapSolver`
- Extra Uniswap V3 pool addresses on Ethereum (1) and Base (8453)
- Wider fee-tier factory search
- Metadata author defaults to your registered hotkey SS58 via `MINOTAUR_SOLVER_AUTHOR`

## Local test (recommended first)

```bash
cd /opt/mywork/minotaur
make testnet-up
export VALIDATOR_URL=http://localhost:18080

cd /opt/mywork/minotaur-solver-mino
git add -A && git commit -m "mino competitive solver v1"
# file:// submit for local testnet only:
python -m minotaur_subnet.miner.main submit \
  --repo-url "file:///opt/mywork/minotaur-solver-mino" \
  --commit-hash "$(git rev-parse HEAD)" \
  --hotkey default \
  --validator-url "$VALIDATOR_URL"
```

## Mainnet submit

1. Create a **new** GitHub repo (private is fine).
2. Push this directory (do **not** commit GitHub tokens).
3. Register wallet `mino` / hotkey `hotkey1` on netuid 112 (already done → UID 54).
4. Submit:

```bash
python -m minotaur_subnet.miner.main submit \
  --repo-url "https://github.com/YOUR_USER/minotaur-solver-mino.git" \
  --commit-hash "$(git rev-parse HEAD)" \
  --hotkey hotkey1 \
  --wallet-path ~/.bittensor/wallets \
  --validator-url https://api.minotaursubnet.com \
  --poll
```

## Honest expectations

This solver is a **strong baseline+** fork, not a guaranteed champion. Winning requires beating the current champion benchmark by **≥0.5%** on live scenarios. Iterate using local testnet scores before mainnet submits.
