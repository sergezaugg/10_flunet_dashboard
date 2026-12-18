# --------------------
# Author : Serge Zaugg
# Description : flu burden from past few weeks
# --------------------

import pandas as pd
import streamlit as st
from streamlit import session_state as ss

from src.utils_pages import filter_a_data_source, select_top_n_highest_slope
from src.utils_plots import (
    make_metric_items_baseline,
    make_mini_trace_baseline,
)


with st.sidebar:
    st.markdown(""":primary[Countries with highest burden]""")
    all_recent_dates = pd.Series(
        ss.df_metri_bl["ISO_WEEKSTARTDATE"].unique()
    ).sort_values()
    sel_data_source = st.radio(
        label="Data Source",
        options=["COMBINED", "SENTINEL", "NONSENTINEL", "NOTDEFINED"],
        index=0,
        key="k_abcvbfg_02",
    )
    sel_top_n = st.select_slider(
        "Top N to Display", options=[10, 20, 30], value=20, key="k_burd_top_n"
    )
    sel_thld = st.slider(
        "Min Burden value to Display",
        min_value=0.0,
        max_value=10.0,
        value=1.0,
        step=0.1,
        key="dfrqqsxcv",
    )
    sel_date = st.select_slider(
        "Filter by recency",
        options=all_recent_dates,
        format_func=lambda x: x.strftime("%y-%m-%d"),
        key="k_burd_recency",
    )

# apply user's choice
df_metri_bl = ss.df_metri_bl[ss.df_metri_bl["ISO_WEEKSTARTDATE"] >= sel_date]

# spec for COMBINED
if sel_data_source == "COMBINED":
    df_metri = df_metri_bl[df_metri_bl["rel_burden_is_max"] == True]
    # get correct traces via the merge-mask trick
    df_mask = df_metri[["COUNTRY", "ORIGIN_SOURCE"]]
    df_trace = df_mask.merge(
        ss.df_trace_bl, on=["COUNTRY", "ORIGIN_SOURCE"], how="left"
    )
else:
    df_metri = filter_a_data_source(df_metri_bl, sel_data_source)
    df_trace = filter_a_data_source(ss.df_trace_bl, sel_data_source)


# keep only if
df_metri = df_metri[df_metri["REL_BURDEN"] > sel_thld]

# select top X
df_metri = select_top_n_highest_slope(df_metri, n=sel_top_n, sorting_var="REL_BURDEN")


# ------------------
# display

rowheight = 150

# smart way to fill in by rows (using st columns )
with st.container(border=False, height=680):
    c1, c2, c3, c4, c5, c6, c7, c8 = st.columns([50, 100, 50, 100, 50, 100, 50, 100])
    col_pairs = [(c1, c2), (c3, c4), (c5, c6), (c7, c8)]
    for i, row in df_metri.iterrows():
        c_metric, c_plot = col_pairs[i % 4]
        with c_metric:
            make_metric_items_baseline(row, rowheight)
        with c_plot:
            make_mini_trace_baseline(
                row, rowheight, df_trace, ss.trace_x_range_bl, ss.stats_x_range_bl
            )
st.caption("Tip: Scroll down to see more")






