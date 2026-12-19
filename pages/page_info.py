# --------------------
# Author : Serge Zaugg
# Description : text-only page with general info
# --------------------

import streamlit as st
from streamlit import session_state as ss

c1, c2, c3 = st.columns([30, 30, 2])
with c1:
    with st.container(border=True):
        st.markdown("""
        #### About this web-app:  
        FluNet Explorer provides an interactive overview of global influenza virus detections using data from the WHO FluNet surveillance system.
        Explore trends across countries and WHO regions and track changes over time.
        Interactive visualizations highlight recent activity and deviations from historical baselines.
        Explore geographic patterns to identify countries with increasing or unusually high detection levels.
        Data are retrieved from the WHO API and updated as new surveillance reports become available.
        Reported detections reflect surveillance and testing practices, which vary across countries and over time.
        This app is an exploratory data analysis tool, not a substitute for official public health assessments.
        """)

    with st.container(border=True):
        st.markdown("""
        #### Data source:  
        Data is downloaded from the WHO API  
        `https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv`
        """)

    with st.container(border=True):
        st.markdown("""
        #### Author:
        Serge Zaugg ( 
        [GitHub](https://github.com/sergezaugg))
        """)

with c2:

    with st.container(border=True):
        st.markdown("""
        #### Analysis Methods:  
        For detailed methods description please consult documentation of dedicated Python package on GitHub 

        GitHub Link: [10_flunet_preprocessing](https://github.com/sergezaugg/10_flunet_preprocessing)

        Here a brief Summary:

        Historical Baseline Threshold (HBT) attempts to estimate the expected upper range of normal (out-of-season) weekly fluctuations, while accounting 
        for missing values and avoiding unrealistically low baselines.
        The **Trend** measures the weekly rate of change in cases relative to the HBT, based on 
        recent data, and is expressed as percent change per week.
        The **Burden** measures the average recent case count relative to the HBT, 
        expressed as a ratio where values above 1 indicate case levels exceeding HBT.


        """)


    with st.container(border=True):
        st.markdown("""
        #### Analysis Parameters:  
        """)
        st.write(ss.preproc_par)

