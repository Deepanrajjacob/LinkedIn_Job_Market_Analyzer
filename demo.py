"""
LinkedIn Job Market Trends Analyzer - Demo Script

This script demonstrates the key features of the LinkedIn Job Market Analysis platform.
"""

import sys
import os
from pathlib import Path

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from linkedin_job_analyzer import LinkedInJobAnalyzer
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🔍 LinkedIn Job Market Trends & Skill Demand Insights")
    print("=" * 70)
    print("📊 Comprehensive Analysis Platform for Job Market Intelligence")
    print("🎯 Features: Real-time Analysis | Tableau Export | Web Dashboard")
    print("=" * 70)
    print()

def run_demo_analysis():
    """Run a comprehensive demo analysis"""
    print("🚀 Starting LinkedIn Job Market Analysis Demo...")
    print()
    
    try:
        # Initialize the analyzer
        print("📋 Initializing LinkedIn Job Analyzer...")
        analyzer = LinkedInJobAnalyzer()
        print("✅ Analyzer initialized successfully!")
        print()
        
        # Run analysis with sample data
        print("🔍 Collecting and analyzing job market data...")
        print("   (This may take a few moments)")
        print()
        
        results = analyzer.run_full_analysis({'count': 50})
        
        # Display results
        print("📈 ANALYSIS RESULTS")
        print("-" * 40)
        print(f"📊 Jobs Analyzed: {results['job_count']}")
        print(f"🔧 Unique Skills Found: {len(results['skill_trends']['overall_frequency'])}")
        print(f"🏢 Companies: {len(results['market_insights']['company_distribution'])}")
        print(f"📍 Locations: {len(results['market_insights']['location_distribution'])}")
        print()
        
        # Top Skills Analysis
        print("🔧 TOP DEMANDED SKILLS")
        print("-" * 40)
        top_skills = sorted(
            results['skill_trends']['overall_frequency'].items(),
            key=lambda x: x[1], reverse=True
        )[:10]
        
        for i, (skill, count) in enumerate(top_skills, 1):
            percentage = (count / results['job_count']) * 100
            print(f"{i:2d}. {skill:<20} {count:3d} mentions ({percentage:5.1f}%)")
        print()
        
        # Job Title Distribution
        print("💼 TOP JOB TITLES")
        print("-" * 40)
        top_titles = sorted(
            results['market_insights']['job_title_distribution'].items(),
            key=lambda x: x[1], reverse=True
        )[:8]
        
        for i, (title, count) in enumerate(top_titles, 1):
            percentage = (count / results['job_count']) * 100
            print(f"{i:2d}. {title:<30} {count:3d} jobs ({percentage:5.1f}%)")
        print()
        
        # Geographic Distribution
        print("📍 TOP LOCATIONS")
        print("-" * 40)
        top_locations = sorted(
            results['market_insights']['location_distribution'].items(),
            key=lambda x: x[1], reverse=True
        )[:8]
        
        for i, (location, count) in enumerate(top_locations, 1):
            percentage = (count / results['job_count']) * 100
            print(f"{i:2d}. {location:<30} {count:3d} jobs ({percentage:5.1f}%)")
        print()
        
        # Company Distribution
        print("🏢 TOP HIRING COMPANIES")
        print("-" * 40)
        top_companies = sorted(
            results['market_insights']['company_distribution'].items(),
            key=lambda x: x[1], reverse=True
        )[:8]
        
        for i, (company, count) in enumerate(top_companies, 1):
            percentage = (count / results['job_count']) * 100
            print(f"{i:2d}. {company:<30} {count:3d} jobs ({percentage:5.1f}%)")
        print()
        
        # Experience Level Analysis
        print("🎯 EXPERIENCE LEVEL DISTRIBUTION")
        print("-" * 40)
        exp_levels = results['market_insights']['experience_level_distribution']
        for level, count in exp_levels.items():
            percentage = (count / results['job_count']) * 100
            print(f"   {level:<20} {count:3d} jobs ({percentage:5.1f}%)")
        print()
        
        # Export Information
        print("📁 TABLEAU EXPORTS CREATED")
        print("-" * 40)
        if results['exports']:
            for export_type, filepath in results['exports'].items():
                filename = filepath.split('/')[-1] if '/' in filepath else filepath.split('\\')[-1]
                print(f"   ✅ {export_type:<25} -> {filename}")
        else:
            print("   No exports created")
        print()
        
        # Key Insights
        print("💡 KEY INSIGHTS")
        print("-" * 40)
        
        # Most demanded skill
        most_demanded = top_skills[0]
        print(f"   🔥 Most Demanded Skill: {most_demanded[0]} ({most_demanded[1]} mentions)")
        
        # Most popular job title
        most_popular = top_titles[0]
        print(f"   💼 Most Popular Role: {most_popular[0]} ({most_popular[1]} jobs)")
        
        # Top location
        top_location = top_locations[0]
        print(f"   📍 Top Location: {top_location[0]} ({top_location[1]} jobs)")
        
        # Top company
        top_company = top_companies[0]
        print(f"   🏢 Top Hiring Company: {top_company[0]} ({top_company[1]} jobs)")
        
        print()
        
        # Salary insights
        if results['market_insights']['salary_insights']:
            salary_info = results['market_insights']['salary_insights']
            avg_salary = salary_info['average']
            print(f"   💰 Average Salary: ${avg_salary:,.0f}")
            print()
        
        return True
        
    except Exception as e:
        logger.error(f"Demo analysis failed: {e}")
        print(f"❌ Error during analysis: {e}")
        return False

