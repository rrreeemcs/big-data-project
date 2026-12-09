# Big Data Project - app.py

"""
Hosts and runs the Streamlit UI frontend.
Simply calls main and showcases all visualizations and analysis.
"""

# Imports
import streamlit as st
from streamlit_ui import streamlit_sections

def configs():
    # Configuration + Title
    st.set_page_config(layout="wide", page_title="NYC Rodent Inspection Analysis", page_icon="🐀")
    st.title("NYC Rodent Inspection Analysis: Map Reduce Approach")
    st.header("CSCI-436/636 & DTSC-701 M01 Big Data Analytics")

    # Group Names
    st.markdown(
        """
        **Group Members:** Rutsell Moradel, Jaden Mckain Opurum, Sameer Ramkissoon\n
        **Professor:** Houwei Cao
        """
    )
    st.divider()

def run_app():
    """
    Runs the entirety of the Streamlit app.
    Calls configs() and streamlit_sections functions -> carries the section breakdowns for each part of the project.
    """
    configs()
    streamlit_sections.introduction()
    streamlit_sections.key_findings()

    tab1, tab2, tab3, tab4 = st.tabs([
        'Borough Analysis',
        'Active Inspection Analysis',
        'Seasonal Analysis',
        'ZIP Code Analysis',
    ]
    )
    with tab1:
        streamlit_sections.inspect_borough()
    with tab2:
        streamlit_sections.inspect_year()
    with tab3:
        streamlit_sections.inspect_season()
    with tab4:
        streamlit_sections.zip_code_map()

if __name__ == "__main__":
    run_app()

