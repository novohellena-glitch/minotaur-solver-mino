# v2 includes web3 + aiohttp (required for network-free screening builds).
# Build locally: cd minotaur/platform/base-images/solver-base && ./build.sh
FROM ghcr.io/subnet112/solver-base:v2

COPY requirements.txt /app/solver/requirements.txt
RUN pip install --no-cache-dir -r /app/solver/requirements.txt

COPY . /app/solver/
WORKDIR /app/solver
