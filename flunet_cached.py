#--------------------             
# Author : Serge Zaugg
# Description : helper script to mak custom st.cached functions available to multiple scripts
#--------------------       

import streamlit as st
from flunet_preproc import download_flunet_data, prepare_flunet_data

download_flunet_data = st.cache_data(download_flunet_data)
prepare_flunet_data = st.cache_data(prepare_flunet_data)
