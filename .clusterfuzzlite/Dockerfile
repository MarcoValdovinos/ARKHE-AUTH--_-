FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:29c5f0e277a3f17bb6f401c046a8f0e232d1fbf87a87e27481d6374c3b242671
COPY . $SRC/repo
WORKDIR $SRC/repo
RUN pip install --require-hashes -r requirements.txt && pip install --require-hashes -r .clusterfuzzlite/requirements-fuzz.txt
