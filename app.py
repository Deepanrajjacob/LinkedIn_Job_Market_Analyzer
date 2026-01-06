"""
LinkedIn Job Market Trends & Skill Demand Insights - Web Application

A comprehensive web application for analyzing job market trends and skill demands
with interactive visualizations and Tableau export capabilities.
"""

from flask import Flask, render_template_string, jsonify, request, send_file
from flask_cors import CORS
import json
import os
from datetime import datetime
from pathlib import Path
import pandas as pd
import plotly.graph_objs as go
import plotly.utils
from linkedin_job_analyzer import LinkedInJobAnalyzer
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize the analyzer
analyzer = LinkedInJobAnalyzer()

# HTML Template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LinkedIn Job Market Trends & Skill Demand Insights</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        .main-container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            margin: 20px auto;
            max-width: 1400px;
        }
        
        .header {
            background: linear-gradient(135deg, #0077b5, #005885);
            color: white;
            padding: 30px;
            text-align: center;
            border-radius: 20px 20px 0 0;
        }
        
        .header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            font-weight: 300;
        }
        
        .header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }
        
        .content {
            padding: 40px;
        }
        
        .stats-card {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 20px;
            text-align: center;
        }
        
        .stats-card h3 {
            font-size: 2rem;
            margin-bottom: 10px;
        }
        
        .stats-card p {
            margin: 0;
            opacity: 0.9;
        }
        
        .chart-container {
            background: white;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 30px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.08);
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            border-radius: 10px;
            padding: 12px 25px;
            font-weight: 600;
        }
        
        .btn-success {
            background: linear-gradient(135deg, #51cf66, #40c057);
            border: none;
            border-radius: 10px;
            padding: 12px 25px;
            font-weight: 600;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 40px;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .insight-card {
            background: #f8f9fa;
            border-left: 4px solid #0077b5;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 0 10px 10px 0;
        }
        
        .skill-tag {
            display: inline-block;
            background: #0077b5;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            margin: 3px;
            font-size: 0.9rem;
        }
        
        .skill-tag.growing {
            background: #28a745;
        }
        
        .skill-tag.declining {
            background: #dc3545;
        }
    </style>
</head>
<body>
    <div class="container-fluid">
        <div class="main-container">
            <div class="header">
                <h1><i class="fab fa-linkedin"></i> LinkedIn Job Market Trends</h1>
                <p>Comprehensive Analysis of Skill Demand & Market Insights</p>
            </div>
            
            <div class="content">
                <!-- Control Panel -->
                <div class="row mb-4">
                    <div class="col-md-6">
                        <div class="chart-container">
                            <h4><i class="fas fa-cog"></i> Analysis Controls</h4>
                            <div class="mb-3">
                                <label for="jobCount" class="form-label">Number of Jobs to Analyze</label>
                                <input type="number" class="form-control" id="jobCount" value="100" min="10" max="1000">
                            </div>
                            <button class="btn btn-primary" onclick="runAnalysis()">
                                <i class="fas fa-play"></i> Run Analysis
                            </button>
                            <button class="btn btn-success ms-2" onclick="exportToTableau()">
                                <i class="fas fa-download"></i> Export for Tableau
                            </button>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div id="loading" class="loading">
                            <div class="spinner"></div>
                            <p>Analyzing job market data...</p>
                        </div>
                    </div>
                </div>
                
                <!-- Statistics Cards -->
                <div class="row mb-4" id="statsRow" style="display: none;">
                    <div class="col-md-3">
                        <div class="stats-card">
                            <h3 id="totalJobs">0</h3>
                            <p>Total Jobs Analyzed</p>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="stats-card">
                            <h3 id="uniqueSkills">0</h3>
                            <p>Unique Skills Found</p>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="stats-card">
                            <h3 id="topLocations">0</h3>
                            <p>Top Locations</p>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="stats-card">
                            <h3 id="avgSalary">$0</h3>
                            <p>Average Salary</p>
                        </div>
                    </div>
                </div>
                
                <!-- Charts Row -->
                <div class="row mb-4">
                    <div class="col-md-6">
                        <div class="chart-container">
                            <h4><i class="fas fa-chart-bar"></i> Top Job Titles</h4>
                            <div id="jobTitlesChart"></div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="chart-container">
                            <h4><i class="fas fa-map-marker-alt"></i> Job Distribution by Location</h4>
                            <div id="locationsChart"></div>
                        </div>
                    </div>
                </div>
                
                <div class="row mb-4">
                    <div class="col-md-12">
                        <div class="chart-container">
                            <h4><i class="fas fa-code"></i> Skill Demand Analysis</h4>
                            <div id="skillsChart"></div>
                        </div>
                    </div>
                </div>
                
                <div class="row mb-4">
                    <div class="col-md-6">
                        <div class="chart-container">
                            <h4><i class="fas fa-chart-line"></i> Skill Growth Trends</h4>
                            <div id="skillGrowthChart"></div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="chart-container">
                            <h4><i class="fas fa-building"></i> Top Companies</h4>
                            <div id="companiesChart"></div>
                        </div>
                    </div>
                </div>
                
                <!-- Insights Section -->
                <div class="row">
                    <div class="col-md-12">
                        <div class="chart-container">
                            <h4><i class="fas fa-lightbulb"></i> Key Insights</h4>
                            <div id="insightsContent">
                                <p>Click "Run Analysis" to generate insights about the job market trends and skill demands.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        let analysisResults = null;
        
        async function runAnalysis() {
            const jobCount = document.getElementById('jobCount').value;
            const loading = document.getElementById('loading');
            const statsRow = document.getElementById('statsRow');
            
            // Show loading
            loading.style.display = 'block';
            statsRow.style.display = 'none';
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ job_count: parseInt(jobCount) })
                });
                
                if (!response.ok) {
                    throw new Error('Analysis failed');
                }
                
                analysisResults = await response.json();
                displayResults(analysisResults);
                
            } catch (error) {
                alert('Error: ' + error.message);
            } finally {
                loading.style.display = 'none';
                statsRow.style.display = 'flex';
            }
        }
        
        function displayResults(results) {
            // Update statistics
            document.getElementById('totalJobs').textContent = results.job_count || 0;
            document.getElementById('uniqueSkills').textContent = Object.keys(results.skill_trends?.overall_frequency || {}).length;
            document.getElementById('topLocations').textContent = Object.keys(results.market_insights?.location_distribution || {}).length;
            
            const avgSalary = results.market_insights?.salary_insights?.average;
            if (avgSalary) {
                document.getElementById('avgSalary').textContent = '$' + Math.round(avgSalary).toLocaleString();
            }
            
            // Create charts
            createJobTitlesChart(results.market_insights?.job_title_distribution || {});
            createLocationsChart(results.market_insights?.location_distribution || {});
            createSkillsChart(results.skill_trends?.overall_frequency || {});
            createSkillGrowthChart(results.skill_trends?.skill_trends || {});
            createCompaniesChart(results.market_insights?.company_distribution || {});
            
            // Display insights
            displayInsights(results);
        }
        
        function createJobTitlesChart(data) {
            const titles = Object.keys(data).slice(0, 10);
            const counts = titles.map(title => data[title]);
            
            const trace = {
                x: titles,
                y: counts,
                type: 'bar',
                marker: {
                    color: '#0077b5'
                }
            };
            
            const layout = {
                title: '',
                xaxis: { title: 'Job Title' },
                yaxis: { title: 'Number of Jobs' },
                margin: { t: 0 }
            };
            
            Plotly.newPlot('jobTitlesChart', [trace], layout, {responsive: true});
        }
        
        function createLocationsChart(data) {
            const locations = Object.keys(data).slice(0, 8);
            const counts = locations.map(location => data[location]);
            
            const trace = {
                labels: locations,
                values: counts,
                type: 'pie',
                marker: {
                    colors: ['#0077b5', '#005885', '#28a745', '#ffc107', '#dc3545', '#6f42c1', '#fd7e14', '#20c997']
                }
            };
            
            const layout = {
                title: '',
                margin: { t: 0 }
            };
            
            Plotly.newPlot('locationsChart', [trace], layout, {responsive: true});
        }
        
        function createSkillsChart(data) {
            const skills = Object.keys(data).slice(0, 15);
            const counts = skills.map(skill => data[skill]);
            
            const trace = {
                x: counts,
                y: skills,
                type: 'bar',
                orientation: 'h',
                marker: {
                    color: '#28a745'
                }
            };
            
            const layout = {
                title: '',
                xaxis: { title: 'Frequency' },
                yaxis: { title: 'Skills' },
                margin: { t: 0 }
            };
            
            Plotly.newPlot('skillsChart', [trace], layout, {responsive: true});
        }
        
        function createSkillGrowthChart(data) {
            const skills = Object.keys(data);
            const growthRates = skills.map(skill => data[skill].growth_rate || 0);
            
            // Filter out skills with no growth data
            const validSkills = [];
            const validGrowth = [];
            
            for (let i = 0; i < skills.length; i++) {
                if (growthRates[i] !== 0) {
                    validSkills.push(skills[i]);
                    validGrowth.push(growthRates[i]);
                }
            }
            
            const trace = {
                x: validSkills.slice(0, 10),
                y: validGrowth.slice(0, 10),
                type: 'bar',
                marker: {
                    color: validGrowth.slice(0, 10).map(rate => rate > 0 ? '#28a745' : '#dc3545')
                }
            };
            
            const layout = {
                title: '',
                xaxis: { title: 'Skills' },
                yaxis: { title: 'Growth Rate (%)' },
                margin: { t: 0 }
            };
            
            Plotly.newPlot('skillGrowthChart', [trace], layout, {responsive: true});
        }
        
        function createCompaniesChart(data) {
            const companies = Object.keys(data).slice(0, 10);
            const counts = companies.map(company => data[company]);
            
            const trace = {
                x: companies,
                y: counts,
                type: 'bar',
                marker: {
                    color: '#6f42c1'
                }
            };
            
            const layout = {
                title: '',
                xaxis: { title: 'Company' },
                yaxis: { title: 'Number of Jobs' },
                margin: { t: 0 }
            };
            
            Plotly.newPlot('companiesChart', [trace], layout, {responsive: true});
        }
        
        function displayInsights(results) {
            const insightsContent = document.getElementById('insightsContent');
            let insights = '<div class="row">';
            
            // Top skills insights
            if (results.skill_trends?.overall_frequency) {
                const topSkills = Object.entries(results.skill_trends.overall_frequency)
                    .sort((a, b) => b[1] - a[1])
                    .slice(0, 10);
                
                insights += '<div class="col-md-6">';
                insights += '<h5><i class="fas fa-code"></i> Most Demanded Skills</h5>';
                topSkills.forEach(([skill, count]) => {
                    insights += `<span class="skill-tag">${skill} (${count})</span>`;
                });
                insights += '</div>';
            }
            
            // Growing skills insights
            if (results.skill_trends?.skill_trends) {
                const growingSkills = Object.entries(results.skill_trends.skill_trends)
                    .filter(([skill, data]) => data.growth_rate > 0)
                    .sort((a, b) => b[1].growth_rate - a[1].growth_rate)
                    .slice(0, 5);
                
                insights += '<div class="col-md-6">';
                insights += '<h5><i class="fas fa-chart-line"></i> Fastest Growing Skills</h5>';
                growingSkills.forEach(([skill, data]) => {
                    insights += `<span class="skill-tag growing">${skill} (+${data.growth_rate.toFixed(1)}%)</span>`;
                });
                insights += '</div>';
            }
            
            insights += '</div>';
            
            // Market insights
            if (results.market_insights) {
                insights += '<div class="mt-4">';
                insights += '<h5><i class="fas fa-chart-pie"></i> Market Overview</h5>';
                
                const totalJobs = results.market_insights.total_jobs;
                const topTitle = Object.keys(results.market_insights.job_title_distribution || {})[0];
                const topLocation = Object.keys(results.market_insights.location_distribution || {})[0];
                
                insights += `<p><strong>Most Popular Role:</strong> ${topTitle}</p>`;
                insights += `<p><strong>Top Location:</strong> ${topLocation}</p>`;
                insights += `<p><strong>Analysis Date:</strong> ${results.market_insights.analysis_date}</p>`;
                
                if (results.market_insights.salary_insights) {
                    const avgSalary = Math.round(results.market_insights.salary_insights.average);
                    insights += `<p><strong>Average Salary:</strong> $${avgSalary.toLocaleString()}</p>`;
                }
                
                insights += '</div>';
            }
            
            insightsContent.innerHTML = insights;
        }
        
        async function exportToTableau() {
            if (!analysisResults) {
                alert('Please run analysis first before exporting to Tableau.');
                return;
            }
            
            try {
                const response = await fetch('/api/export-tableau', {
                    method: 'POST'
                });
                
                if (!response.ok) {
                    throw new Error('Export failed');
                }
                
                const result = await response.json();
                
                // Create download links
                let downloadLinks = '<div class="alert alert-success"><h5>Tableau Export Files Ready:</h5><ul>';
                Object.entries(result.exports).forEach(([type, filepath]) => {
                    const filename = filepath.split('/').pop();
                    downloadLinks += `<li><a href="/download/${filename}" target="_blank">${filename}</a></li>`;
                });
                downloadLinks += '</ul></div>';
                
                document.getElementById('insightsContent').innerHTML = downloadLinks;
                
            } catch (error) {
                alert('Error: ' + error.message);
            }
        }
        
        // Initialize with sample data
        window.onload = function() {
            // You can add initialization code here if needed
        };
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Serve the main HTML interface"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/analyze', methods=['POST'])
def analyze_jobs():
    """API endpoint to run job market analysis"""
    try:
        data = request.get_json()
        job_count = data.get('job_count', 100)
        
        # Run analysis
        results = analyzer.run_full_analysis({'count': job_count})
        
        return jsonify(results)
    
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/export-tableau', methods=['POST'])
def export_tableau():
    """API endpoint to export data for Tableau"""
    try:
        # Export current analysis results
        exports = analyzer.export_for_tableau()
        
        return jsonify({'exports': exports, 'message': 'Export completed successfully'})
    
    except Exception as e:
        logger.error(f"Export error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download exported files"""
    try:
        file_path = analyzer.exports_dir / filename
        if file_path.exists():
            return send_file(str(file_path), as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'data_dir': str(analyzer.data_dir),
        'exports_dir': str(analyzer.exports_dir)
    })

if __name__ == '__main__':
    print("🚀 Starting LinkedIn Job Market Trends Analyzer...")
    print("📊 Open your browser and go to: http://localhost:5000")
    print("🔍 Ready to analyze job market trends and skill demands!")
    
    app.run(debug=True, host='0.0.0.0', port=5000)