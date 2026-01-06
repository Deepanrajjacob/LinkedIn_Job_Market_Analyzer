# Tableau Script for LinkedIn Job Market Analysis
# Generated on: 2025-10-11 13:30:21

# Connect to data sources
# Connect to job_details.csv
data_source_job_details = tableau.connect_to_data('job_details.csv')

# Connect to skill_frequency.csv
data_source_skill_frequency = tableau.connect_to_data('skill_frequency.csv')


# Create worksheets

# Job Title Distribution
worksheet_job_titles = tableau.create_worksheet(
    name='Job Title Distribution',
    data_source=data_source_job_details,
    chart_type='horizontal_bar',
    x_axis='job_title',
    y_axis='COUNT(Number of Records)'
)

# Skill Frequency
worksheet_skills = tableau.create_worksheet(
    name='Skill Frequency',
    data_source=data_source_skill_frequency,
    chart_type='horizontal_bar',
    x_axis='frequency',
    y_axis='skill'
)

# Create dashboard
dashboard = tableau.create_dashboard(
    name='Job Market Analysis',
    worksheets=[worksheet_job_titles, worksheet_skills]
)
