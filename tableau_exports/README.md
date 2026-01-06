# LinkedIn Job Market Analysis - Tableau Export Package

Generated on: 2025-10-11 13:30:21

## Overview
This package contains processed LinkedIn job market data optimized for Tableau visualization.

## Files Included

### Data Files (CSV)
- **job_details.csv**: Complete job posting information including titles, companies, locations, and requirements (2 rows)
- **skill_frequency.csv**: Aggregated skill demand data with frequency counts and trend metrics (2 rows)

### Configuration Files
- **tableau_config.json**: Tableau workbook configuration with recommended dashboards and worksheets
- **tableau_script.py**: Python script for automated Tableau dashboard creation
- **data_dictionary.json**: Complete description of all datasets and fields

## Getting Started with Tableau

1. Open Tableau Desktop
2. Connect to the CSV files as data sources
3. Use the tableau_config.json file as a guide for creating dashboards
4. Refer to data_dictionary.json for field descriptions

## Recommended Dashboards

### 1. Job Market Overview
- Job title distribution
- Geographic distribution
- Company rankings

### 2. Skill Demand Analysis
- Top skills by frequency
- Skill growth trends
- Skills by job role

### 3. Remote Work Insights
- Remote vs non-remote job distribution
- Skills required for remote positions
- Remote work trends by location

## Data Quality Notes
- All data has been cleaned and standardized
- Skills have been normalized and deduplicated
- Location data has been standardized
- Salary information is included where available

## Support
For questions about this data package, refer to the data_dictionary.json file or the source documentation.