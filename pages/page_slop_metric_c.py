# --------------------
# Author : Serge Zaugg
# Description : trend (slope)
# --------------------

import pandas as pd
import streamlit as st
from streamlit import session_state as ss

from src.utils_pages import filter_a_data_source, select_top_n_highest_slope
from src.utils_plots import (
    generate_minitrace_grid_trend
)

with st.sidebar:
    st.markdown(""":primary[Countries with highest trend]""")
    all_recent_dates = pd.Series(
        ss.df_metri_ma["ISO_WEEKSTARTDATE"].unique()
    ).sort_values()
    sel_data_source = st.radio(
        label="Data Source",
        options=["COMBINED", "SENTINEL", "NONSENTINEL", "NOTDEFINED"],
        index=0,
        key="xcndhfgetr",
    )
    sel_date = st.select_slider(
        "Filter by recency",
        options=all_recent_dates,
        format_func=lambda x: x.strftime("%y-%m-%d"),
        key="tbnhfgdbefrth",
    )

# apply user's choice
df_metri_ma = ss.df_metri_ma[ss.df_metri_ma["ISO_WEEKSTARTDATE"] >= sel_date]

# spec for COMBINED
if sel_data_source == "COMBINED":
    df_metri = df_metri_ma[df_metri_ma["perc_change_is_max"] == True]
    
    # diagnostics 
    # df_duplicates = df_metri[df_metri.duplicated(subset=["COUNTRY", "perc_change_is_max"],keep=False)]
    # st.write(df_duplicates)
    # quick fix (should go to upstream package)
    df_metri = df_metri.drop_duplicates(subset=["COUNTRY", "perc_change_is_max"], keep="first")
    
    # get correct traces via the merge-mask trick
    df_mask = df_metri[["COUNTRY", "ORIGIN_SOURCE"]]
    df_trace = df_mask.merge(
        ss.df_trace_ma, on=["COUNTRY", "ORIGIN_SOURCE"], how="left"
    )
else:
    df_metri = filter_a_data_source(df_metri_ma, sel_data_source)
    df_trace = filter_a_data_source(ss.df_trace_ma, sel_data_source)

# select top X
df_metri = select_top_n_highest_slope(df_metri, n=100000, sorting_var="PERC_CHANGE")




# ------------------
# paginations 

items_per_page = 16
total_pages = (len(df_metri) + items_per_page - 1) // items_per_page

with st.container(horizontal=True, horizontal_alignment="center", gap = 100):
    st.text("Select a page: " )
    page = st.pagination(
        num_pages=total_pages,
        max_visible_pages=15,
        width="content",
        # key = "k_page_burd01"
        )
    start_idx = (page - 1) * items_per_page
    end_idx = start_idx + items_per_page
    st.text("Showing Rank " + str(start_idx+1) + " to " + str(end_idx))
    st.caption("(" + str(items_per_page) + " plots per page)")

df_metri_page = df_metri[start_idx:end_idx]

st.divider()

generate_minitrace_grid_trend(
    df = df_metri_page, 
    df_trace = df_trace, 
    trace_x_range = ss.trace_x_range_ma, 
    stats_x_range = ss.stats_x_range_ma,   
    n_rows = 4, 
    rowheight = 150
    )



