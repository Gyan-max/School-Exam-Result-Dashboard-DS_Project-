#!/usr/bin/env python3
"""
Test script to verify the School Exam Results Dashboard functionality
"""
import sys
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent / 'src'))

from data_analysis import ExamAnalyzer

def main():
    print("🧪 TESTING SCHOOL EXAM RESULTS DASHBOARD")
    print("=" * 50)
    
    try:
        # Load the data
        data_path = Path(__file__).parent / 'data' / 'exam_data.csv'
        print(f"📊 Loading data from: {data_path}")
        
        analyzer = ExamAnalyzer(data_path=str(data_path))
        print("✅ Data loaded successfully!")
        
        # Test basic statistics
        stats = analyzer.get_summary_stats()
        print(f"\n📈 BASIC STATISTICS:")
        print(f"   Total records: {stats['total_records']}")
        print(f"   Unique students: {stats['unique_students']}")
        print(f"   Average score: {stats['average_score']:.2f}")
        print(f"   Score range: {stats['min_score']} - {stats['max_score']}")
        
        # Test subject analysis
        subject_stats = analyzer.get_subject_averages()
        print(f"\n📚 SUBJECT PERFORMANCE:")
        for _, row in subject_stats.head(3).iterrows():
            print(f"   {row['Subject']}: {row['Average_Score']:.2f} avg")
        
        # Test grade distribution
        grade_dist = analyzer.get_grade_distribution()
        print(f"\n🥧 GRADE DISTRIBUTION:")
        for _, row in grade_dist.iterrows():
            print(f"   Grade {row['Grade']}: {row['Count']} students ({row['Percentage']}%)")
        
        # Test top performers
        top_students = analyzer.get_top_performers(top_n=5)
        print(f"\n🏆 TOP 5 PERFORMERS:")
        for _, row in top_students.iterrows():
            print(f"   {row['Name']} ({row['Class']}): {row['Average_Score']:.2f}")
        
        print(f"\n✅ ALL TESTS PASSED!")
        print(f"🚀 Dashboard is ready to use!")
        
        # Instructions
        print(f"\n" + "=" * 50)
        print(f"📋 HOW TO USE:")
        print(f"1. 🌐 Streamlit Dashboard:")
        print(f"   streamlit run src/dashboard.py")
        print(f"   Then open http://localhost:8501")
        print(f"")
        print(f"2. 📓 Jupyter Notebook:")
        print(f"   jupyter lab notebooks/exam_analysis.ipynb")
        print(f"")
        print(f"3. 🐍 Python Analysis:")
        print(f"   python -c 'from src.data_analysis import *; analyzer = load_and_analyze(\"data/exam_data.csv\")'")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
