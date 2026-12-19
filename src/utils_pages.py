# --------------------
# Author : Serge Zaugg
# Description : functions - streamlit chunks
# --------------------

import pandas as pd
import streamlit as st


@st.cache_data()  # filter_data
def filter_data_region(df, who_regions=["EUR"], fse_regions=["aa"], itz_regions=["bb"]):
    """
    aaaa
    """
    df = df.copy()
    # select based on WHOREGION
    df = df[df["WHOREGION"].isin(who_regions)]
    # select based on FLUSEASON
    df = df[df["FLUSEASON"].isin(fse_regions)]
    # select based on ITZ
    df = df[df["ITZ"].isin(itz_regions)]
    # check
    n_countries = pd.Series(df["COUNTRY"].unique()).value_counts().shape
    return (df, n_countries)


@st.cache_data()
def filter_several_countries(df, countries):
    df = df[df["COUNTRY"].isin(countries)]
    n_countries = pd.Series(df["COUNTRY"].unique()).value_counts().shape
    return df, n_countries


@st.cache_data()
def filter_a_country(df, c):
    df = df[df["COUNTRY"] == c]
    return df


@st.cache_data()
def filter_a_data_source(df, c):
    df = df[df["ORIGIN_SOURCE"] == c]
    return df


@st.cache_data
def select_top_n_highest_slope(df, n, sorting_var):
    """select top-n with highest slope in df"""
    df = df.dropna(subset=[sorting_var])
    df = df.sort_values(by = [sorting_var, "COUNTRY"], ascending=False)
    df = df.iloc[0:n].reset_index(drop=True)
    return df


@st.cache_data
def prepre_for_pages_10_13(df, xvar):
    df["ISO_WEEKSTARTDATE_str"] = "" + df["ISO_WEEKSTARTDATE"].dt.strftime("%Y-%m-%d")
    df = df.sort_values(xvar, ascending=False)
    return df


# @st.cache_data
def prepre_for_pages_b(df, xvar):
    df = df.dropna(subset=[xvar])
    return df


@st.cache_data
def rm_if_stat_na_per_source(df_dat00, df_dat01, df_dat02, df_dat03, xvar):
    """Helper function to prepare data for geo pages"""
    df_fresh = pd.DataFrame(
        {
            "SOURCE": ["aaaa"],
            "SENTINEL": [df_dat00["COUNTRY"].nunique()],
            "NONSENTINEL": [df_dat01["COUNTRY"].nunique()],
            "NOTDEFINED": [df_dat02["COUNTRY"].nunique()],
        }
    )

    df_dat00 = prepre_for_pages_b(df_dat00, xvar=xvar)
    df_dat01 = prepre_for_pages_b(df_dat01, xvar=xvar)
    df_dat02 = prepre_for_pages_b(df_dat02, xvar=xvar)
    df_dat03 = prepre_for_pages_b(df_dat03, xvar=xvar)

    df_with_slope = pd.DataFrame(
        {
            "SOURCE": ["Analysable"],
            "SENTINEL": [df_dat00["COUNTRY"].nunique()],
            "NONSENTINEL": [df_dat01["COUNTRY"].nunique()],
            "NOTDEFINED": [df_dat02["COUNTRY"].nunique()],
        }
    )

    # construct a small info data frame
    # dat_info = pd.concat(
    #     [df_fresh, df_with_slope], axis=0, ignore_index=True
    dat_info = (df_with_slope    
    ).T.reset_index()
    dat_info.columns = ["a", "b"]
    dat_info.columns = dat_info.loc[dat_info["a"] == "SOURCE"].iloc[0]
    dat_info = dat_info.drop(
        dat_info.index[dat_info["SOURCE"] == "SOURCE"][0]
    ).reset_index(drop=True)

    return df_dat00, df_dat01, df_dat02, df_dat03, dat_info
