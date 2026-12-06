#!/bin/bash
set +e
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py /app/tests/test_arguments.py /app/tests/test_options.py -rA
status=$?
if [ "$status" -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
exit 0