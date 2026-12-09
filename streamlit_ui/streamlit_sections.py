# Big Data Project - streamlit_sections.py

"""
Holds all the functions to create each section of the project
(e.g. introduction() handles Overview, Data Overview, and Important Terminology)
All functions called within app.py
"""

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

        # Column 2 - Data Overview & Important Terms
        with c2.container():
            c2.header("Data Overview", text_alignment="left")
            c2.markdown("""
            - **Dataset Name**: Rodent Inspection NYC Open Data
            - **Link to Data**: https://data.cityofnewyork.us/Health/Rodent-Inspection/p937-wjvj/about_data
            - **Dataset Creation Date**: November 23, 2015
            - **Update Frequency**: Automated Daily
            - **Dimensions**: 3.16 Million Rows x 24 Columns (each row = rodent inspection)\n
            """)
            c2.header("Important Terminology", text_alignment="left")
            c2.markdown("""
            - **Active Inspection:** A result is considered *active* if its RESULT field is one of the following; *Failed for Rat Activity* or *Failed for Rat Activity or Other Reason*
            """)

    st.divider()

# Key Findings
def key_findings():
    with st.container():
        st.header("Key Findings")
        c1, c2, c3 = st.columns(3, gap="large")
        c1.metric("Borough with Most Cumulative Active Inspections", "Brooklyn", border=True, help="146,374 Active Inspections")
        c2.metric("Peak Year of Active Inspections", 2024, border=True, help="60,517 Active Inspections")
        c3.metric("Season with Lowest Active Inspections", "Winter", border=True, help="92,759 Active Inspections (22.64%)")

    st.divider()

# Section 1 - Borough Analysis
def inspect_borough():
    """
    Creates Section 1: Borough Analysis
    c1 (left column) = Chart of Total Inspections by Borough
    c2 (right column) = Description, MapReduce, Metrics, Data
    :return: None
    """
    st.header('Section 1: Borough Analysis')

    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - Year Selector + Chart
        year_select = c1.slider(
            label="Drag to Change Year View",
            min_value=2015,
            max_value=2025,
            value=2015,
            step=1
        )
        chart, year_df, full_df = stv.inspect_borough_chart(year_select)

        c1.subheader(f"Chart 1: Total Active Inspections Per Borough ({year_select})", text_alignment="center")
        c1.altair_chart(chart, height='stretch')

        # Column 2 - Description, MapReduce, Metrics, Data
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
                "Brooklyn Active Inspections",
                '146,347',
                help="Cumulative Total From 2015-2025"
            )
            # Staten Island Cumulative
            new_c2.metric(
                "Staten Island Active Inspections",
                '2,533',
                help="Cumulative Total From 2015-2025"
            )
        # Table 1: Data for Chart 1
        c2.dataframe(
            year_df,
            row_height=50,
            hide_index=True,
            column_config={
                "Year": st.column_config.NumberColumn("Year", format="%d"),
                "Active Inspections": st.column_config.NumberColumn(
                    "Active Inspections",
                    format="localized"
                )
            }
        )
        c2.caption(f"Table 1: Map Reduced Data for Chart 1 ({year_select})", text_alignment="center")