def show_web_interface_info():
    """Show information about the web interface"""
    print("🌐 WEB INTERFACE")
    print("-" * 40)
    print("   🚀 To start the web dashboard:")
    print("      python app.py")
    print("   📱 Then open your browser to:")
    print("      http://localhost:5000")
    print()
    print("   ✨ Features available in web interface:")
    print("      • Interactive charts and visualizations")
    print("      • Real-time analysis with customizable parameters")
    print("      • Export data directly to Tableau")
    print("      • Download CSV files for external analysis")
    print("      • Beautiful, responsive design")
    print()

def show_tableau_integration():
    """Show Tableau integration information"""
    print("📊 TABLEAU INTEGRATION")
    print("-" * 40)
    print("   📁 Exported files for Tableau:")
    print("      • job_postings.csv - Complete job data")
    print("      • skill_trends.csv - Skill frequency and trends")
    print("      • skills_by_title.csv - Skills by job role")
    print("      • skills_by_location.csv - Geographic skill distribution")
    print("      • market_insights.csv - Market statistics")
    print()
    print("   📋 Configuration files:")
    print("      • tableau_config.json - Dashboard configuration")
    print("      • data_dictionary.json - Field descriptions")
    print("      • tableau_script.py - Automated dashboard creation")
    print()
    print("   🎯 Recommended Tableau dashboards:")
    print("      1. Job Market Overview")
    print("      2. Skill Demand Analysis")
    print("      3. Remote Work Insights")
    print()

def main():
    """Main demo function"""
    print_banner()
    
    # Run demo analysis
    success = run_demo_analysis()
    
    if success:
        print("🎉 Demo completed successfully!")
        print()
        
        # Show additional information
        show_web_interface_info()
        show_tableau_integration()
        
        print("🚀 NEXT STEPS")
        print("-" * 40)
        print("   1. Start the web interface: python app.py")
        print("   2. Open http://localhost:5000 in your browser")
        print("   3. Run custom analysis with your parameters")
        print("   4. Export data to Tableau for advanced visualization")
        print("   5. Explore the interactive charts and insights")
        print()
        
        print("📚 For more information, see README.md")
        print("🔧 To customize analysis, edit config.json")
        
    else:
        print("❌ Demo failed. Please check the error messages above.")
        print("💡 Try running: python test_linkedin_analyzer.py")
    
    print()
    print("=" * 70)

if __name__ == "__main__":
    main()
