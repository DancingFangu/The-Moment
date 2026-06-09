#!/bin/bash

source .venv/bin/activate

python -m pytest

python -m moment.main
