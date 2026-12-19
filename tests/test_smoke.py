# --------------------
# Author : Serge Zaugg
# Description : test function fo CI
# python -m pytest tests/test_smoke.py -v -s
# --------------------

from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent

def test_streamlit_apps():

    app = AppTest.from_file(str(ROOT / "app.py"),default_timeout=60).run()
    if app.exception:
        raise RuntimeError(
            f"Streamlit app failed: {[e.message for e in app.exception]}"
        )

    pages = sorted((ROOT / "pages").glob("*.py"))

    for page_file in pages:
        page_path = f"pages/{page_file.name}"
        print(f"Testing {page_path}...")
        app.switch_page(page_path=page_path).run()
        if app.exception:
            raise RuntimeError(
                f"Streamlit page failed: {page_file.name}: "
                f"{[e.message for e in app.exception]}"
            )

        