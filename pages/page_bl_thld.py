# --------------------
# Author : Serge Zaugg
# Description : assess baseline values
# --------------------

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit import session_state as ss

from src.utils_pages import filter_a_country, filter_a_data_source


@st.cache_data()
def keep_n_most_recent_weeks_2(df, ref_date, keep_n_weeks):
    """keep only n most recent weeks with respect to values in current df"""
    cutoff_week = ref_date - pd.Timedelta(weeks=keep_n_weeks, days=1)
    df = df[df["ISO_WEEKSTARTDATE"] > cutoff_week]
    # return time range
    xrange = [ref_date - pd.Timedelta(weeks=keep_n_weeks, days=1), ref_date]
    return df, xrange


# build control items in sidebar
indx = int(np.where(ss.ALL_COUNTRIES == "CHE")[0][0])
with st.sidebar:
    st.markdown(""":primary[Technical diagnostics HBT] """)
    # st.divider()
    selected_country = st.selectbox(
        "Choose a Country:",
        options=ss.ALL_COUNTRIES,
        placeholder="Type or select a country...",
        index=indx,
        key="asdvadsasd",
    )
    sel_data_source = st.radio(
        label="Data Source",
        options=["SENTINEL", "NONSENTINEL", "NOTDEFINED"],
        index=0,
        key="jfhgzehrnshdg ",
    )


# get bl thlds
df02 = ss.df_data
df02 = filter_a_data_source(df02, sel_data_source)
df02 = filter_a_country(df02, selected_country)
df02, _ = keep_n_most_recent_weeks_2(
    df02, ref_date=ss.ts_today, keep_n_weeks=ss.time_range_basli
)
df_plot = df02

df01 = ss.df_metri_merged[
    ["COUNTRY", "ORIGIN_SOURCE", "INF_ALL_QUANT", "INF_ALL_MAD", "INF_ALL_BASELINE"]
]
df01 = filter_a_data_source(df01, sel_data_source)
df01 = filter_a_country(df01, selected_country)

# st.write(df01)

if df_plot.shape[0] > 0:
    fig = px.line(
        df_plot,
        x="ISO_WEEKSTARTDATE",
        y="INF_ALL",
        height=400,
    )

    # df_metri["INF_ALL_BASELINE"] = df_metri["INF_ALL_QUANT"] + (ss.mad_factor*df_metri["INF_ALL_MAD"])
    qua = df01["INF_ALL_QUANT"].item()
    mad = df01["INF_ALL_MAD"].item()
    mad_low = qua - (ss.mad_factor * mad)
    mad_upe = qua + (ss.mad_factor * mad)
    hbt = df01["INF_ALL_BASELINE"].item()

    # st.write("HBT: ", hbt)
    if not np.isnan(hbt):
        fig.add_hline(
            y=hbt,
            line_width=1,
            line_dash="dot",
            line_color="red",
            annotation_text="HBT",
            annotation_position="left",
            annotation_xshift=-30,
        )
        fig.add_hline(
            y=qua,
            line_width=3,
            line_dash="dot",
            line_color="gray",
            annotation_text="Quantile",
            annotation_position="right",
            annotation_xshift=10,
        )
        fig.add_hline(
            y=mad_low,
            line_width=3,
            line_dash="dash",
            line_color="blue",
            annotation_text=("-" + str(ss.mad_factor) + " MAD"),
            annotation_position="right",
            annotation_xshift=10,
        )
        fig.add_hline(
            y=mad_upe,
            line_width=3,
            line_dash="dash",
            line_color="blue",
            annotation_text=("+" + str(ss.mad_factor) + " MAD"),
            annotation_position="right",
            annotation_xshift=10,
        )

    fig.update_layout(margin=dict(l=240, r=240, t=20, b=20))
    fig.update_yaxes(range=[0, None])
    fig.update_xaxes(
        showline=True,
        linewidth=1.8,
        mirror=True,
        showticklabels=True,
        ticks="inside",
    )
    fig.update_yaxes(showline=True, linewidth=1.8, mirror=True)

    with st.container(border=True):
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

    with st.container(border=True, height=150):
        st.markdown(f""" 
        Latest {int(ss.time_range_basli)} weeks ({ss.time_range_basli / 52} years) are used to compute 
        Historical Baseline Threshold (HBT) and shown here.
        """)
