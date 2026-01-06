# LinkedIn: Job Market Trends & Skill Demand Insights

A comprehensive data analysis platform for analyzing LinkedIn job market trends, skill demands, and generating Tableau-ready visualizations.

## 🚀 Features

- **Real-time Job Data Analysis**: Collect and analyze job postings from LinkedIn
- **Skill Demand Tracking**: Identify trending skills and their market demand
- **Interactive Web Dashboard**: Beautiful, responsive web interface with real-time charts
- **Tableau Integration**: Export processed data directly to Tableau for advanced visualization
- **Market Insights**: Comprehensive analysis of job market trends, locations, and companies
- **Remote Work Analysis**: Track remote work trends and associated skill requirements

## 📊 What You Can Analyze

### Job Market Trends
- Job title distribution and popularity
- Geographic distribution of opportunities
- Company hiring patterns
- Salary trends and ranges
- Experience level requirements

### Skill Demand Analysis
- Most demanded skills across industries
- Skill growth trends and emerging technologies
- Skills by job role and seniority level
- Remote work skill requirements
- Skill combinations and clusters

### Market Insights
- Top hiring companies
- Location-based job distribution
- Job type preferences (Full-time, Contract, etc.)
- Experience level market demand
- Remote vs. on-site work trends

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the application** (optional):
   - Edit `config.json` to customize analysis parameters
   - Add LinkedIn API credentials for production use

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the web interface**:
   - Open your browser and go to `http://localhost:5000`
   - Start analyzing job market trends!

## 📁 Project Structure

```
linkedin-job-analyzer/
├── app.py                          # Main Flask web application
├── linkedin_job_analyzer.py        # Core analysis engine
├── data_processor.py               # Data cleaning and processing
├── tableau_exporter.py             # Tableau export functionality
├── config.json                     # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── data/                           # Data storage directory
└── tableau_exports/               # Tableau export files
```

## 🎯 Usage

### Web Interface

1. **Run Analysis**:
   - Set the number of jobs to analyze (10-1000)
   - Click "Run Analysis" to start processing
   - View real-time results and insights

2. **Explore Visualizations**:
   - Job title distribution charts
   - Geographic job distribution
   - Skill demand analysis
   - Growth trend indicators
   - Company hiring patterns

3. **Export to Tableau**:
   - Click "Export for Tableau" after running analysis
   - Download CSV files and configuration
   - Import into Tableau for advanced visualization

### Programmatic Usage

```python
from linkedin_job_analyzer import LinkedInJobAnalyzer

# Initialize analyzer
analyzer = LinkedInJobAnalyzer()

# Run complete analysis
results = analyzer.run_full_analysis({'count': 100})

# Access results
print(f"Analyzed {results['job_count']} jobs")
print(f"Found {len(results['skill_trends']['overall_frequency'])} unique skills")

# Export for Tableau
exports = analyzer.export_for_tableau()
```

## 📈 Tableau Integration

### Export Files

The system generates several CSV files optimized for Tableau:

- **job_postings.csv**: Complete job data with all attributes
- **skill_trends.csv**: Skill frequency and trend metrics
- **skills_by_title.csv**: Skills broken down by job role
- **skills_by_location.csv**: Geographic skill distribution
- **market_insights.csv**: Overall market statistics

### Tableau Configuration

- **tableau_config.json**: Workbook configuration with recommended dashboards
- **tableau_script.py**: Python script for automated dashboard creation
- **data_dictionary.json**: Complete field descriptions and data types

### Recommended Dashboards

1. **Job Market Overview**
   - Job title distribution (bar chart)
   - Geographic distribution (map/pie chart)
   - Company rankings (horizontal bar chart)

2. **Skill Demand Analysis**
   - Top skills by frequency (horizontal bar chart)
   - Skill growth trends (scatter plot)
   - Skills by job role (heatmap)

3. **Remote Work Insights**
   - Remote vs non-remote distribution (pie chart)
   - Skills for remote positions (bar chart)
   - Remote work by location (map)

