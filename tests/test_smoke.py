#--------------------             
# Author : Serge Zaugg
# Description : test function fo CI
# python -m pytest tests/test_smoke.py -v -s
#--------------------

from pathlib import Path
from streamlit.testing.v1 import AppTest

# Project root (one level above tests/)
ROOT = Path(__file__).resolve().parent.parent

files = [
    "app.py",
]

def test_streamlit_apps():

    for file in files:
        filepath = ROOT / file

        print(f"Testing {filepath}...")

        app = AppTest.from_file(
            str(filepath),
            default_timeout=60
        ).run()

        if app.exception:
            for error in app.exception:
                print(error.message)

            raise RuntimeError(f"Streamlit app failed: {file}")

    print("All smoke tests passed!")



    