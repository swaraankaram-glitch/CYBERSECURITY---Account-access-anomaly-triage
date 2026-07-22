"""
Dashboard Styling
"""

import streamlit as st


def load_css():

    st.markdown(
        """
<style>

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
}

div[data-testid="metric-container"]{

    background:#161B22;

    border-radius:12px;

    border:1px solid #30363d;

    padding:15px;
}

.stButton>button{

    width:100%;

    border-radius:10px;

    height:45px;

    font-weight:bold;
}

hr{

    border:1px solid #30363d;
}

.sidebar .sidebar-content{

    background:#111827;
}

footer{

    visibility:hidden;
}

header{

    visibility:hidden;
}

</style>
        """,
        unsafe_allow_html=True
    )