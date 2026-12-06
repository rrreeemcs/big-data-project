# Code for the Sections on Streamlit UI

# Imports
import streamlit as st
from . import streamlit_viz as stv
from . import constants as const

# Introduction
def introduction():
    with st.container():
        c1, c2 = st.columns(2, gap="xxlarge")

        # Column 1 - Overview
        c1.header("Overview")
        c1.markdown("""
        New York City has had major concerns with rat infestations. These rodents pose several public health risks and negatively impact living conditions.
        A primary contributor to the growing rat population is **poor sanitation standards**. Not only are they **highly adaptable** to urban environments, but larger rats
        show stronger signs of coordination (Peterson R. E). An NBC report in 2023 estimated that **roughly 1.3 million rats** could be immune to COVID-19 in 2021, yet
        still transmit it through human interaction.\n
        
        Property owners have a legal obligation to keep their properties rodent free for all occupants. They must perform any preventive measures necessary
        to address any signs of rats (e.g. claw marks, rat holes, rat droppings, gnaw marks). Tenants can directly report the issue to the New York City Department
        of Health (DOH) in the instance there has been no fulfillment by the property owner.
        By using the *Rodent Inspection Dataset* provided by NYC Open Data, we aim to analyze rat inspections from the past decade (2015-2025) and brainstorm
        some suggestions on handling the growing rat population.
        """)

        c2.header("Data Overview", text_alignment="left")
        c2.markdown("""
        - **Dataset Name**: Rodent Inspection NYC Open Data
        - **Link to Data**: https://data.cityofnewyork.us/Health/Rodent-Inspection/p937-wjvj/about_data
        - **Dataset Creation Date**: November 23, 2015
        - **Update Frequency**: Automated Daily
        - **Dimensions**: 3.16 Million Rows x 24 Columns (each row = rodent inspection)
        """)

    st.divider()

# Key Findings
def key_findings():
    with st.container():
        st.header("Key Findings")
        st.write("Below are some key findings from the data (2015-2025).")
        c1, c2, c3 = st.columns(3, gap="large")
        c1.metric("Most Cumulative Active Inspections", "146,374", border=True)
        c1.write("Brooklyn had the most active rat inspections in this time frame. It lead across all seasons.")
        c2.metric("A", 95, border=True)
        c3.metric("A", 95, border=True)

    st.divider()


# Section 1 - Active Inspections per Borough
def inspect_borough():
    """
    Creates Section 1 for the streamlit app
    Column 1 (LEFT): year slider + chart
    Column 2 (RIGHT): description, map reduce steps, key metrics, dataframe
    :return: None
    """
    st.header('Section 1: Borough Analysis')

    # Container 1 - Main Information
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - year slider + chart
        year_select = c1.slider(
            label="Drag to Change Year View",
            min_value=2015,
            max_value=2025,
            value=2015,
            step=1
        )
        chart, year_df, full_df = stv.inspect_borough_chart(year_select)

        c1.subheader(f"Chart 1: Total Active Inspections Per Borough ({year_select})", text_alignment="center")
        c1.altair_chart(chart)

        # Column 2 - description, map reduce steps, important metrics, and data for chart
        c2.subheader("From the Bronx to Brooklyn: Shifting Leader of Active Inspections", text_alignment="center")
        c2.markdown("""
            From 2015 to 2017, the **Bronx** had the most active rat inspections. **Brooklyn**, starting in 2018, has moved
            into the lead and has led for almost every year since. It's peak was in 2024 with **24,854** active rat inspections.
            Across the timespan (2015-2025), Brooklyn accumulated roughly **146K** active inspections, followed by Manhattan (~123K) and
            the Bronx (~111K). These boroughs together account for approximately **93%** of all active inspections.
        """)
        with c2.expander(label="Map Reduce Steps", expanded=True):
            st.markdown("""
                **MAP:** If the inspection is active → key = (borough, year), value = 1\n
                **REDUCE:** Sum the counts of 1 for each unique (borough, year); e.g. (Bronx, 2015)\n
                **OUTPUT:** key = (borough, year), value = sum(1 for each unique key)\n
            """)
        c2.divider()
        with c2.container():
            new_c1, new_c2 = st.columns(2, gap="large")
            # Brooklyn Cumulative
            new_c1.metric(
                "Brooklyn Active Inspections (Cumulative 2015-2025)",
                sum(full_df[full_df['Borough'] == 'Brooklyn']['Active Inspections'])
            )
            # Staten Island Cumulative
            new_c2.metric(
                "Staten Island Active Inspections (Cumulative 2015-2025)",
                sum(full_df[full_df['Borough'] == 'Staten Island']['Active Inspections'])
            )
        # Data for chart
        c2.dataframe(year_df, row_height=50, hide_index=True)
        c2.caption(f"Table 1: Map Reduced Data for Chart 1 ({year_select})", text_alignment="center")

    st.divider()

    # Container 2 - Map
    with st.container(horizontal_alignment="center"):
        c1, c2 = st.columns(2, gap="large")
        c2.image(const.ZIP_MAP, alt="Top 5 Neighborhoods per NYC Borough with most active inspections")

