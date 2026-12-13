# ClusterFuzzLite build image for camt053-mcp (Python / Atheris).
# Used by the .github/workflows/cflite-*.yml workflows to build the fuzz
# targets in fuzz/ against the OSS-Fuzz Python base image.
# Pinned by digest for supply-chain reproducibility; kept current by Dependabot
# (docker ecosystem in .github/dependabot.yml). Tag: latest as of 2026-10-20.
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:16f13dd66aec0bc6bfd80ede8a523f14d641c5e6dbb36f9ba4e7113d75122ab2

COPY . $SRC/camt053-mcp
WORKDIR $SRC/camt053-mcp
COPY .clusterfuzzlite/build.sh $SRC/build.sh
