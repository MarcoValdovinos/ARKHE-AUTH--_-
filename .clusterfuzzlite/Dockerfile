FROM gcr.io/oss-fuzz-base/base-builder-python:latest
COPY . $SRC/repo
WORKDIR $SRC/repo
RUN pip install atheris cryptography dilithium-py pyyaml
