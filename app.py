# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 17:32:56 2026

@author: BBarsch
"""

import streamlit as st

st.write("WELCOME TO STREAMLIT APP")

st.title("THE BIG ONCE")

st.write("Hello, Pokina!")

st.header("Reseach is the best")

number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")


