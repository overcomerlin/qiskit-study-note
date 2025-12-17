#!/bin/bash

python3 -m venv myenv

source ./myenv/bin/activate

pip install --upgrade pip

pip install qiskit qiskit-optimization qiskit-algorithms

python3 ./qiskit-study.py

deactivate

rm -rf ./myenv