# Section 2 - Active Inspections Over Time
def inspect_year():
    st.header('Section 2: Active Inspection Analysis')
    v1_chart, v1_df = stv.active_vs_not_chart()
    v2_chart, v2_df = stv.active_inspection_chart()

    # Content Container 1 - Active vs Not Active Inspections
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - Table
        c1.subheader("Active vs Not Active Inspections", text_alignment="center")
        c1.markdown("""
            something something something something
        """)
        c1.dataframe(v1_df, row_height=50, hide_index=True)
        c1.caption("Table 2: Active Rates Per Borough", text_alignment="center")

        # Column 2 - Chart
        c2.subheader("Chart 2: Active vs Not Active Inspections by Borough (2015-2025)", text_alignment="center")
        c2.altair_chart(v1_chart, height=450)
        with c2.expander(label="Map Reduce Steps", expanded=True):
            st.markdown("""
                **MAP:** For every inspection → key = borough, value = (1, is_active)\n
                - is_active = 1 if inspection active, 0 otherwise\n
                **REDUCE:** Sum both values per borough, then calculate active inspections / total inspections by borough (active_rate)\n
                **OUTPUT:** key = borough, value = (sum(1), sum(is_active), active_rate)\n
            """)

    st.divider()

    # Content Container 2 - Active Inspection Totals vs Rate
    with st.container():
        with st.container():
            c1, c2 = st.columns(2, gap="large")

            # Column 1
            c1.subheader("Active Inspections Rebounded After 2020", text_alignment="center")
            c1.markdown("""
                Active rat inspections were at their **lowest** (14,222) in 2020, likely due to COVID-19; this value
                **quadrupled** to roughly 60,000 by 2022 and have stayed around this level since. The active rate, on the other hand,
                increased from **13.6% to 19.6%** between 2019 and 2020. It peaked at 28% in 2021 and has floated between
                22% and 26% since. 
            """)
            with c1.container():
                new_c1, new_c2 = st.columns(2, gap="large")
                new_c1.metric("Most Inspections in a Year", 60517)
                new_c2.metric("Highest Rate in a Year", 0.28)
            c1.divider()
            # Chart
            c1.subheader("Chart 3: Active Inspection Totals & Rates (2015-2025)", text_alignment="center")
            c1.altair_chart(v2_chart, height=600)

            # Column 2
            with c2.expander(label="Map Reduce Steps", expanded=True):
                st.markdown("""
                    The data used for this section is a combination of the following:\n
                    - *Active Inspection Totals*: Summation of active inspections **per year**. A separate calculation was performed to add the active inspections of each borough per year (2015-2025).\n
                    - *Active Inspection Rate*: \n
                        - **MAP:** For every inspection → key = year, value = (1, is_active)\n
                            - is_active = 1 if inspection active, 0 otherwise\n
                        - **REDUCE:** Sum both values per year, then calculate active inspections / total inspections by borough (active_rate)\n
                        - **OUTPUT:** key = year, value = (sum(1), sum(is_active), active_rate)\n
                """)
            c2.dataframe(v2_df, height="content", row_height=50, hide_index=True)
            c2.caption("Table 3: Combined Data for Combo Chart 3", text_alignment="center")

