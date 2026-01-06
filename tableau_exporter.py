"""
Tableau Export Module for LinkedIn Job Market Analysis

This module handles exporting processed data to Tableau-compatible formats
and generates Tableau workbook configurations.
"""

import pandas as pd
import json
import os
from pathlib import Path
from typing import Dict, List, Optional
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class TableauExporter:
    """
    Handles exporting data to Tableau-compatible formats
    """
    
    def __init__(self, export_dir: str = "tableau_exports"):
        self.export_dir = Path(export_dir)
        self.export_dir.mkdir(exist_ok=True)
        
        # Tableau color palette
        self.colors = [
            '#0077b5', '#005885', '#28a745', '#ffc107', '#dc3545',
            '#6f42c1', '#fd7e14', '#20c997', '#17a2b8', '#6c757d'
        ]
    
    def export_dataframes(self, dataframes: Dict[str, pd.DataFrame], 
                         format: str = 'csv') -> Dict[str, str]:
        """
        Export pandas DataFrames to files
        
        Args:
            dataframes: Dictionary of DataFrame names to DataFrames
            format: Export format ('csv', 'xlsx', 'json')
        
        Returns:
            Dictionary mapping DataFrame names to file paths
        """
        logger.info(f"Exporting {len(dataframes)} DataFrames in {format} format")
        
        exported_files = {}
        
        for name, df in dataframes.items():
            try:
                # Clean the filename
                filename = f"{name}.{format}"
                filepath = self.export_dir / filename
                
                # Export based on format
                if format.lower() == 'csv':
                    df.to_csv(filepath, index=False, encoding='utf-8')
                elif format.lower() == 'xlsx':
                    with pd.ExcelWriter(filepath, engine='xlsxwriter') as writer:
                        df.to_excel(writer, sheet_name=name, index=False)
                elif format.lower() == 'json':
                    df.to_json(filepath, orient='records', date_format='iso')
                else:
                    raise ValueError(f"Unsupported format: {format}")
                
                exported_files[name] = str(filepath)
                logger.info(f"Exported {name} to {filepath}")
                
            except Exception as e:
                logger.error(f"Error exporting {name}: {e}")
                continue
        
        return exported_files
    
    def create_tableau_workbook_config(self, dataframes: Dict[str, pd.DataFrame]) -> str:
        """
        Create a Tableau workbook configuration file
        """
        logger.info("Creating Tableau workbook configuration")
        
        config = {
            "workbook_name": "LinkedIn Job Market Trends Analysis",
            "created_date": datetime.now().isoformat(),
            "description": "Comprehensive analysis of job market trends and skill demands from LinkedIn data",
            "data_sources": {},
            "dashboards": [],
            "worksheets": []
        }
        
        # Define data source configurations
        for name, df in dataframes.items():
            config["data_sources"][name] = {
                "file_path": f"{name}.csv",
                "columns": list(df.columns),
                "row_count": len(df),
                "data_types": df.dtypes.astype(str).to_dict()
            }
        
        # Define recommended dashboards
        dashboards = [
            {
                "name": "Job Market Overview",
                "description": "High-level view of job market trends",
                "worksheets": ["job_title_distribution", "location_analysis", "company_ranking"]
            },
            {
                "name": "Skill Demand Analysis",
                "description": "Detailed analysis of skill demands and trends",
                "worksheets": ["skill_frequency", "skill_growth_trends", "skills_by_role"]
            },
            {
                "name": "Remote Work Insights",
                "description": "Analysis of remote work trends and skill requirements",
                "worksheets": ["remote_work_analysis", "remote_skills_comparison"]
            }
        ]
        
        config["dashboards"] = dashboards
        
        # Define recommended worksheets
        worksheets = [
            {
                "name": "job_title_distribution",
                "title": "Job Title Distribution",
                "data_source": "job_details",
                "chart_type": "horizontal_bar",
                "x_axis": "job_title",
                "y_axis": "COUNT(Number of Records)",
                "color": "job_title"
            },
            {
                "name": "skill_frequency",
                "title": "Top Skills by Frequency",
                "data_source": "skill_frequency",
                "chart_type": "horizontal_bar",
                "x_axis": "frequency",
                "y_axis": "skill",
                "color": "frequency",
                "sort": "desc"
            },
            {
                "name": "skill_growth_trends",
                "title": "Skill Growth Trends",
                "data_source": "skill_frequency",
                "chart_type": "scatter",
                "x_axis": "frequency",
                "y_axis": "growth_potential",
                "color": "skill",
                "size": "demand_score"
            },
            {
                "name": "location_analysis",
                "title": "Job Distribution by Location",
                "data_source": "job_details",
                "chart_type": "pie",
                "category": "location",
                "value": "COUNT(Number of Records)"
            },
            {
                "name": "remote_work_analysis",
                "title": "Remote Work vs Skills",
                "data_source": "remote_work_analysis",
                "chart_type": "horizontal_bar",
                "x_axis": "remote_percentage",
                "y_axis": "skill",
                "color": "remote_percentage"
            }
        ]
        
        config["worksheets"] = worksheets
        
        # Save configuration
        config_file = self.export_dir / "tableau_config.json"
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        logger.info(f"Tableau configuration saved to {config_file}")
        return str(config_file)
    
    def create_tableau_hyper_file(self, dataframes: Dict[str, pd.DataFrame]) -> Optional[str]:
        """
        Create a Tableau Hyper file (requires Tableau Hyper API)
        Note: This is a placeholder - actual implementation requires Tableau Hyper API
        """
        logger.info("Hyper file creation not implemented - requires Tableau Hyper API")
        logger.info("Use CSV export instead for now")
        return None
    
    def generate_tableau_script(self, dataframes: Dict[str, pd.DataFrame]) -> str:
        """
        Generate a Tableau script for automated dashboard creation
        """
        logger.info("Generating Tableau script")
        
        script_lines = [
            "# Tableau Script for LinkedIn Job Market Analysis",
            "# Generated on: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "",
            "# Connect to data sources",
        ]
        
        for name in dataframes.keys():
            script_lines.append(f"# Connect to {name}.csv")
            script_lines.append(f"data_source_{name} = tableau.connect_to_data('{name}.csv')")
            script_lines.append("")
        
        # Add worksheet creation scripts
        script_lines.extend([
            "",
            "# Create worksheets",
            "",
            "# Job Title Distribution",
            "worksheet_job_titles = tableau.create_worksheet(",
            "    name='Job Title Distribution',",
            "    data_source=data_source_job_details,",
            "    chart_type='horizontal_bar',",
            "    x_axis='job_title',",
            "    y_axis='COUNT(Number of Records)'",
            ")",
            "",
            "# Skill Frequency",
            "worksheet_skills = tableau.create_worksheet(",
            "    name='Skill Frequency',",
            "    data_source=data_source_skill_frequency,",
            "    chart_type='horizontal_bar',",
            "    x_axis='frequency',",
            "    y_axis='skill'",
            ")",
            "",
            "# Create dashboard",
            "dashboard = tableau.create_dashboard(",
            "    name='Job Market Analysis',",
            "    worksheets=[worksheet_job_titles, worksheet_skills]",
            ")",
            ""
        ])
        
        script_content = "\n".join(script_lines)
        
        # Save script
        script_file = self.export_dir / "tableau_script.py"
        with open(script_file, 'w') as f:
            f.write(script_content)
        
        logger.info(f"Tableau script saved to {script_file}")
        return str(script_file)
    
    def create_data_dictionary(self, dataframes: Dict[str, pd.DataFrame]) -> str:
        """
        Create a data dictionary for the exported datasets
        """
        logger.info("Creating data dictionary")
        
        dictionary = {
            "title": "LinkedIn Job Market Analysis - Data Dictionary",
            "created_date": datetime.now().isoformat(),
            "description": "Complete description of all exported datasets and their fields",
            "datasets": {}
        }
        
        # Define field descriptions
        field_descriptions = {
            "title": "Job title or position name",
            "company": "Company name",
            "location": "Job location (city, state, country)",
            "description": "Job description text",
            "skills": "List of required or preferred skills",
            "posted_date": "Date when the job was posted",
            "job_type": "Type of employment (Full-time, Part-time, Contract, etc.)",
            "experience_level": "Required experience level (Entry, Mid, Senior, etc.)",
            "salary_range": "Salary range if available",
            "remote_work": "Whether the job offers remote work options",
            "skill": "Individual skill name",
            "frequency": "Number of times the skill appears in job postings",
            "demand_score": "Normalized demand score (0-1)",
            "growth_potential": "Potential for skill growth (0-1)",
            "remote_adoption": "Percentage of remote jobs requiring this skill",
            "count": "Count of occurrences",
            "percentage": "Percentage of total",
            "job_title": "Job title category",
            "location": "Geographic location",
            "remote_jobs": "Number of remote jobs requiring this skill",
            "non_remote_jobs": "Number of non-remote jobs requiring this skill",
            "total_jobs": "Total jobs requiring this skill",
            "remote_percentage": "Percentage of remote jobs"
        }
        
        for name, df in dataframes.items():
            dataset_info = {
                "description": self._get_dataset_description(name),
                "row_count": len(df),
                "columns": {}
            }
            
            for column in df.columns:
                dataset_info["columns"][column] = {
                    "description": field_descriptions.get(column, "No description available"),
                    "data_type": str(df[column].dtype),
                    "sample_values": df[column].dropna().head(3).tolist() if len(df) > 0 else []
                }
            
            dictionary["datasets"][name] = dataset_info
        
        # Save dictionary
        dict_file = self.export_dir / "data_dictionary.json"
        with open(dict_file, 'w') as f:
            json.dump(dictionary, f, indent=2)
        
        logger.info(f"Data dictionary saved to {dict_file}")
        return str(dict_file)
    
    def _get_dataset_description(self, dataset_name: str) -> str:
        """Get description for a dataset"""
        descriptions = {
            "job_details": "Complete job posting information including titles, companies, locations, and requirements",
            "skill_frequency": "Aggregated skill demand data with frequency counts and trend metrics",
            "skills_by_title": "Skill requirements broken down by job title",
            "skills_by_location": "Skill requirements broken down by geographic location",
            "remote_work_analysis": "Analysis of remote work trends and associated skill requirements"
        }
        
        return descriptions.get(dataset_name, "No description available")
    
    def export_complete_package(self, dataframes: Dict[str, pd.DataFrame]) -> Dict[str, str]:
        """
        Export complete package for Tableau with all supporting files
        """
        logger.info("Creating complete Tableau export package")
        
        package_files = {}
        
        # Export data files
        csv_files = self.export_dataframes(dataframes, 'csv')
        package_files.update(csv_files)
        
        # Create configuration file
        config_file = self.create_tableau_workbook_config(dataframes)
        package_files['tableau_config'] = config_file
        
        # Create script file
        script_file = self.generate_tableau_script(dataframes)
        package_files['tableau_script'] = script_file
        
        # Create data dictionary
        dict_file = self.create_data_dictionary(dataframes)
        package_files['data_dictionary'] = dict_file
        
        # Create README for the package
        readme_file = self._create_package_readme(dataframes)
        package_files['readme'] = readme_file
        
        logger.info(f"Complete package exported with {len(package_files)} files")
        return package_files
    
    def _create_package_readme(self, dataframes: Dict[str, pd.DataFrame]) -> str:
        """Create a README file for the export package"""
        readme_content = [
            "# LinkedIn Job Market Analysis - Tableau Export Package",
            "",
            f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## Overview",
            "This package contains processed LinkedIn job market data optimized for Tableau visualization.",
            "",
            "## Files Included",
            "",
            "### Data Files (CSV)",
        ]
        
        for name, df in dataframes.items():
            readme_content.append(f"- **{name}.csv**: {self._get_dataset_description(name)} ({len(df)} rows)")
        
        readme_content.extend([
            "",
            "### Configuration Files",
            "- **tableau_config.json**: Tableau workbook configuration with recommended dashboards and worksheets",
            "- **tableau_script.py**: Python script for automated Tableau dashboard creation",
            "- **data_dictionary.json**: Complete description of all datasets and fields",
            "",
            "## Getting Started with Tableau",
            "",
            "1. Open Tableau Desktop",
            "2. Connect to the CSV files as data sources",
            "3. Use the tableau_config.json file as a guide for creating dashboards",
            "4. Refer to data_dictionary.json for field descriptions",
            "",
            "## Recommended Dashboards",
            "",
            "### 1. Job Market Overview",
            "- Job title distribution",
            "- Geographic distribution",
            "- Company rankings",
            "",
            "### 2. Skill Demand Analysis",
            "- Top skills by frequency",
            "- Skill growth trends",
            "- Skills by job role",
            "",
            "### 3. Remote Work Insights",
            "- Remote vs non-remote job distribution",
            "- Skills required for remote positions",
            "- Remote work trends by location",
            "",
            "## Data Quality Notes",
            "- All data has been cleaned and standardized",
            "- Skills have been normalized and deduplicated",
            "- Location data has been standardized",
            "- Salary information is included where available",
            "",
            "## Support",
            "For questions about this data package, refer to the data_dictionary.json file or the source documentation."
        ])
        
        readme_text = "\n".join(readme_content)
        
        # Save README
        readme_file = self.export_dir / "README.md"
        with open(readme_file, 'w') as f:
            f.write(readme_text)
        
        return str(readme_file)
