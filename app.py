# --------------------
# Author : Serge Zaugg
# Description : Main streamlit entry point
# --------------------

from pathlib import Path
import pickle
import os
import json

import pandas as pd
import streamlit as st
from streamlit import session_state as ss

from config.config import FLUNET_DATA_URL
from flunet_cached import download_flunet_data, prepare_flunet_data

download_flunet_data = st.cache_data(download_flunet_data)
prepare_flunet_data = st.cache_data(prepare_flunet_data)

DEPLOY_MODE = os.getenv("DEPLOY_MODE", "streamlit")

# ------------------------------
# prepare app
st.set_page_config(
    layout="wide",
    initial_sidebar_state="expanded",
    page_title="Global Influenza Explorer",
    page_icon="pics/z_logo_red.png",
)

# load styles
css = Path("styles/styles.css").read_text(encoding="utf-8")
st.html(f"<style>{css}</style>")
# beta info top-left, v & (c) info bottom-left, logo
st.html("""<div class="beta-info">BETA</div>""")
st.html(f"""<div class="app-label">v0.13.2-β ◇ depl-{DEPLOY_MODE}<br>© 2026 Serge Zaugg</div>""")
st.logo(image="pics/z_logo_red.png", size="large", link="https://github.com/sergezaugg")
pd.set_option("display.max_rows", 500)

# ------------------------------
# prepare data once on session startup
# Functions cached across sessions for the lifetime of the running app.
# Cache of download_flunet_data() cleared on 'refresh', triggering re-run of data prep
if "df_data" not in ss:

    # ------------------------------
    # initialize session state (constant values)
    ss.max_countries_in_plots = 20

    # classic streamlit deploy : download and pre-process 
    if DEPLOY_MODE == "streamlit":
        config_file = os.getenv("PARAM_CONFIG", "config/params.json")
        with open(config_file, encoding="utf-8") as f:
            param_li = json.load(f)
        df_dat_tmp, ts_download_tmp, sha256_download_tmp, dl_status_tmp = download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)
        prep_li = prepare_flunet_data(df_dat_tmp, param_li, ts_download_tmp, sha256_download_tmp, dl_status_tmp)
    # Docker deploy : get prepared data from docker volume
    elif DEPLOY_MODE == "docker":
        # DATA_DIR = Path("D:/data")
        DATA_DIR = Path("/data")
        files = sorted(DATA_DIR.glob("flunet_data*.pkl"))
        if not files:
            raise FileNotFoundError("No FluNet data files found")
        latest_file = files[-1]
        with open(latest_file, "rb") as f:
            prep_li = pickle.load(f)
    else:
        raise ValueError(f"Unknown DEPLOY_MODE: {DEPLOY_MODE}")

    # prep_li.keys()
    ss.ts_today        = prep_li["ts_download"]
    ss.ts_download     = prep_li["ts_download"]
    ss.sha256_download = prep_li["sha256_download"]
    ss.dl_status       = prep_li["dl_status"]

    # quick fix 
    prep_li["df_data"] = prep_li["df_data"].dropna(subset=["COUNTRY"]) 

    # ----------------------------------
    # initialize data dependent objects in ss
    ss.df_data = prep_li["df_data"]
    # (1) advanced pre-processing (Slope)
    ss.df_trace_ma = prep_li["df_trace_ma"]
    ss.trace_x_range_ma = prep_li["trace_x_range_ma"]
    ss.stats_x_range_ma = prep_li["stats_x_range_ma"]
    ss.df_trace_bl = prep_li["df_trace_bl"]
    ss.trace_x_range_bl = prep_li["trace_x_range_bl"]
    ss.stats_x_range_bl = prep_li["stats_x_range_bl"]
    # (3) combine bl and slope summaries
    ss.df_metri_bl = prep_li["df_metri_bl"]
    ss.df_metri_ma = prep_li["df_metri_ma"]

    # ------------------------------
    # put data-dependent values into ss
    if "WHOREGION_levels" not in ss:
        ss.WHOREGION_levels = ss.df_data["WHOREGION"].unique()
    if "FLUSEASON_levels" not in ss:
        ss.FLUSEASON_levels = ss.df_data["FLUSEASON"].unique()
    if "ITZ_levels" not in ss:
        ss.ITZ_levels = ss.df_data["ITZ"].unique().tolist()
    if "ALL_COUNTRIES" not in ss:
        ss.ALL_COUNTRIES = ss.df_data["COUNTRY"].unique()

    # ------------------------------
    # set widget defaults here if really needed here!
    ss.setdefault("k_who_06", ["CHE", "ESP"])

# Protect widget keys from being deleted (for multi-page consistency across clicks)
# official docu Option 4: Interrupt the widget clean-up process
for key in list(st.session_state.keys()):
    st.session_state[key] = st.session_state[key]

# debug
# st.write(ss.df_trace_bl)

# ------------------------------
# build app's visible  frontend
with st.sidebar:
    st.markdown("""## :primary[**Global Influenza Explorer**] """)
    st.markdown(
        """
    <div style="line-height: 1.3; margin-bottom: 0.9em;">
        <div>Data Hash: <code style="color:#ee2a2a">{}</code></div>
        <div>Downloaded: <code style="color:#ee2a2a">{}</code></div>
        <div>Reference date: <code style="color:#ee2a2a">{}</code></div>
    </div>
    """.format(
            ss.sha256_download[:12],
            ss.ts_download.strftime("%Y-%m-%d %H:%M"),
            ss.ts_today.strftime("%Y-%m-%d"),
        ),
        unsafe_allow_html=True,
    )
    st.caption(ss.dl_status)
    st.divider()


# make navigation
p02 = st.Page("pages/page_slop_metric_c.py", title="Trend", default=True)
p03 = st.Page("pages/page_burd_metric_c.py", title="Burden")
p04 = st.Page("pages/page_slop_geo.py", title="Trend")
p05 = st.Page("pages/page_burd_geo.py", title="Burden")
p06 = st.Page("pages/page_traces.py", title="History")
p07 = st.Page("pages/page_ab_type.py", title="Type A vs B")
p08b = st.Page("pages/page_method.py", title="Methods")
p10 = st.Page("pages/page_info.py", title="Info", visibility="hidden")
p11 = st.Page("pages/page_disclaimer.py", title="Disclaimer", visibility="hidden")
p12 = st.Page("pages/page_refresh.py", title="Maintenance", visibility="hidden")
p13 = st.Page("pages/page_bl_thld.py", title="Historic-BL-Threshold")

pages = {
    "Metrics Rank": [p02, p03],
    "Metrics Map": [p04, p05],
    "Explore": [p06, p07],
    "Methods": [p08b, p13],
    "About": [p10],
    "Disclaimer": [p11],
    "More": [p12],
}

with st.sidebar:
    st.page_link(p10, label="About", icon=":material/menu_book:", width="stretch")
    st.page_link(p11, label="Disclaimer", icon=":material/info:", width="stretch")
    st.page_link(p12, label="Maintenance", icon=":material/handyman:", width="stretch")
    # st.caption(" ") # small trick to have above text and link-regions aligned
    st.divider()

pg = st.navigation(pages, position="top")

pg.run()
