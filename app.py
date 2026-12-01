#--------------------             
# Author : Serge Zaugg
# Description : Main streamlit entry point
# run locally : streamlit run stmain.py
#--------------------

import pandas as pd
import streamlit as st
from streamlit import session_state as ss
from pathlib import Path
# from src.utils_preproc import download_flunet_data
# from src.utils_preproc import preprocess_flunet_data, get_latest_date_per_group
# from src.utils_preproc import compute_recent_slope, compute_recent_level, combine_bl_and_slope_summaries
from flunet_preproc import download_flunet_data, prepare_flunet_data
from config import FLUNET_DATA_URL



#------------------------------
# prepare app 
st.set_page_config(layout = "wide", initial_sidebar_state = "expanded", page_title="Global Influenza Explorer", page_icon='pics/z_logo_red.png')

# load styles 
css = Path("styles/styles.css").read_text(encoding="utf-8")
st.html(f"<style>{css}</style>")
# beta info top-left, v & (c) info bottom-left, logo
st.html("""<div class="beta-info">BETA</div>""")
st.html("""<div class="app-label">v0.11.5-β<br>© 2026 Serge Zaugg</div>""")
st.logo(image='pics/z_logo_red.png', size="large", link="https://github.com/sergezaugg")
pd.set_option('display.max_rows', 500)

#------------------------------
# prepare data once on session startup 
# Functions cached across sessions for the lifetime of the running app.
# Cache of download_flunet_data() cleared on 'refresh', triggering re-run of data prep
if "df_data" not in ss:


    param_li = {
        "max_countries_in_plots" : 20,
        "nw_global" : 6, # weeks from ref to be used for stats 
        "top_n" : 5, # how much to show in 'top' pages
        # (1) advanced pre-processing (slope / percent change)
        "nw_ma" : 20, # 15
        "ma_bin_size" : 3, # 4
        "ma_degree" : 1,
        "nw_slo" : 6, 
        # (2) advanced pre-processing (burden / above Baseline)
        "time_range_basli" : 52*4,
        "quantile_val" : 0.50, # 0.65 # originally 0.65
        "mad_factor" : 0.5,
        "tol_thld" : 10, # 10
        "na_thld" : 0.40, # tolerance for prop NAs 
        "time_range_trace" : 24,
        "time_range_stats" : 6
    }


    

    #------------------------------
    # initialize session state (constant values)
    ss.max_countries_in_plots = 20
    ss.nw_global = 6 # weeks from ref to be used for stats 
    ss.top_n = 5 # how much to show in 'top' pages
    # ss.nw_for_demo = 52*4
    # (1) advanced pre-processing (slope / percent change)
    ss.nw_ma = 20 # 15
    ss.ma_bin_size = 3 # 4
    ss.ma_degree = 1
    ss.nw_slo = ss.nw_global 
    # (2) advanced pre-processing (burden / above Baseline)
    ss.time_range_basli = 52*4
    ss.quantile_val = 0.50 # 0.65 # originally 0.65
    ss.mad_factor = 0.5
    ss.tol_thld = 10 # 10
    ss.na_thld = 0.40 # tolerance for prop NAs 
    ss.time_range_trace = 24
    ss.time_range_stats = ss.nw_global

    #------------------------------
    # download and pre-process (do once)
    df_dat, ss.ts_download, ss.sha256_download, ss.dl_status = download_flunet_data(FLUNET_DATA_URL = FLUNET_DATA_URL)
    ss.ts_today = ss.ts_download

    prep_li = prepare_flunet_data(df_dat, par = param_li, ts_today = ss.ts_download)
    # prep_li.keys()
    
    # ----------------------------------
    ss.df_data = prep_li['df_data']

    # initialize data dependent objects in ss
    ss.df_latest_data = prep_li['df_latest_data']

    # (1) advanced pre-processing (Slope)
    ss.df_trace_ma = prep_li['df_trace_ma']
    ss.trace_x_range_ma = prep_li['trace_x_range_ma']
    ss.stats_x_range_ma = prep_li['stats_x_range_ma']

    ss.df_trace_bl = prep_li['df_trace_bl']
    ss.trace_x_range_bl = prep_li['trace_x_range_bl']
    ss.stats_x_range_bl = prep_li['trace_x_range_bl']

    # (3) combine bl and slope summaries
    ss.df_metri_merged = prep_li['df_metri_merged']

   




    #------------------------------
    # put data-dependent values into ss
    if "ts_latest_data" not in ss:
        ss.ts_latest_data   = ss.df_data['ISO_WEEKSTARTDATE'].max()
    if "date_range_dt" not in ss:
        ss.date_range_dt    = [ss.df_data["ISO_WEEKSTARTDATE"].min().date(), ss.df_data["ISO_WEEKSTARTDATE"].max().date()]
    if "top3_weeks" not in ss:
        ss.top3_weeks       =  ss.df_data["ISO_WEEKSTARTDATE"].drop_duplicates().sort_values(ascending=False).head(3)
    if "delays_days" not in ss:
        ss.delays_days      = ((ss.ts_today - ss.top3_weeks).dt.days).tolist()
    if "WHOREGION_levels" not in ss:
        ss.WHOREGION_levels = ss.df_data["WHOREGION"].unique()
    if "FLUSEASON_levels" not in ss:
        ss.FLUSEASON_levels = ss.df_data["FLUSEASON"].unique()
    if "ITZ_levels" not in ss:
        ss.ITZ_levels       = ss.df_data["ITZ"].unique().tolist()
    if "ALL_COUNTRIES" not in ss:
        ss.ALL_COUNTRIES    = ss.df_data['COUNTRY'].unique()

    #------------------------------
    # set widget defaults here if really needed here!
    ss.setdefault("k_who_06", ['CHE', 'ESP'])

