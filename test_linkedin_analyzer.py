"""
Test script for LinkedIn Job Market Trends Analyzer

This script demonstrates the core functionality and validates the analysis pipeline.
"""

import sys
import os
from pathlib import Path

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from linkedin_job_analyzer import LinkedInJobAnalyzer
from data_processor import DataProcessor
from tableau_exporter import TableauExporter
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_basic_functionality():
    """Test basic analyzer functionality"""
    logger.info("Testing basic analyzer functionality...")
    
    try:
        # Initialize analyzer
        analyzer = LinkedInJobAnalyzer()
        logger.info("✓ Analyzer initialized successfully")
        
        # Run small analysis
        results = analyzer.run_full_analysis({'count': 10})
        logger.info(f"✓ Analysis completed - {results['job_count']} jobs analyzed")
        
        # Check results structure
        assert 'job_count' in results
        assert 'skill_trends' in results
        assert 'market_insights' in results
        assert 'exports' in results
        logger.info("✓ Results structure validated")
        
        return True
        
    except Exception as e:
        logger.error(f"✗ Basic functionality test failed: {e}")
        return False

def test_data_processing():
    """Test data processing functionality"""
    logger.info("Testing data processing...")
    
    try:
        processor = DataProcessor()
        logger.info("✓ Data processor initialized")
        
        # Test with sample data
        sample_jobs = [
            {
                'title': 'Software Engineer',
                'company': 'Tech Corp',
                'location': 'San Francisco, CA',
                'description': 'Looking for a Python developer with React experience',
                'skills': ['Python', 'React', 'JavaScript'],
                'posted_date': '2024-01-15',
                'job_type': 'Full-time',
                'experience_level': 'Mid Level'
            }
        ]
        
        cleaned_jobs = processor.clean_job_data(sample_jobs)
        logger.info(f"✓ Data cleaning completed - {len(cleaned_jobs)} jobs processed")
        
        # Test skill aggregation
        skill_stats = processor.aggregate_skill_data(cleaned_jobs)
        logger.info(f"✓ Skill aggregation completed - {len(skill_stats['total_mentions'])} skills found")
        
        # Test trend calculation
        trends = processor.calculate_skill_trends(skill_stats)
        logger.info(f"✓ Trend calculation completed - {len(trends)} skill trends")
        
        return True
        
    except Exception as e:
        logger.error(f"✗ Data processing test failed: {e}")
        return False

def test_tableau_export():
    """Test Tableau export functionality"""
    logger.info("Testing Tableau export...")
    
    try:
        exporter = TableauExporter()
        logger.info("✓ Tableau exporter initialized")
        
        # Create sample data
        import pandas as pd
        
        sample_data = {
            'job_details': pd.DataFrame([
                {'title': 'Software Engineer', 'company': 'Tech Corp', 'location': 'SF'},
                {'title': 'Data Scientist', 'company': 'Data Inc', 'location': 'NYC'}
            ]),
            'skill_frequency': pd.DataFrame([
                {'skill': 'Python', 'frequency': 10},
                {'skill': 'JavaScript', 'frequency': 8}
            ])
        }
        
        # Test export
        exported_files = exporter.export_dataframes(sample_data, 'csv')
        logger.info(f"✓ Tableau export completed - {len(exported_files)} files created")
        
        # Test complete package export
        package_files = exporter.export_complete_package(sample_data)
        logger.info(f"✓ Complete package export - {len(package_files)} files created")
        
        return True
        
    except Exception as e:
        logger.error(f"✗ Tableau export test failed: {e}")
        return False

def test_web_application():
    """Test web application startup"""
    logger.info("Testing web application...")
    
    try:
        # Import the Flask app
        from app import app
        
        # Test app creation
        assert app is not None
        logger.info("✓ Flask app created successfully")
        
        # Test configuration
        with app.test_client() as client:
            response = client.get('/api/health')
            assert response.status_code == 200
            logger.info("✓ Health check endpoint working")
        
        return True
        
    except Exception as e:
        logger.error(f"✗ Web application test failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    logger.info("Starting LinkedIn Job Analyzer Test Suite")
    logger.info("=" * 50)
    
    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("Data Processing", test_data_processing),
        ("Tableau Export", test_tableau_export),
        ("Web Application", test_web_application)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        logger.info(f"\nRunning {test_name} Test...")
        try:
            if test_func():
                passed += 1
                logger.info(f"✓ {test_name} Test PASSED")
            else:
                logger.error(f"✗ {test_name} Test FAILED")
        except Exception as e:
            logger.error(f"✗ {test_name} Test FAILED with exception: {e}")
    
    logger.info("\n" + "=" * 50)
    logger.info(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        logger.info("🎉 All tests passed! The LinkedIn Job Analyzer is ready to use.")
        return True
    else:
        logger.error(f"❌ {total - passed} tests failed. Please check the errors above.")
        return False

def demo_analysis():
    """Run a demonstration analysis"""
    logger.info("\nRunning LinkedIn Job Market Analysis Demo...")
    logger.info("=" * 50)
    
    try:
        # Initialize analyzer
        analyzer = LinkedInJobAnalyzer()
        
        # Run analysis
        results = analyzer.run_full_analysis({'count': 25})
        
        # Display results
        logger.info(f"📊 Analysis Complete!")
        logger.info(f"   Jobs Analyzed: {results['job_count']}")
        
        # Skill insights
        if results['skill_trends']:
            top_skills = sorted(
                results['skill_trends']['overall_frequency'].items(),
                key=lambda x: x[1], reverse=True
            )[:5]
            
            logger.info("🔧 Top Skills:")
            for skill, count in top_skills:
                logger.info(f"   {skill}: {count} mentions")
        
        # Market insights
        if results['market_insights']:
            top_titles = sorted(
                results['market_insights']['job_title_distribution'].items(),
                key=lambda x: x[1], reverse=True
            )[:3]
            
            logger.info("💼 Top Job Titles:")
            for title, count in top_titles:
                logger.info(f"   {title}: {count} jobs")
        
        # Export status
        if results['exports']:
            logger.info("📁 Exports Created:")
            for export_type, filepath in results['exports'].items():
                logger.info(f"   {export_type}: {filepath}")
        
        logger.info("\n🚀 Ready to start the web application!")
        logger.info("   Run: python app.py")
        logger.info("   Then visit: http://localhost:5000")
        
        return True
        
    except Exception as e:
        logger.error(f"Demo analysis failed: {e}")
        return False

if __name__ == "__main__":
    print("LinkedIn Job Market Trends Analyzer - Test Suite")
    print("=" * 60)
    
    # Check if we should run tests or demo
    if len(sys.argv) > 1 and sys.argv[1] == '--demo':
        demo_analysis()
    else:
        # Run all tests
        success = run_all_tests()
        
        if success:
            print("\nWould you like to see a demo analysis? Run:")
            print("python test_linkedin_analyzer.py --demo")
        else:
            print("\nSome tests failed. Please check the errors above.")
            sys.exit(1)
