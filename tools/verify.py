"""Compatibility entry point for integrated snapshot verification."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name('verify_integration.py')), run_name='__main__')
