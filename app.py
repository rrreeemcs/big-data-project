# Starter code for simple frontend

# Imports
import streamlit as st
from streamlit_ui import streamlit_sections

# Constants

def configs():
    """
    Page configurations (title, project title, names, summary)
    """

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

if __name__ == "__main__":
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