# Section 2 - Active Inspections Over Time
def inspect_year():
    """
    Creates Section 2: Active Inspection Analysis
    Container 1 → Active vs. Not Active Inspections per Borough
    Container 2 → Active Inspection Totals & Active Rate per Year Combo Chart
    :return: None
    """
    st.header('Section 2: Active Inspection Analysis')
    v1_chart, v1_df = stv.active_vs_not_chart()
    v2_chart, v2_df = stv.active_inspection_chart()

    # Content Container 1 - Active vs Not Active Inspections
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - Description, Table, MapReduce
        c1.subheader("Brooklyn Holds the Highest Active Inspection Rate", text_alignment="center")
        c1.markdown("""
            An *active inspection* is defined as a **failed inspection** due to rat activity and/or some other reason. *Total inspections* refer
            to every inspection performed, **regardless** if they passed or failed. Manhattan, despite having the **most** total inspections from
            2015 to 2025, had the **third highest** active inspection rate at 17.3%. Brooklyn had the second highest total inspections and **highest** active rate
            at 20.8%. The Bronx held an active rate of 19%. Staten Island, once again, was seen at the bottom with a much lower active rate of 7.2%. These
            suggest that a larger share of Brooklyn inspections result in **active** rodent findings compared to other boroughs.
        """)
        c1.dataframe(
            v1_df,
            row_height=50,
            hide_index=True,
            column_config={
                "Active Rate": st.column_config.NumberColumn(
                    "Active Rate",
                    format="%.1f%%"
                )
            }
        )
        c1.caption("Table 2: Active Rates Per Borough Calculated from Chart 2", text_alignment="center")
        with c1.expander(label="Map Reduce Steps", expanded=True):
            st.markdown("""
                       **MAP:** For every inspection → key = borough, value = (1, is_active)\n
                       - is_active = 1 if inspection active, 0 otherwise\n
                       **REDUCE:** Sum both values per borough, then calculate active inspections / total inspections by borough (active_rate)\n
                       **OUTPUT:** key = borough, value = (sum(1), sum(is_active), active_rate)\n
                   """)

        # Column 2 - Chart
        c2.subheader("Chart 2: Active vs Not Active Inspections by Borough (2015-2025)", text_alignment="center")
        c2.altair_chart(v1_chart, height='stretch')
    st.divider()

    # Content Container 2 - Active Inspection Totals vs Rate Combo Chart
    with st.container():
        with st.container():
            c1, c2 = st.columns(2, gap="large")

            # Column 1 - Description
            c1.subheader("Active Inspections Rebounded After 2020", text_alignment="center")
            c1.markdown("""
                Active rat inspections were at their **lowest** (14,222) in 2020, likely due to COVID-19; this value
                **quadrupled** to roughly 60,000 from 2022 to 2024 before dropping in 2025. The active rate, on the other hand,
                increased from **13.6% to 19.6%** between 2019 and 2020. It peaked at 28% in 2021 and has floated between
                22% and 26% since. 
            """)
            with c1.container():
                # Important Metrics
                new_c1, new_c2 = st.columns(2, gap="large")
                new_c1.metric("Most Active Inspections in a Year", '60,517', help="Occurred in 2024")
                new_c2.metric("Highest Active Rate in a Year", '28%', help="Occurred in 2021")
            c1.divider()
            # Combo Chart
            c1.subheader("Chart 3: Active Inspection Totals & Rates (2015-2025)", text_alignment="center")
            c1.altair_chart(v2_chart, height='stretch')

            # Column 2 - MapReduce & Table 3 for Combo Chart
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
            c2.dataframe(
                v2_df,
                height="content",
                row_height=50,
                hide_index=True,
                column_config={
                    "Active Inspections": st.column_config.NumberColumn(format='localized'),
                    "Active Rate": st.column_config.NumberColumn(
                        "Active Rate",
                        format="%.1f%%"
                    )
                }
            )
            c2.caption("Table 3: Combined Data for Combo Chart 3", text_alignment="center")