# Protect widget keys from being deleted (for multi-page consistency across clicks)
# official docu Option 4: Interrupt the widget clean-up process
for key in list(st.session_state.keys()):
    st.session_state[key] = st.session_state[key]

# debug
# st.write(ss.df_metri_merged)
# st.write(ss.df_trace_bl)

#------------------------------
# build app's visible  frontend
with st.sidebar:
    st.markdown(f"""## :primary[**Global Influenza Explorer**] """)
    st.markdown("""
    <div style="line-height: 1.3; margin-bottom: 0.9em;">
        <div>Data Hash: <code style="color:#ee2a2a">{}</code></div>
        <div>Downloaded: <code style="color:#ee2a2a">{}</code></div>
        <div>Reference date: <code style="color:#ee2a2a">{}</code></div>
    </div>
    """.format(
        ss.sha256_download[:12], 
        ss.ts_download.strftime("%Y-%m-%d %H:%M"), 
        ss.ts_today.strftime("%Y-%m-%d")),
    unsafe_allow_html=True)
    st.caption(ss.dl_status)
    st.divider()
    
 
# make navigation
p01a = st.Page("pages/page_age1.py", title="Data Age")
p02 = st.Page("pages/page_slop_metric_c.py", title="Trend", default=True)
p03 = st.Page("pages/page_burd_metric_c.py", title="Burden")
p04 = st.Page("pages/page_slop_geo.py", title="Trend")
p05 = st.Page("pages/page_burd_geo.py", title="Burden")
p06 = st.Page("pages/page_traces.py", title="History")
p07 = st.Page("pages/page_ab_type.py", title="Type A vs B")
# p08a = st.Page("pages/page_play.py", title="Interactive illustration")
p08b = st.Page("pages/page_method.py", title="Methods")
p10 = st.Page("pages/page_info.py", title="Info", visibility="hidden")
p11 = st.Page("pages/page_disclaimer.py", title="Disclaimer", visibility="hidden")
p12 = st.Page("pages/page_refresh.py", title="Maintenance", visibility="hidden")
p13 = st.Page("pages/page_bl_thld.py", title="Historic-BL-Threshold")

pages = {
    "Data Age":     [p01a],
    "Metrics Rank": [p02, p03],
    "Metrics Map":  [p04, p05],
    "Explore":      [p06, p07],
    "Methods":      [p08b, p13], #, p08a],
    "About":        [p10],
    "Disclaimer":   [p11],
    "More":         [p12],
}

with st.sidebar:
    st.page_link(p10, label="About", icon=":material/menu_book:", use_container_width=True)
    st.page_link(p11, label="Disclaimer", icon=":material/info:", use_container_width=True)
    st.page_link(p12, label="Maintenance", icon=":material/handyman:", use_container_width=True)
    # st.caption(" ") # small trick to have above text and link-regions aligned
    st.divider()

pg = st.navigation(pages, position="top")

pg.run()

