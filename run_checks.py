import io
import os
import sys
from contextlib import redirect_stdout

import pytest

log_path = os.path.join(os.path.dirname(__file__), 'run_checks.log')
stream = io.StringIO()
with redirect_stdout(stream):
    print('START_CHECKS')
    code = pytest.main(['-q', 'tests/test_app.py'])
    print('PYTEST_EXIT', code)

with open(log_path, 'w', encoding='utf-8') as fh:
    fh.write(stream.getvalue())

raise SystemExit(code)