# Section 3 - Inspections per Season
def inspect_season():
    """
    Creates Section 3: Seeasonal Analysis
    Container 1 → Pie Chart for All Seasons
    Container 2 → Full Bar Chart with All Seasons per Borough
    Container 3 → Single Bar Chart with One Season per Borough (can change season)
    :return: None
    """
    st.header('Section 3: Seasonal Analysis')
    v1_chart, v1_df = stv.inspect_season_chart()
    v2_chart = stv.all_seasons_borough_chart()

    # Container 1 - Seasons Only
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - Pie Chart of Inspections per Season
        c1.subheader("Chart 4: Total Active Inspections by the Season (2015-2025)", text_alignment="center")
        c1.altair_chart(v1_chart, height='stretch')

        # Column 2 - Description, MapReduce, Data for Pie Chart
        c2.subheader("Heightened Rat Inspections During Warmer Seasons", text_alignment="center")
        c2.markdown("""
            Active inspections were at their highest in the **warmer seasons**. Summer (June, July, August) had 108,998, 
            followed by Spring (March, April, May) with 108,324. Combined, account for roughly **53%** of all active inspections from 2015 to 2025.
            Fall and Winter make up the remaining 47%; **Winter** had the lowest active inspections at 92,759, which was about 16,000 less than Summer.
            The pattern in these inspections is consistent with research that links **warmer weather** to higher rat activity.
        """)
        with c2.expander(label="Map Reduce Steps", expanded=True):
            st.markdown("""
                **MAP:** If inspection active → key = (borough, season), value = (1)\n
                **REDUCE:** Sum up the count (1) for each unique key; e.g. (Brooklyn, Winter)\n
                **OUTPUT:** key = (borough, season), value = (sum(1 for each unique key))\n
                **COMBINE:** Summing the counts across each borough to get a total per season for Chart 4 and Table 4\n
                **NOTE:** The borough-season level breakdowns are shown in Charts 5 and 6 below
            """)
        c2.dataframe(
            v1_df[['Season', 'Active Inspections']],
            height="content",
            row_height=50,
            hide_index=True,
            column_config={
                "Active Inspections": st.column_config.NumberColumn(
                    format="localized"
                )
            })
        c2.caption("Table 4: Calculated Totals of Active Inspections per Season for Chart 4", text_alignment="center")
    st.divider()

    # Container 2 - Every Season by Borough (just a chart)
    with st.container():
        st.subheader("Chart 5: Active Inspections per Borough in each Season (2015-2025)", text_alignment="center")
        st.altair_chart(v2_chart)
        st.caption("Chart 5 compares all boroughs across all seasons; scroll down to view one season at a time", text_alignment="center")

    st.divider()

    # Container 3 - One Season by Borough
    with st.container():
        c1, c2 = st.columns(2, gap="large")

        # Column 1 - Description, Season Selector, Data
        c1.subheader("Brooklyn Leads Across All Seasons", text_alignment="center")
        c1.markdown("""
            For **every season**, Brooklyn had the most active inspections, followed by Manhattan and the Bronx. This 
            ranking of active inspections **never changes**, regardless of the season. During the warmer seasons (Spring and Summer),
            these boroughs show minimal difference in active inspections.\n
            
            Queens and Staten Island have far fewer active inspections per season. Queens roughly has 6,500 to 7,100 per season while Staten Island remains under 900.\n
            
            **Larger boroughs** (Brooklyn, Bronx, and Manhattan) have steeper changes in active inspections based on the season. The Bronx changes the most
            with a **19% decrease** in active inspections from Summer to Winter. This is followed by Manhattan at roughly 16% and Brooklyn, 13%. Queens changes little (under 10%).\n
        """)
        selection = c1.pills("Change the Season Below", const.SEASONS, selection_mode="single", default="Spring")
        if selection:
            v3_chart, v3_df = stv.borough_season_chart(selection)
        else:
            v3_chart, v3_df = stv.borough_season_chart()
        c1.dataframe(
            v3_df[["Borough", "Active Inspections"]],
            height="content",
            row_height=50,
            hide_index=True,
            column_config={
                "Active Inspections": st.column_config.NumberColumn(
                    format="localized"
                )
            }
        )
        c1.caption(f"Table 5: Map Reduced Data, Current Season: {selection}", text_alignment="center")

        # Column 2 - Chart
        c2.subheader(f"Chart 6: Active Inspections in {selection} (2015-2025)", text_alignment="center")
        c2.altair_chart(v3_chart, height='stretch')

# Section 4 - ZIP Code Map
def zip_code_map():
    st.header('Section 4: Zip Code Map')

    with st.container():
        c1, c2 = st.columns(2, gap="large")
        c1.image(const.ZIP_MAP, width='stretch')

        df = stv.zip_code_df()
        c2.dataframe(
            df,
            height='content',
            row_height=50,
            hide_index=True,
            column_config={
                "ZIP code": st.column_config.NumberColumn(
                    format="%d"
                ),
                "Active inspections": st.column_config.NumberColumn(
                    format="localized"
                )
            }
        )