# Section 3 - Inspections per Season
def inspect_season():
    st.header('Section 3: Seasonal Analysis')
    v1_chart, v1_df = stv.inspect_season_chart()
    v2_chart = stv.all_seasons_borough_chart()

    # Container 1 - Seasons
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        c1.subheader("Chart 4: Total Active Inspections by the Season (2015-2025)", text_alignment="center")
        c1.altair_chart(v1_chart, height=600)

        c2.subheader("Warmer Months Breed More Rats", text_alignment="center")
        c2.markdown("""
            Some text blah blah blah blah
        """)
        with c2.expander(label="Map Reduce Steps", expanded=True):
            st.markdown("""
                **MAP:** If inspection active → key = (borough, season), value = (1)\n
                **REDUCE:** Sum up the count (1) for each unique key; e.g. (Brooklyn, Winter)\n
                **OUTPUT:** key = (borough, season), value = (sum(1 for each unique key))\n
            """)
        c2.dataframe(v1_df[['Season', 'Active Inspections']], height="content", row_height=50, hide_index=True)

    st.divider()

    # Container 2 - All Seasons + Borough Grouped Bar
    with st.container():
        st.subheader("Chart 5: Active Inspections per Borough in each Season (2015-2025)", text_alignment="center")
        st.altair_chart(v2_chart)

    st.divider()

    # Container 3 - Single Seasons per Borough
    with st.container():
        c1, c2 = st.columns(2, gap="large")


        c1.subheader("Title of this section", text_alignment="center")
        selection = c1.pills("Change the Season Below", const.SEASONS, selection_mode="single", default="Spring")
        if selection:
            v3_chart, v3_df = stv.borough_season_chart(selection)
        else:
            v3_chart, v3_df = stv.borough_season_chart()
        c1.dataframe(v3_df, height="content", row_height=50, hide_index=True)

        c2.subheader(f"Chart 6: Active Inspections in {selection} (2015-2025)", text_alignment="center")
        c2.altair_chart(v3_chart, height=600)



    # # Container 3 - Boroughs + Seasons
    # with st.container():
    #     c1, c2 = st.columns(2, gap="large")
    #     v3_chart, v3_df = stv.borough_season_chart()
    #
    #     c1.dataframe(v3_df, hide_index=True)
    #     selection = c2.pills("Change the Season Below", SEASONS, selection_mode="single", default="Spring")
    #     if selection:
    #         c2.altair_chart(v3_df)


# Section 4 - Borough & Season
# def borough_season():
#     st.header('Section 4: Breaking Down Boroughs by Season')
#     seasons = ["Spring", "Summer", "Fall", "Winter"]
#
#     # Content Container
#     with st.container():
#         selection = st.pills("View Different Seasons Below", seasons, selection_mode="single", default="Spring")
#         c1, c2 = st.columns(2, gap="large")
#
#         if selection:
#             full_chart, filtered_chart, df = stv.borough_season_chart(selection)
#         # Column 1
#             c1.subheader("More Congestion, More Rats", text_alignment="center")
#             c1.markdown("""
#                 Although *Section 3* showcased that warmer seasons indicate more active rat inspections, it is true the rodents appear
#                 **regardless** of the weather. Brooklyn, Manhattan, and the Bronx experience roughly **4 to 6 times** more active rat
#                 inspections across all seasons compared to Queens. The size of Staten Island makes this comparison too large.
#             """)
#             c1.dataframe(df, row_height=50, hide_index=True)
#             c1.caption("Table 4: Map Reduced Data for Chart 4", text_alignment="center")
#         # Column 2
#             c2.subheader(f"Chart 4: Active Inspections by Borough, {selection} (2015-2025)", text_alignment="center")
#             c2.altair_chart(filtered_chart, use_container_width=True)
#         else:
#             c2.warning("Select Season to View Data")
#
#         st.altair_chart(full_chart, height=500, use_container_width=True)