# --------------------
# Author : Serge Zaugg
# Description : misc stuff
# --------------------


# run locally : streamlit run stmain.py
# pip install --upgrade git+https://github.com/sergezaugg/10_flunet_preprocessing.git@main
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@ae3c91edd98de048ac6a64c754d213408099bae2
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.3
# flunet_preproc @ git+https://github.com/sergezaugg/10_flunet_preprocessing.git@v1.0.5

# ---------------------------
# pip install ruff

# my routine
# ruff check . --select I --fix  # Import sorting
# ruff check . --select F --fix  # Unused imports, undefined variables
# ruff format .


# just re-format
# ruff format --check .
# ruff format --check app.py
# ruff format my_script.py

# chek and fix all problems
# ruff check .
# ruff check . --fix

# check imports
# ruff check app.py --select I
# ruff check app.py --select I --fix
# ruff check . --select I --fix
#
# ruff rule SIM118




#------------------------------------
# detect unused functions, attributes etc.
# pip install vulture
# vulture .
