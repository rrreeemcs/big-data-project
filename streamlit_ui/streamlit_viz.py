# Big Data Project - streamlit_viz.py

"""
Holds at the functions to return the visualizations and data for each section
Caches the data as well to speed up the reading process
(e.g. inspect_borough_chart(year_select=2015) returns the 2015 active inspection data and the bar graph for it
"""

# Imports
import pandas as pd
import altair as alt
import streamlit as st
from . import constants as const

# Data Cache Helper Functions
@st.cache_data(ttl=3600)
def load_data(path, index_col=None):
    return pd.read_csv(path, index_col=index_col)

@st.cache_data(ttl=3600)
def load_bor_season_long():
    df = load_data(const.BOROUGH_SEASON_PATH, index_col=0)
    return (
        df.rename_axis("Season")
          .reset_index()
          .melt(id_vars="Season", var_name="Borough", value_name="Active Inspections")
    )

# Inspections per Borough Visualization
def inspect_borough_chart(year_select=2015):
    """
    Creates and returns the charts + DFs for Section 1
    full_df = the entire inspections.csv data
    year_df = data used to create the chart (based on the year)

    :param year_select: used to filter the full_df and update the chart + DF based on year
    :return: chart+text values, year_df[["Borough", "Active Inspections"]]
    """

    # Reading Data
    full_df = load_data(const.INSPECTIONS_PATH)
    year_df = full_df[full_df['Year'] == year_select]

    # Creating Bar Chart for Data
    chart = (
        alt.Chart(year_df)
        .mark_bar(color=const.BASE_BAR_COLOR)
        .encode(
            x=alt.X("Borough:N", sort="-y", title="Borough", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Active Inspections:Q", title="Active Inspections", axis=alt.Axis(tickCount=10)),
            tooltip=["Borough", alt.Tooltip("Active Inspections:Q", format=",")],
        )
        .properties(height=700)
    )
    # Text Layer for the Bar Chart (the active inspection values)
    text = chart.mark_text(
        align="center",
        baseline="middle",
        dy=-8
    ).encode(
        text=alt.Text("Active Inspections:Q", format=","),
        color=alt.value("#000000"),
    )

    # Returns
    return chart+text, year_df[["Borough", "Active Inspections"]]

# Active vs Not Active Inspections Visualization
def active_vs_not_chart():
    """
    Creates and returns the stacked bar chart + DF for Section 2 (Active vs. Not Active)
    active_vs_not_df = the entire activity_rate_boroughs.csv data

    :return: chart, active_vs_not_df[['Borough', 'Active Rate']]
    """

    # Reading data
    active_vs_not_df = load_data(const.ACTIVITY_RATE_BOROUGHS_PATH, index_col=0)

    # Creating Chart
    chart = (
        alt.Chart(active_vs_not_df)
        .transform_fold(
            ["Active inspections", "Not Active"],
            as_=["Status", "Inspections"],
        )
        .mark_bar()
        .encode(
            x=alt.X("Borough:N", sort='-y', title="Borough", axis=alt.Axis(labelAngle=0)),
            y=alt.Y(
                "Inspections:Q",
                title="Inspections",
                scale=alt.Scale(domain=[0, 800000]),
                axis=alt.Axis(tickCount=10, format='~s')
            ),
            # Changing color based on active inspections vs not active
            color=alt.Color(
                "Status:N",
                scale=alt.Scale(
                    domain=['Active inspections', 'Not Active'],
                    range=[const.ACTIVE_COLOR, const.NOT_ACTIVE_COLOR]
                ),
                title=None,
            ),
            order=alt.Order("Status:N", sort="descending"),
            tooltip=["Borough", "Status:N", alt.Tooltip("Inspections:Q", format=",")],
        )
        .properties(height=700)
    )

    return chart, active_vs_not_df[['Borough', 'Active Rate']]

# Changes in Active Inspections Visualization
def active_inspection_chart():
    """
    Creates and returns the combo chart + DF for Section 2 (Active Inspection Totals & Rates)
    active_rate_df = the activity_rate_years data
    active_inpsection_df = the inspections_year data

    :return: combined_plot, merged_df[["Year", "Active Inspections", "Active Rate"]]
    """

    # Reading Data
    active_rate_df = load_data(const.ACTIVITY_RATE_YEARS_PATH, index_col=0)
    active_inspection_df = load_data(const.INSPECTIONS_YEAR_PATH, index_col=0)
    merged_df = pd.merge(active_rate_df, active_inspection_df, on='Year')

    # Base Chart (holds both the bar and line)
    base_graph = alt.Chart(merged_df).encode(x=alt.X("Year:O", title="Year", axis=alt.Axis(labelAngle=0)))

    # Active Inspection Totals (Bar Graph)
    active_inspect_bar = base_graph.mark_bar(
        opacity=0.75,
        color=const.COMBO_BAR_COLOR,
    ).encode(
        y=alt.Y(
            "Active Inspections:Q",
            scale=alt.Scale(domain=[0, 65000]),
            axis=alt.Axis(title="Active Inspection Totals (Bar)", titleColor=const.COMBO_BAR_COLOR, values=list(range(0, 65001, 10000)), format="~s")
        ),
        tooltip=["Year", alt.Tooltip("Active Inspections:Q", format=",")],
    )

    # Active Rate (Line Graph)
    active_rate_line = base_graph.mark_line(
        color=const.COMBO_LINE_COLOR,
        point=alt.OverlayMarkDef(filled=True, color=const.COMBO_LINE_COLOR, size=100),
        strokeWidth=3
    ).encode(
        y=alt.Y(
            "Active Rate:Q",
            scale=alt.Scale(domain=[0, 35]),
            axis=alt.Axis(title="Active Rate % (Line)", titleColor=const.COMBO_LINE_COLOR, values=list(range(0, 36, 5))),
        ),
        tooltip=["Year", alt.Tooltip("Active Rate:Q", format=".1f")],
    )

    # Combining into a Single Plot
    combined_plot = (
        alt.layer(active_inspect_bar, active_rate_line)
        .resolve_scale(y="independent")
        .properties(height=400)
    )

    return combined_plot, merged_df[["Year", "Active Inspections", "Active Rate"]]

# Distribution of Inspections per Season
def inspect_season_chart():
    """
    Creates and returns the pie chart + DF for Section 3 (Total Active Inspections by Season)
    season_df = the inspections_season data

    :return: pie+labels, season_df
    """

    # Reading Data
    season_df = load_data(const.INSPECTIONS_SEASON_PATH, index_col=0)
    season_df["Percent"] = season_df["Active Inspections"] / season_df["Active Inspections"].sum()

    # Creating Base Chart
    base_graph = alt.Chart(season_df).mark_arc().encode(
        theta=alt.Theta("Active Inspections:Q", stack=True),
        order=alt.Order("Season:N"),
        detail="Season:N"
    )

    # Adding the pie to the base chart + text labels for percent
    pie = base_graph.mark_arc(innerRadius=50, outerRadius=200).encode(
        color=alt.Color(
            "Season:N",
            title="Season",
            scale=alt.Scale(
                domain=list(const.SEASON_COLOR.keys()),
                range=list(const.SEASON_COLOR.values()),
            )),
        tooltip=["Season:N", alt.Tooltip("Active Inspections:Q", format=",")],
    )
    labels = base_graph.mark_text(radius=100, size=25, color="black", strokeWidth=2).encode(
        text=alt.Text("Percent:Q", format=".2%")
    )

    return pie+labels, season_df

# All Seasons + Boroughs Visualization
def all_seasons_borough_chart():
    """
    Creates and returns the full bar chart for Section 3 (Active Inspections per Borough in each Season)
    bor_season_df = full borough_season data in LONG format (called via load_bor_season_long)

    :return: chart+text
    """

    # Reading Data
    bor_season_df = load_bor_season_long()

    # Creating Full Chart
    chart = (
        alt.Chart(bor_season_df)
        .mark_bar()
        .encode(
            x=alt.X("Season:N", sort=const.SEASONS, title="Season", axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("Borough:N", sort=const.BOROUGH_ORDER),
            y=alt.Y("Active Inspections:Q", title="Active Inspections", scale=alt.Scale(domain=(0, 45000)), axis=alt.Axis(tickCount=10, format="~s")),
            color=alt.Color(
                "Borough:N",
                title=None,
                scale=alt.Scale(
                    domain=list(const.BOROUGH_COLOR.keys()),
                    range=list(const.BOROUGH_COLOR.values()),
                ),),
            tooltip=["Season", "Borough", alt.Tooltip("Active Inspections:Q", format=",")],
        )
        .properties(height=500)
    )
    # Text Layer for Chart
    text = chart.mark_text(
        align="center",
        baseline="middle",
        dy=-8,
        dx=17
    ).encode(
        text=alt.Text("Active Inspections:Q", format=","),
        color=alt.value("#000000"),
    )

    return chart+text

# Seasons & Boroughs Visualization
def borough_season_chart(season='Spring'):
    """
    Creates and returns the bar chart and DF for Section 3 (Active Inspections in {Season})
    Defaults to Spring to show active inspections per borough in Spring + DF associated
    bor_season_df = full borough_season data in LONG format (called via load_bor_season_long)

    :return: chart+text, bor_season_df[bor_season_df["Season"] == season]
    """

    # Reading data
    bor_season_df = load_bor_season_long()

    # Creating chart
    chart = (
        alt.Chart(bor_season_df[bor_season_df["Season"] == season])
        .mark_bar(color=const.BASE_BAR_COLOR)
        .encode(
            x=alt.X("Borough:N", sort="-y", title="Borough", axis=alt.Axis(labelAngle=0)),
            y=alt.Y(
                "Active Inspections:Q",
                title="Active Inspections",
                scale=alt.Scale(domain=(0, 45000)),
                axis=alt.Axis(tickCount=10, format="~s")
            ),
            tooltip=["Borough", alt.Tooltip("Active Inspections:Q", format=",")],
        )
    )
    # Creating text layer
    text = chart.mark_text(
        align="center",
        baseline="middle",
        dy=-8
    ).encode(
        text=alt.Text("Active Inspections:Q", format=","),
        color=alt.value("#000000"),
    )

    return chart+text, bor_season_df[bor_season_df["Season"] == season]

# Zip Code Data
def zip_code_df():
    return load_data(const.ZIP_CODE_PATH)