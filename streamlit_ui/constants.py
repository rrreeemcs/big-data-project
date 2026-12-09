# Big Data Project - constants.py

"""
Holds data for any constants used in the project.
(e.g. BASE_BAR_COLOR for Chart 1 Bar Graph)
(e.g. COMBO_BAR_COLOR for Chart 3 Bar; COMBO_LINE_COLOR for Chart 3 Line in combo chart)
"""

# Colors
BASE_BAR_COLOR = '#1F4E79'
COMBO_BAR_COLOR = '#8FB8DE'
COMBO_LINE_COLOR = '#000000'
ACTIVE_COLOR = '#1B7F79'
NOT_ACTIVE_COLOR = '#C9CED6'
SEASON_COLOR = {
    'Spring': '#8FCB9B',
    'Summer': '#F5D547',
    'Fall': '#A9482A',
    'Winter': '#5F7F9F',
}
BOROUGH_COLOR = {
    'Bronx': '#1F4E79',
    'Brooklyn': '#2A9D8F',
    'Manhattan': '#E9B949',
    'Queens': '#E07A2F',
    'Staten Island': '#8FB8DE',
}

# Orderings
SEASONS = ['Spring', 'Summer', 'Fall', 'Winter']
BOROUGH_ORDER = ['Brooklyn', 'Manhattan', 'Bronx', 'Queens', 'Staten Island']

# Data Paths
INSPECTIONS_PATH = "data/inspections.csv"
ACTIVITY_RATE_YEARS_PATH = "data/activity_rate_years.csv"
INSPECTIONS_YEAR_PATH = "data/inspections_year.csv"
ACTIVITY_RATE_BOROUGHS_PATH = "data/activity_rate_boroughs.csv"
INSPECTIONS_SEASON_PATH = "data/inspections_season.csv"
BOROUGH_SEASON_PATH = "data/borough_season.csv"
ZIP_CODE_PATH = "data/top_zips.csv"
ZIP_MAP = "media/zipcode_map.png"