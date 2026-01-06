"""
Data Processing Module for LinkedIn Job Market Analysis

This module handles data cleaning, transformation, and preparation
for analysis and Tableau visualization.
"""

import pandas as pd
import numpy as np
import re
import logging
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
from collections import Counter
import json

logger = logging.getLogger(__name__)

class DataProcessor:
    """
    Handles data processing and transformation for job market analysis
    """
    
    def __init__(self):
        self.skill_synonyms = self._load_skill_synonyms()
        self.location_mapping = self._load_location_mapping()
    
    def _load_skill_synonyms(self) -> Dict[str, str]:
        """Load skill synonyms for normalization"""
        return {
            'js': 'JavaScript',
            'react.js': 'React',
            'reactjs': 'React',
            'node.js': 'Node.js',
            'nodejs': 'Node.js',
            'vue.js': 'Vue.js',
            'vuejs': 'Vue.js',
            'angular.js': 'Angular',
            'angularjs': 'Angular',
            'ml': 'Machine Learning',
            'ai': 'Artificial Intelligence',
            'aws cloud': 'AWS',
            'amazon web services': 'AWS',
            'gcp': 'Google Cloud',
            'google cloud platform': 'Google Cloud',
            'azure cloud': 'Azure',
            'microsoft azure': 'Azure',
            'postgres': 'PostgreSQL',
            'postgresql': 'PostgreSQL',
            'mongo': 'MongoDB',
            'mongodb': 'MongoDB',
            'redis': 'Redis',
            'kafka': 'Kafka',
            'docker': 'Docker',
            'kubernetes': 'Kubernetes',
            'k8s': 'Kubernetes',
            'jenkins': 'Jenkins',
            'gitlab': 'GitLab',
            'github': 'GitHub',
            'terraform': 'Terraform',
            'ansible': 'Ansible',
            'prometheus': 'Prometheus',
            'grafana': 'Grafana',
            'elasticsearch': 'Elasticsearch',
            'spark': 'Apache Spark',
            'apache spark': 'Apache Spark',
            'hadoop': 'Hadoop',
            'airflow': 'Airflow',
            'tensorflow': 'TensorFlow',
            'pytorch': 'PyTorch',
            'scikit-learn': 'Scikit-learn',
            'scikit learn': 'Scikit-learn',
            'pandas': 'Pandas',
            'numpy': 'NumPy',
            'tableau': 'Tableau',
            'power bi': 'Power BI',
            'powerbi': 'Power BI'
        }
    
    def _load_location_mapping(self) -> Dict[str, str]:
        """Load location mapping for standardization"""
        return {
            'sf': 'San Francisco',
            'nyc': 'New York',
            'la': 'Los Angeles',
            'chi': 'Chicago',
            'boston': 'Boston',
            'seattle': 'Seattle',
            'austin': 'Austin',
            'denver': 'Denver',
            'toronto': 'Toronto',
            'vancouver': 'Vancouver',
            'london': 'London',
            'berlin': 'Berlin',
            'amsterdam': 'Amsterdam',
            'stockholm': 'Stockholm',
            'zurich': 'Zurich'
        }
    
    def clean_job_data(self, jobs_data: List[Dict]) -> List[Dict]:
        """Clean and standardize job data"""
        logger.info(f"Cleaning {len(jobs_data)} job records")
        
        cleaned_jobs = []
        
        for job in jobs_data:
            try:
                cleaned_job = {
                    'title': self._clean_title(job.get('title', '')),
                    'company': self._clean_company(job.get('company', '')),
                    'location': self._clean_location(job.get('location', '')),
                    'description': self._clean_description(job.get('description', '')),
                    'skills': self._extract_and_clean_skills(job.get('skills', [])),
                    'posted_date': self._clean_date(job.get('posted_date', '')),
                    'job_type': self._clean_job_type(job.get('job_type', '')),
                    'experience_level': self._clean_experience_level(job.get('experience_level', '')),
                    'salary_range': self._clean_salary(job.get('salary_range', '')),
                    'remote_work': self._detect_remote_work(job.get('description', ''))
                }
                
                cleaned_jobs.append(cleaned_job)
                
            except Exception as e:
                logger.warning(f"Error cleaning job data: {e}")
                continue
        
        logger.info(f"Successfully cleaned {len(cleaned_jobs)} job records")
        return cleaned_jobs
    
    def _clean_title(self, title: str) -> str:
        """Clean and standardize job titles"""
        if not title:
            return "Unknown"
        
        # Remove extra whitespace and normalize case
        title = re.sub(r'\s+', ' ', title.strip()).title()
        
        # Common title normalizations
        title_mappings = {
            'Software Engineer': 'Software Engineer',
            'Senior Software Engineer': 'Senior Software Engineer',
            'Lead Software Engineer': 'Lead Software Engineer',
            'Principal Software Engineer': 'Principal Software Engineer',
            'Staff Software Engineer': 'Staff Software Engineer',
            'Data Scientist': 'Data Scientist',
            'Senior Data Scientist': 'Senior Data Scientist',
            'Machine Learning Engineer': 'Machine Learning Engineer',
            'Devops Engineer': 'DevOps Engineer',
            'Dev Ops Engineer': 'DevOps Engineer',
            'Full Stack Developer': 'Full Stack Developer',
            'Backend Developer': 'Backend Developer',
            'Frontend Developer': 'Frontend Developer',
            'Front End Developer': 'Frontend Developer',
            'Back End Developer': 'Backend Developer'
        }
        
        return title_mappings.get(title, title)
    
    def _clean_company(self, company: str) -> str:
        """Clean company names"""
        if not company:
            return "Unknown Company"
        
        # Remove common suffixes and clean up
        company = re.sub(r'\s+(Inc|LLC|Corp|Corporation|Ltd|Limited|Co)\.?$', '', company.strip(), flags=re.IGNORECASE)
        company = re.sub(r'\s+', ' ', company.strip())
        
        return company.title()
    
    def _clean_location(self, location: str) -> str:
        """Clean and standardize locations"""
        if not location:
            return "Unknown Location"
        
        # Remove extra whitespace
        location = re.sub(r'\s+', ' ', location.strip())
        
        # Apply location mappings
        for abbrev, full_name in self.location_mapping.items():
            if abbrev.lower() in location.lower():
                location = location.replace(abbrev, full_name)
        
        return location.title()
    
    def _clean_description(self, description: str) -> str:
        """Clean job descriptions"""
        if not description:
            return ""
        
        # Remove HTML tags
        description = re.sub(r'<[^>]+>', '', description)
        
        # Remove extra whitespace and normalize
        description = re.sub(r'\s+', ' ', description.strip())
        
        # Remove common job posting boilerplate
        boilerplate_patterns = [
            r'We are an equal opportunity employer.*?\.',
            r'Please send your resume.*?\.',
            r'Contact us at.*?\.',
            r'Visit our website.*?\.'
        ]
        
        for pattern in boilerplate_patterns:
            description = re.sub(pattern, '', description, flags=re.IGNORECASE | re.DOTALL)
        
        return description.strip()
    
    def _extract_and_clean_skills(self, skills: List[str]) -> List[str]:
        """Extract and clean skills from job data"""
        if not skills:
            return []
        
        cleaned_skills = []
        
        for skill in skills:
            if not skill:
                continue
            
            # Clean the skill name
            skill = re.sub(r'\s+', ' ', skill.strip())
            
            # Apply skill synonyms
            skill_lower = skill.lower()
            normalized_skill = self.skill_synonyms.get(skill_lower, skill)
            
            # Only add if not already present
            if normalized_skill not in cleaned_skills:
                cleaned_skills.append(normalized_skill)
        
        return cleaned_skills
    
    def _clean_date(self, date_str: str) -> str:
        """Clean and standardize dates"""
        if not date_str:
            return datetime.now().strftime("%Y-%m-%d")
        
        try:
            # Try to parse various date formats
            date_formats = [
                "%Y-%m-%d",
                "%m/%d/%Y",
                "%d/%m/%Y",
                "%Y-%m-%d %H:%M:%S",
                "%m-%d-%Y"
            ]
            
            for fmt in date_formats:
                try:
                    parsed_date = datetime.strptime(date_str, fmt)
                    return parsed_date.strftime("%Y-%m-%d")
                except ValueError:
                    continue
            
            # If no format matches, return current date
            return datetime.now().strftime("%Y-%m-%d")
            
        except Exception:
            return datetime.now().strftime("%Y-%m-%d")
    
    def _clean_job_type(self, job_type: str) -> str:
        """Clean job types"""
        if not job_type:
            return "Unknown"
        
        job_type = job_type.strip().title()
        
        type_mappings = {
            'Full Time': 'Full-time',
            'Part Time': 'Part-time',
            'Contract': 'Contract',
            'Internship': 'Internship',
            'Temporary': 'Temporary',
            'Freelance': 'Freelance'
        }
        
        return type_mappings.get(job_type, job_type)
    
    def _clean_experience_level(self, experience: str) -> str:
        """Clean experience levels"""
        if not experience:
            return "Unknown"
        
        experience = experience.strip().title()
        
        level_mappings = {
            'Entry Level': 'Entry Level',
            'Junior': 'Entry Level',
            'Mid Level': 'Mid Level',
            'Mid-Level': 'Mid Level',
            'Senior Level': 'Senior Level',
            'Senior': 'Senior Level',
            'Lead': 'Lead',
            'Principal': 'Principal',
            'Staff': 'Staff',
            'Director': 'Director',
            'Manager': 'Manager'
        }
        
        return level_mappings.get(experience, experience)
    
    def _clean_salary(self, salary: str) -> str:
        """Clean salary information"""
        if not salary:
            return ""
        
        # Extract numeric values and format consistently
        salary_numbers = re.findall(r'[\d,]+', salary)
        
        if len(salary_numbers) >= 2:
            # Range format
            min_sal = int(salary_numbers[0].replace(',', ''))
            max_sal = int(salary_numbers[1].replace(',', ''))
            return f"${min_sal:,} - ${max_sal:,}"
        elif len(salary_numbers) == 1:
            # Single value
            sal = int(salary_numbers[0].replace(',', ''))
            return f"${sal:,}"
        else:
            return salary
    
    def _detect_remote_work(self, description: str) -> bool:
        """Detect if job offers remote work"""
        if not description:
            return False
        
        remote_keywords = [
            'remote', 'work from home', 'wfh', 'telecommute', 
            'distributed team', 'virtual', 'flexible location'
        ]
        
        description_lower = description.lower()
        return any(keyword in description_lower for keyword in remote_keywords)
    
    def aggregate_skill_data(self, cleaned_jobs: List[Dict]) -> Dict:
        """Aggregate skill data across all jobs"""
        logger.info("Aggregating skill data")
        
        skill_stats = {
            'total_mentions': Counter(),
            'by_job_title': {},
            'by_company': {},
            'by_location': {},
            'by_experience_level': {},
            'with_remote': Counter(),
            'without_remote': Counter()
        }
        
        for job in cleaned_jobs:
            title = job['title']
            company = job['company']
            location = job['location']
            experience = job['experience_level']
            remote = job['remote_work']
            skills = job['skills']
            
            for skill in skills:
                # Overall mentions
                skill_stats['total_mentions'][skill] += 1
                
                # By job title
                if title not in skill_stats['by_job_title']:
                    skill_stats['by_job_title'][title] = Counter()
                skill_stats['by_job_title'][title][skill] += 1
                
                # By company
                if company not in skill_stats['by_company']:
                    skill_stats['by_company'][company] = Counter()
                skill_stats['by_company'][company][skill] += 1
                
                # By location
                if location not in skill_stats['by_location']:
                    skill_stats['by_location'][location] = Counter()
                skill_stats['by_location'][location][skill] += 1
                
                # By experience level
                if experience not in skill_stats['by_experience_level']:
                    skill_stats['by_experience_level'][experience] = Counter()
                skill_stats['by_experience_level'][experience][skill] += 1
                
                # Remote vs non-remote
                if remote:
                    skill_stats['with_remote'][skill] += 1
                else:
                    skill_stats['without_remote'][skill] += 1
        
        # Convert Counter objects to regular dicts for JSON serialization
        for key in skill_stats:
            if isinstance(skill_stats[key], Counter):
                skill_stats[key] = dict(skill_stats[key])
            elif isinstance(skill_stats[key], dict):
                for sub_key in skill_stats[key]:
                    if isinstance(skill_stats[key][sub_key], Counter):
                        skill_stats[key][sub_key] = dict(skill_stats[key][sub_key])
        
        logger.info("Skill data aggregation completed")
        return skill_stats
    
    def calculate_skill_trends(self, skill_stats: Dict, time_period: str = '30d') -> Dict:
        """Calculate skill trend metrics"""
        logger.info("Calculating skill trends")
        
        # This is a simplified trend calculation
        # In a real implementation, you would compare current data with historical data
        
        trends = {}
        
        # Calculate skill demand scores
        total_jobs = sum(skill_stats['total_mentions'].values())
        
        for skill, count in skill_stats['total_mentions'].items():
            demand_score = count / total_jobs if total_jobs > 0 else 0
            
            # Calculate growth potential based on job title distribution
            title_distribution = []
            for title, skills in skill_stats['by_job_title'].items():
                if skill in skills:
                    title_distribution.append((title, skills[skill]))
            
            # Sort by count and calculate growth potential
            title_distribution.sort(key=lambda x: x[1], reverse=True)
            
            trends[skill] = {
                'demand_score': demand_score,
                'total_mentions': count,
                'job_titles': [title for title, _ in title_distribution[:5]],
                'growth_potential': self._calculate_growth_potential(skill, skill_stats),
                'remote_adoption': skill_stats['with_remote'].get(skill, 0) / max(count, 1)
            }
        
        logger.info("Skill trends calculation completed")
        return trends
    
    def _calculate_growth_potential(self, skill: str, skill_stats: Dict) -> float:
        """Calculate growth potential for a skill"""
        # Simplified growth potential calculation
        # Based on presence in senior roles vs entry level
        
        senior_count = skill_stats['by_experience_level'].get('Senior Level', {}).get(skill, 0)
        entry_count = skill_stats['by_experience_level'].get('Entry Level', {}).get(skill, 0)
        
        if entry_count == 0 and senior_count > 0:
            return 0.8  # High growth potential
        elif entry_count > senior_count:
            return 0.6  # Moderate growth potential
        else:
            return 0.4  # Lower growth potential
    
    def prepare_tableau_data(self, cleaned_jobs: List[Dict], skill_stats: Dict, trends: Dict) -> Dict[str, pd.DataFrame]:
        """Prepare data for Tableau visualization"""
        logger.info("Preparing Tableau export data")
        
        tableau_data = {}
        
        # Job details table
        job_df = pd.DataFrame(cleaned_jobs)
        tableau_data['job_details'] = job_df
        
        # Skill frequency table
        skill_freq_data = []
        for skill, count in skill_stats['total_mentions'].items():
            skill_freq_data.append({
                'skill': skill,
                'frequency': count,
                'demand_score': trends.get(skill, {}).get('demand_score', 0),
                'growth_potential': trends.get(skill, {}).get('growth_potential', 0),
                'remote_adoption': trends.get(skill, {}).get('remote_adoption', 0)
            })
        
        tableau_data['skill_frequency'] = pd.DataFrame(skill_freq_data)
        
        # Skills by job title
        title_skills_data = []
        for title, skills in skill_stats['by_job_title'].items():
            for skill, count in skills.items():
                title_skills_data.append({
                    'job_title': title,
                    'skill': skill,
                    'count': count,
                    'percentage': count / sum(skills.values()) * 100
                })
        
        tableau_data['skills_by_title'] = pd.DataFrame(title_skills_data)
        
        # Skills by location
        location_skills_data = []
        for location, skills in skill_stats['by_location'].items():
            for skill, count in skills.items():
                location_skills_data.append({
                    'location': location,
                    'skill': skill,
                    'count': count,
                    'percentage': count / sum(skills.values()) * 100
                })
        
        tableau_data['skills_by_location'] = pd.DataFrame(location_skills_data)
        
        # Remote work analysis
        remote_analysis = []
        for skill in skill_stats['total_mentions'].keys():
            remote_count = skill_stats['with_remote'].get(skill, 0)
            non_remote_count = skill_stats['without_remote'].get(skill, 0)
            total = remote_count + non_remote_count
            
            if total > 0:
                remote_analysis.append({
                    'skill': skill,
                    'remote_jobs': remote_count,
                    'non_remote_jobs': non_remote_count,
                    'total_jobs': total,
                    'remote_percentage': remote_count / total * 100
                })
        
        tableau_data['remote_work_analysis'] = pd.DataFrame(remote_analysis)
        
        logger.info(f"Prepared {len(tableau_data)} datasets for Tableau")
        return tableau_data
