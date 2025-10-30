#!/bin/bash
# Wrapper script to run musicdl with virtual environment

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Activate virtual environment
source "$SCRIPT_DIR/venv/bin/activate"

# Run the Python script with all arguments
python "$SCRIPT_DIR/musicdl.py" "$@"
