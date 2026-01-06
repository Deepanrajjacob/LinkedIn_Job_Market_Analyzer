"""
LinkedIn Job Market Trends & Skill Demand Insights Analyzer

This module provides comprehensive analysis of job market trends and skill demands
using LinkedIn data from APIs and files, with Tableau visualization support.
"""

import pandas as pd
import numpy as np
import requests
import json
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import re
from collections import Counter
import os
from dataclasses import dataclass
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@dataclass
class JobPosting:
    """Data class for job posting information"""
    title: str
    company: str
    location: str
    description: str
    skills: List[str]
    posted_date: str
    job_type: str
    salary_range: Optional[str] = None
    experience_level: Optional[str] = None

class LinkedInJobAnalyzer:
    """
    Main class for analyzing LinkedIn job market trends and skill demands
    """
    
    def __init__(self, config_path: str = "config.json"):
        """Initialize the analyzer with configuration"""
        self.config = self._load_config(config_path)
        self.job_data = []
        self.skill_trends = {}
        self.market_insights = {}
        
        # Create data directories
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        self.exports_dir = Path("tableau_exports")
        self.exports_dir.mkdir(exist_ok=True)
        
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from JSON file"""
        default_config = {
            "linkedin_api": {
                "base_url": "https://api.linkedin.com/v2",
                "api_key": "",
                "rate_limit": 100  # requests per hour
            },
            "analysis": {
                "skills_keywords": [
                    "Python", "JavaScript", "React", "Node.js", "AWS", "Docker", 
                    "Kubernetes", "Machine Learning", "Data Science", "SQL",
                    "Java", "C++", "Go", "Rust", "TypeScript", "Angular", "Vue.js",
                    "Spring Boot", "Django", "Flask", "FastAPI", "GraphQL", "REST API",
                    "Microservices", "DevOps", "CI/CD", "Jenkins", "GitLab", "GitHub Actions",
                    "Terraform", "Ansible", "Prometheus", "Grafana", "Elasticsearch",
                    "Kafka", "Redis", "MongoDB", "PostgreSQL", "MySQL", "DynamoDB",
                    "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy",
                    "Tableau", "Power BI", "Apache Spark", "Hadoop", "Airflow"
                ],
                "job_titles": [
                    "Software Engineer", "Data Scientist", "DevOps Engineer", 
                    "Full Stack Developer", "Backend Developer", "Frontend Developer",
                    "Machine Learning Engineer", "Data Engineer", "Cloud Engineer",
                    "Product Manager", "Technical Lead", "Solution Architect"
                ],
                "locations": ["United States", "Canada", "United Kingdom", "Germany", "Australia"]
            },
            "tableau": {
                "export_format": "csv",
                "include_metadata": True
            }
        }
        
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
            except Exception as e:
                logger.warning(f"Could not load config file: {e}. Using defaults.")
        
        return default_config
    
    def collect_linkedin_data(self, search_params: Dict) -> List[JobPosting]:
        """
        Collect job data from LinkedIn API (mock implementation)
        In production, this would use actual LinkedIn API
        """
        logger.info("Collecting LinkedIn job data...")
        
        # Mock data collection (replace with actual LinkedIn API calls)
        mock_jobs = self._generate_mock_job_data(search_params)
        
        self.job_data.extend(mock_jobs)
        logger.info(f"Collected {len(mock_jobs)} job postings")
        
        return mock_jobs
    
    def _generate_mock_job_data(self, search_params: Dict) -> List[JobPosting]:
        """Generate mock job data for demonstration purposes"""
        companies = [
            "Google", "Microsoft", "Amazon", "Apple", "Meta", "Netflix", "Uber",
            "Airbnb", "Stripe", "Shopify", "Slack", "Zoom", "Salesforce", "Oracle",
            "IBM", "Intel", "Cisco", "Adobe", "VMware", "Snowflake"
        ]
        
        locations = [
            "San Francisco, CA", "New York, NY", "Seattle, WA", "Austin, TX",
            "Boston, MA", "Chicago, IL", "Los Angeles, CA", "Denver, CO",
            "Toronto, ON", "Vancouver, BC", "London, UK", "Berlin, Germany"
        ]
        
        job_types = ["Full-time", "Part-time", "Contract", "Internship"]
        experience_levels = ["Entry Level", "Mid Level", "Senior Level", "Lead"]
        
        mock_jobs = []
        
        for i in range(search_params.get('count', 50)):
            # Generate realistic job data
            title = np.random.choice(self.config['analysis']['job_titles'])
            company = np.random.choice(companies)
            location = np.random.choice(locations)
            job_type = np.random.choice(job_types)
            experience = np.random.choice(experience_levels)
            
            # Generate skills based on job title
            skills = self._generate_skills_for_title(title)
            
            # Generate description
            description = self._generate_job_description(title, skills)
            
            # Generate posted date (within last 30 days)
            posted_date = (datetime.now() - timedelta(days=np.random.randint(0, 30))).strftime("%Y-%m-%d")
            
            job = JobPosting(
                title=title,
                company=company,
                location=location,
                description=description,
                skills=skills,
                posted_date=posted_date,
                job_type=job_type,
                experience_level=experience,
                salary_range=self._generate_salary_range(title, experience)
            )
            
            mock_jobs.append(job)
        
        return mock_jobs
    
    def _generate_skills_for_title(self, title: str) -> List[str]:
        """Generate relevant skills based on job title"""
        skill_mapping = {
            "Software Engineer": ["Python", "JavaScript", "SQL", "Git", "Docker"],
            "Data Scientist": ["Python", "Machine Learning", "SQL", "Pandas", "NumPy"],
            "DevOps Engineer": ["AWS", "Docker", "Kubernetes", "Jenkins", "Terraform"],
            "Full Stack Developer": ["JavaScript", "React", "Node.js", "Python", "SQL"],
            "Backend Developer": ["Python", "Java", "SQL", "REST API", "Microservices"],
            "Frontend Developer": ["JavaScript", "React", "CSS", "HTML", "TypeScript"],
            "Machine Learning Engineer": ["Python", "TensorFlow", "PyTorch", "AWS", "SQL"],
            "Data Engineer": ["Python", "SQL", "Apache Spark", "AWS", "Airflow"]
        }
        
        base_skills = skill_mapping.get(title, ["Python", "JavaScript", "SQL"])
        
        # Add some random additional skills
        all_skills = self.config['analysis']['skills_keywords']
        additional_skills = np.random.choice(
            [s for s in all_skills if s not in base_skills], 
            size=min(3, len(all_skills) - len(base_skills)), 
            replace=False
        )
        
        return base_skills + list(additional_skills)
    
    def _generate_job_description(self, title: str, skills: List[str]) -> str:
        """Generate a realistic job description"""
        descriptions = {
            "Software Engineer": f"We are looking for a talented {title} to join our team. You will work on building scalable applications using {', '.join(skills[:3])}.",
            "Data Scientist": f"Join our data team as a {title}. You'll analyze complex datasets and build ML models using {', '.join(skills[:3])}.",
            "DevOps Engineer": f"Seeking an experienced {title} to manage our cloud infrastructure using {', '.join(skills[:3])}."
        }
        
        return descriptions.get(title, f"Great opportunity for a {title} role focusing on {', '.join(skills[:2])}.")
    
    def _generate_salary_range(self, title: str, experience: str) -> str:
        """Generate salary range based on title and experience"""
        base_salaries = {
            "Entry Level": (60000, 90000),
            "Mid Level": (90000, 130000),
            "Senior Level": (130000, 180000),
            "Lead": (180000, 250000)
        }
        
        min_sal, max_sal = base_salaries.get(experience, (80000, 120000))
        
        # Adjust for high-demand roles
        if "Data Scientist" in title or "Machine Learning" in title:
            min_sal += 10000
            max_sal += 15000
        
        return f"${min_sal:,} - ${max_sal:,}"
    
    def analyze_skill_trends(self) -> Dict:
        """Analyze skill demand trends from job data"""
        logger.info("Analyzing skill trends...")
        
        if not self.job_data:
            logger.warning("No job data available for analysis")
            return {}
        
        # Extract all skills and their frequencies
        all_skills = []
        skill_by_title = {}
        skill_by_location = {}
        skill_by_company = {}
        
        for job in self.job_data:
            all_skills.extend(job.skills)
            
            # Skills by job title
            if job.title not in skill_by_title:
                skill_by_title[job.title] = []
            skill_by_title[job.title].extend(job.skills)
            
            # Skills by location
            location = job.location.split(',')[0]  # Get city/state
            if location not in skill_by_location:
                skill_by_location[location] = []
            skill_by_location[location].extend(job.skills)
            
            # Skills by company
            if job.company not in skill_by_company:
                skill_by_company[job.company] = []
            skill_by_company[job.company].extend(job.skills)
        
        # Calculate skill frequencies
        skill_frequency = Counter(all_skills)
        
        # Calculate trends over time (simplified)
        recent_skills = []
        older_skills = []
        
        cutoff_date = datetime.now() - timedelta(days=15)
        
        for job in self.job_data:
            job_date = datetime.strptime(job.posted_date, "%Y-%m-%d")
            if job_date > cutoff_date:
                recent_skills.extend(job.skills)
            else:
                older_skills.extend(job.skills)
        
        recent_freq = Counter(recent_skills)
        older_freq = Counter(older_skills)
        
        # Calculate skill growth trends
        skill_trends = {}
        all_skill_names = set(list(skill_frequency.keys()))
        
        for skill in all_skill_names:
            recent_count = recent_freq.get(skill, 0)
            older_count = older_freq.get(skill, 0)
            
            if older_count > 0:
                growth_rate = ((recent_count - older_count) / older_count) * 100
            else:
                growth_rate = 100 if recent_count > 0 else 0
            
            skill_trends[skill] = {
                'frequency': skill_frequency[skill],
                'growth_rate': growth_rate,
                'recent_count': recent_count,
                'older_count': older_count
            }
        
        self.skill_trends = {
            'overall_frequency': dict(skill_frequency.most_common()),
            'skill_trends': skill_trends,
            'by_job_title': {title: dict(Counter(skills)) for title, skills in skill_by_title.items()},
            'by_location': {loc: dict(Counter(skills)) for loc, skills in skill_by_location.items()},
            'by_company': {company: dict(Counter(skills)) for company, skills in skill_by_company.items()}
        }
        
        logger.info("Skill trend analysis completed")
        return self.skill_trends
    
    def analyze_market_insights(self) -> Dict:
        """Analyze broader market insights"""
        logger.info("Analyzing market insights...")
        
        if not self.job_data:
            return {}
        
        # Job title distribution
        job_titles = [job.title for job in self.job_data]
        title_distribution = dict(Counter(job_titles))
        
        # Location analysis
        locations = [job.location for job in self.job_data]
        location_distribution = dict(Counter(locations))
        
        # Company analysis
        companies = [job.company for job in self.job_data]
        company_distribution = dict(Counter(companies))
        
        # Job type analysis
        job_types = [job.job_type for job in self.job_data]
        type_distribution = dict(Counter(job_types))
        
        # Experience level analysis
        experience_levels = [job.experience_level for job in self.job_data]
        experience_distribution = dict(Counter(experience_levels))
        
        # Salary analysis (if available)
        salaries = []
        for job in self.job_data:
            if job.salary_range:
                # Extract numeric values from salary range
                salary_match = re.findall(r'\$([\d,]+)', job.salary_range)
                if salary_match:
                    avg_salary = sum([int(s.replace(',', '')) for s in salary_match]) / len(salary_match)
                    salaries.append(avg_salary)
        
        salary_insights = {}
        if salaries:
            salary_insights = {
                'average': np.mean(salaries),
                'median': np.median(salaries),
                'min': np.min(salaries),
                'max': np.max(salaries),
                'std': np.std(salaries)
            }
        
        self.market_insights = {
            'job_title_distribution': title_distribution,
            'location_distribution': location_distribution,
            'company_distribution': company_distribution,
            'job_type_distribution': type_distribution,
            'experience_level_distribution': experience_distribution,
            'salary_insights': salary_insights,
            'total_jobs': len(self.job_data),
            'analysis_date': datetime.now().strftime("%Y-%m-%d")
        }
        
        logger.info("Market insights analysis completed")
        return self.market_insights
    
    def export_for_tableau(self) -> Dict[str, str]:
        """Export processed data for Tableau visualization"""
        logger.info("Exporting data for Tableau...")
        
        exports = {}
        
        # Export job data
        if self.job_data:
            job_df = pd.DataFrame([
                {
                    'title': job.title,
                    'company': job.company,
                    'location': job.location,
                    'description': job.description,
                    'skills': ', '.join(job.skills),
                    'posted_date': job.posted_date,
                    'job_type': job.job_type,
                    'experience_level': job.experience_level,
                    'salary_range': job.salary_range
                }
                for job in self.job_data
            ])
            
            job_file = self.exports_dir / "job_postings.csv"
            job_df.to_csv(job_file, index=False)
            exports['job_postings'] = str(job_file)
        
        # Export skill trends
        if self.skill_trends:
            # Skill frequency data
            skill_df = pd.DataFrame([
                {
                    'skill': skill,
                    'frequency': freq,
                    'growth_rate': self.skill_trends['skill_trends'].get(skill, {}).get('growth_rate', 0),
                    'recent_count': self.skill_trends['skill_trends'].get(skill, {}).get('recent_count', 0),
                    'older_count': self.skill_trends['skill_trends'].get(skill, {}).get('older_count', 0)
                }
                for skill, freq in self.skill_trends['overall_frequency'].items()
            ])
            
            skill_file = self.exports_dir / "skill_trends.csv"
            skill_df.to_csv(skill_file, index=False)
            exports['skill_trends'] = str(skill_file)
            
            # Skills by job title
            title_skills_data = []
            for title, skills in self.skill_trends['by_job_title'].items():
                for skill, count in skills.items():
                    title_skills_data.append({
                        'job_title': title,
                        'skill': skill,
                        'count': count
                    })
            
            title_skills_df = pd.DataFrame(title_skills_data)
            title_skills_file = self.exports_dir / "skills_by_title.csv"
            title_skills_df.to_csv(title_skills_file, index=False)
            exports['skills_by_title'] = str(title_skills_file)
        
        # Export market insights
        if self.market_insights:
            insights_data = {
                'metric': [],
                'category': [],
                'value': [],
                'percentage': []
            }
            
            # Job title distribution
            total_jobs = self.market_insights['total_jobs']
            for title, count in self.market_insights['job_title_distribution'].items():
                insights_data['metric'].append('job_title')
                insights_data['category'].append(title)
                insights_data['value'].append(count)
                insights_data['percentage'].append((count / total_jobs) * 100)
            
            # Location distribution
            for location, count in self.market_insights['location_distribution'].items():
                insights_data['metric'].append('location')
                insights_data['category'].append(location)
                insights_data['value'].append(count)
                insights_data['percentage'].append((count / total_jobs) * 100)
            
            insights_df = pd.DataFrame(insights_data)
            insights_file = self.exports_dir / "market_insights.csv"
            insights_df.to_csv(insights_file, index=False)
            exports['market_insights'] = str(insights_file)
        
        logger.info(f"Exported {len(exports)} files for Tableau")
        return exports
    
    def generate_insights_report(self) -> str:
        """Generate a comprehensive insights report"""
        logger.info("Generating insights report...")
        
        report = []
        report.append("# LinkedIn Job Market Trends & Skill Demand Insights Report")
        report.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        
        if self.market_insights:
            report.append("## Market Overview")
            report.append(f"- Total Jobs Analyzed: {self.market_insights['total_jobs']}")
            
            # Top job titles
            top_titles = sorted(
                self.market_insights['job_title_distribution'].items(),
                key=lambda x: x[1], reverse=True
            )[:5]
            
            report.append("\n### Top Job Titles")
            for title, count in top_titles:
                percentage = (count / self.market_insights['total_jobs']) * 100
                report.append(f"- {title}: {count} jobs ({percentage:.1f}%)")
            
            # Top locations
            top_locations = sorted(
                self.market_insights['location_distribution'].items(),
                key=lambda x: x[1], reverse=True
            )[:5]
            
            report.append("\n### Top Locations")
            for location, count in top_locations:
                percentage = (count / self.market_insights['total_jobs']) * 100
                report.append(f"- {location}: {count} jobs ({percentage:.1f}%)")
        
        if self.skill_trends:
            report.append("\n## Skill Demand Analysis")
            
            # Top skills
            top_skills = sorted(
                self.skill_trends['overall_frequency'].items(),
                key=lambda x: x[1], reverse=True
            )[:10]
            
            report.append("\n### Most Demanded Skills")
            for skill, count in top_skills:
                report.append(f"- {skill}: {count} mentions")
            
            # Growing skills
            growing_skills = sorted(
                [
                    (skill, data['growth_rate'])
                    for skill, data in self.skill_trends['skill_trends'].items()
                    if data['growth_rate'] > 0
                ],
                key=lambda x: x[1], reverse=True
            )[:5]
            
            report.append("\n### Fastest Growing Skills")
            for skill, growth in growing_skills:
                report.append(f"- {skill}: {growth:.1f}% growth")
        
        report_text = "\n".join(report)
        
        # Save report
        report_file = self.exports_dir / "insights_report.md"
        with open(report_file, 'w') as f:
            f.write(report_text)
        
        logger.info(f"Insights report saved to {report_file}")
        return report_text
    
    def run_full_analysis(self, search_params: Dict = None) -> Dict:
        """Run complete analysis pipeline"""
        logger.info("Starting full analysis pipeline...")
        
        if search_params is None:
            search_params = {'count': 100}
        
        # Step 1: Collect data
        self.collect_linkedin_data(search_params)
        
        # Step 2: Analyze skill trends
        skill_trends = self.analyze_skill_trends()
        
        # Step 3: Analyze market insights
        market_insights = self.analyze_market_insights()
        
        # Step 4: Export for Tableau
        exports = self.export_for_tableau()
        
        # Step 5: Generate report
        report = self.generate_insights_report()
        
        results = {
            'job_count': len(self.job_data),
            'skill_trends': skill_trends,
            'market_insights': market_insights,
            'exports': exports,
            'report': report
        }
        
        logger.info("Full analysis pipeline completed")
        return results

if __name__ == "__main__":
    # Example usage
    analyzer = LinkedInJobAnalyzer()
    
    # Run analysis with default parameters
    results = analyzer.run_full_analysis({'count': 50})
    
    print(f"Analysis completed!")
    print(f"Jobs analyzed: {results['job_count']}")
    print(f"Exports created: {list(results['exports'].keys())}")
