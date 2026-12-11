FROM alpine:3.21

LABEL org.opencontainers.image.title="pipeline-2" \
      org.opencontainers.image.description="Synthetic demonstration container for pipeline-2; not intended for clinical or production use."

WORKDIR /demo
COPY VERSION ./VERSION
COPY README.md ./README.md
