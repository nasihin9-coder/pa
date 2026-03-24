import streamlit as st
import pandas as pd

st.set_page_config(page_title="Soil Monitoring System", layout="wide")
st.title("🌡️ Soil Heat-Salinity Monitoring System")

# 初始化 Session State
if 'dh' not in st.session_state: st.session_state['dh'] = 8.0e-5
if 'q' not in st.session_state: st.session_state['q'] = 2.0e-6

# 侧边栏设置
st.sidebar.header("Configuration")
st.session_state['dh'] = st.sidebar.number_input("Dispersion (Dh)", value=st.session_state['dh'], format="%.1e")
st.session_state['q'] = st.sidebar.number_input("Flux (q)", value=st.session_state['q'], format="%.1e")

uploaded_file = st.file_uploader("Upload Experimental Data (CSV)", type="csv")

if uploaded_file:
    st.session_state['df'] = pd.read_csv(uploaded_file)
    st.success("✅ Data uploaded! Please select analysis page from sidebar.")
else:
    st.info("👋 Please upload a CSV file to start.")
