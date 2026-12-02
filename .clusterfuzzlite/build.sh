#!/bin/bash
set -e
cd $SRC/repo
compile_python_fuzzer fuzz_sign.py
