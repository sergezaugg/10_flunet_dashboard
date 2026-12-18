# --------------------
# Author : Serge Zaugg
# Description : misc stuff
# --------------------

import os
import streamlit as st
from streamlit import session_state as ss
from flunet_cached import download_flunet_data

DEPLOY_MODE = os.getenv("DEPLOY_MODE", "direct")

st.write("Deployment mode: ", DEPLOY_MODE)

st.write("Preprocessing parameters: ", ss.preproc_par)

# classic streamlit deploy : download and pre-process
if DEPLOY_MODE == "direct":
    c1, c2 = st.columns([15, 50])
    with c1:
        # code for maintenance mode
        try:
            refreshcode = st.secrets["refreshcode"]  # st depl
        except (KeyError, FileNotFoundError):
            refreshcode = os.getenv("CODE", "")  # simple docker depl
        dev_mode = (
            st.text_input("🛠️ Maintenance access: enter code", value="", type="password")
            == refreshcode
        )
        if dev_mode:
            with st.container(border=True, height=400):
                if st.button("🔄 Refresh data"):
                    del ss["df_data"]
                    download_flunet_data.clear()
                    st.rerun()