## 🔧 Configuration

### config.json Settings

```json
{
  "linkedin_api": {
    "base_url": "https://api.linkedin.com/v2",
    "api_key": "your_api_key_here",
    "rate_limit": 100
  },
  "analysis": {
    "skills_keywords": ["Python", "JavaScript", "React", ...],
    "job_titles": ["Software Engineer", "Data Scientist", ...],
    "locations": ["United States", "Canada", ...]
  },
  "tableau": {
    "export_format": "csv",
    "include_metadata": true
  }
}
```

### Customization Options

- **Skills Keywords**: Add or modify the skills to track
- **Job Titles**: Customize the job titles to analyze
- **Locations**: Focus on specific geographic regions
- **Export Format**: Choose CSV, Excel, or JSON output
- **Visualization Colors**: Customize chart color schemes

## 📊 Sample Insights

### Most Demanded Skills (Sample)
1. Python - 85% of jobs
2. JavaScript - 78% of jobs
3. SQL - 72% of jobs
4. AWS - 65% of jobs
5. React - 58% of jobs

### Top Job Titles (Sample)
1. Software Engineer - 35% of postings
2. Data Scientist - 18% of postings
3. DevOps Engineer - 12% of postings
4. Full Stack Developer - 10% of postings
5. Machine Learning Engineer - 8% of postings

### Geographic Distribution (Sample)
1. San Francisco, CA - 22% of jobs
2. New York, NY - 18% of jobs
3. Seattle, WA - 12% of jobs
4. Austin, TX - 8% of jobs
5. Boston, MA - 7% of jobs

## 🔍 Data Sources

### Current Implementation
- **Mock Data**: Generated realistic job data for demonstration
- **Skill Extraction**: Automated skill identification from job descriptions
- **Trend Analysis**: Time-based skill demand calculations

### Production Integration
- **LinkedIn API**: Real job posting data (requires API credentials)
- **External APIs**: Integration with job boards and recruitment platforms
- **File Upload**: Support for CSV/Excel job data uploads

## 🚀 Advanced Features

### Skill Analysis
- **Skill Clustering**: Group related skills together
- **Trend Detection**: Identify emerging and declining skills
- **Demand Scoring**: Calculate skill demand scores
- **Growth Potential**: Predict skill growth trends

### Market Intelligence
- **Salary Analysis**: Extract and analyze salary information
- **Company Insights**: Track hiring patterns by company
- **Competitive Analysis**: Compare skill requirements across companies
- **Market Segmentation**: Analyze trends by industry or role

### Visualization
- **Interactive Charts**: Plotly-powered interactive visualizations
- **Real-time Updates**: Live data refresh and chart updates
- **Export Options**: Multiple export formats for different tools
- **Responsive Design**: Mobile-friendly interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

### Common Issues

**Q: The analysis is taking too long**
A: Reduce the job count in the analysis settings. Large datasets may take several minutes to process.

**Q: Tableau exports are not working**
A: Ensure you have run an analysis first. Check that the `tableau_exports/` directory is writable.

**Q: Skills are not being detected properly**
A: Update the `skills_keywords` list in `config.json` to include the skills you want to track.

**Q: Web interface is not loading**
A: Check that Flask is installed and port 5000 is available. Try running `python app.py` from the project directory.

### Getting Help

- Check the data dictionary for field descriptions
- Review the configuration file for customization options
- Examine the sample data to understand the expected format
- Use the health check endpoint: `http://localhost:5000/api/health`

## 🔮 Future Enhancements

- **Real-time Data**: Integration with live job posting APIs
- **Machine Learning**: Predictive modeling for skill trends
- **Advanced Analytics**: Statistical analysis and forecasting
- **API Integration**: RESTful API for external applications
- **Mobile App**: Native mobile application
- **Collaboration**: Multi-user analysis and sharing features

---

**Built with ❤️ for data-driven career insights**
#   F i n a n c i a l _ E x p e n s e _ T r a c k e r  
 