# 🚀 Quick Start Guide - LinkedIn Job Market Analyzer

Get up and running with the LinkedIn Job Market Trends & Skill Demand Insights platform in minutes!

## ⚡ Quick Setup (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Demo Analysis
```bash
python demo.py
```

### 3. Start Web Interface
```bash
python app.py
```

### 4. Open Browser
Go to: `http://localhost:5000`

## 🎯 What You'll Get

### Immediate Results
- **50+ job postings** analyzed automatically
- **Top skills** identified and ranked
- **Market trends** visualized
- **Tableau exports** ready for download

### Interactive Dashboard
- 📊 Real-time charts and visualizations
- 🔍 Customizable analysis parameters
- 📁 One-click Tableau export
- 📱 Mobile-friendly interface

## 📊 Sample Output

```
🔧 TOP DEMANDED SKILLS
----------------------------------------
 1. Python                45 mentions (90.0%)
 2. JavaScript           38 mentions (76.0%)
 3. SQL                  32 mentions (64.0%)
 4. AWS                  28 mentions (56.0%)
 5. React                25 mentions (50.0%)

💼 TOP JOB TITLES
----------------------------------------
 1. Software Engineer           18 jobs (36.0%)
 2. Data Scientist              12 jobs (24.0%)
 3. DevOps Engineer              8 jobs (16.0%)
 4. Full Stack Developer         6 jobs (12.0%)
 5. Machine Learning Engineer    4 jobs (8.0%)
```

## 🔧 Customization Options

### Modify Analysis Parameters
Edit `config.json`:
```json
{
  "analysis": {
    "job_count": 100,
    "skills_keywords": ["Python", "JavaScript", "React"],
    "locations": ["United States", "Canada"]
  }
}
```

### Add Your Skills
Update the skills list in `config.json` to track specific technologies relevant to your analysis.

## 📈 Tableau Integration

### Export Files
After running analysis, download:
- `job_postings.csv` - Complete job data
- `skill_trends.csv` - Skill frequency and trends
- `skills_by_title.csv` - Skills by job role
- `tableau_config.json` - Dashboard configuration

### Import to Tableau
1. Open Tableau Desktop
2. Connect to CSV files
3. Use `tableau_config.json` as guide
4. Create recommended dashboards

## 🛠️ Troubleshooting

### Common Issues

**"Module not found" errors**
```bash
pip install -r requirements.txt
```

**Port 5000 already in use**
```bash
# Change port in app.py or kill existing process
netstat -ano | findstr :5000
```

**Analysis taking too long**
- Reduce job count in web interface
- Check system resources

### Getting Help
- Run: `python test_linkedin_analyzer.py`
- Check: `http://localhost:5000/api/health`
- Review: `README.md` for detailed documentation

## 🎨 Features Overview

### Real-time Analysis
- Live job market data processing
- Interactive skill trend analysis
- Geographic distribution insights
- Company hiring pattern analysis

### Advanced Visualizations
- Skill demand charts
- Job title distribution
- Location-based analysis
- Growth trend indicators
- Remote work insights

### Export Capabilities
- CSV files for Excel/Tableau
- JSON configuration files
- Automated dashboard scripts
- Data dictionaries

## 🔮 Next Steps

1. **Explore the Web Interface** - Run custom analyses
2. **Export to Tableau** - Create advanced visualizations
3. **Customize Analysis** - Modify config.json for your needs
4. **Integrate APIs** - Add real LinkedIn API data
5. **Share Insights** - Export reports and findings

## 📚 Resources

- **Full Documentation**: `README.md`
- **Configuration Guide**: `config.json`
- **Test Suite**: `test_linkedin_analyzer.py`
- **Demo Script**: `demo.py`

---

**Ready to analyze the job market? Run `python demo.py` to get started!** 🚀
