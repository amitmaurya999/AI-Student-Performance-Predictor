import streamlit as st

def load_css():

    st.markdown("""
    <style>

    .main{
        background-color:#F7F9FC;
    }

    h1{
        color:#1E3A8A;
        font-weight:bold;
    }

    h2{
        color:#2563EB;
    }

    .stButton>button{
        width:100%;
        background:#2563EB;
        color:white;
        border-radius:10px;
        height:50px;
        font-size:18px;
        border:none;
    }

    .stButton>button:hover{
        background:#1E40AF;
    }

    .metric-card{

        background:white;

        padding:20px;

        border-radius:15px;

        box-shadow:0px 5px 12px rgba(0,0,0,0.15);

        text-align:center;
    }

    .prediction-card{

        background:#DCFCE7;

        padding:25px;

        border-radius:15px;

        font-size:22px;

        color:#065F46;

        font-weight:bold;
    }

    </style>
    """, unsafe_allow_html=True)