"""
Streamlit Dashboard for School Exam Results Analysis
Interactive web application for visualizing and analyzing exam data
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.append(str(Path(__file__).parent))

from data_analysis import ExamAnalyzer

# Page configuration
st.set_page_config(
    page_title="School Exam Results Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    color: #2E86AB;
    text-align: center;
    padding: 1rem;
    margin-bottom: 2rem;
}

.metric-container {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 10px;
    margin: 0.5rem;
}

.stDataFrame {
    border: 1px solid #e6e6e6;
    border-radius: 5px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load exam data with caching"""
    data_path = Path(__file__).parent.parent / 'data' / 'exam_data.csv'
    if not data_path.exists():
        st.error(f"Data file not found at {data_path}. Please run data_generator.py first.")
        st.stop()
    
    return pd.read_csv(data_path)

def main():
    # Header
    st.markdown('<h1 class="main-header">🎓 School Exam Results Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    try:
        df = load_data()
        analyzer = ExamAnalyzer(df=df)
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()
    
    # Sidebar for filters
    st.sidebar.header("🔍 Filters")
    
    # Class filter
    classes = ['All'] + sorted(df['Class'].unique().tolist())
    selected_class = st.sidebar.selectbox("Select Class", classes)
    
    # Subject filter
    subjects = ['All'] + sorted(df['Subject'].unique().tolist())
    selected_subject = st.sidebar.selectbox("Select Subject", subjects)
    
    # Filter data based on selections
    filtered_df = df.copy()
    if selected_class != 'All':
        filtered_df = filtered_df[filtered_df['Class'] == selected_class]
    if selected_subject != 'All':
        filtered_df = filtered_df[filtered_df['Subject'] == selected_subject]
    
    # Update analyzer with filtered data
    if len(filtered_df) > 0:
        analyzer = ExamAnalyzer(df=filtered_df)
    else:
        st.warning("No data matches the selected filters.")
        return
    
    # Summary metrics
    st.header("📈 Key Metrics")
    stats = analyzer.get_summary_stats()
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Students", stats['unique_students'])
    with col2:
        st.metric("Total Records", stats['total_records'])
    with col3:
        st.metric("Average Score", f"{stats['average_score']:.1f}")
    with col4:
        st.metric("Highest Score", stats['max_score'])
    with col5:
        st.metric("Lowest Score", stats['min_score'])
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 Student Scores", "📊 Subject Analysis", "🥧 Grade Distribution", "🏆 Top Performers", "📊 Advanced Analytics"])
    
    with tab1:
        st.header("📋 Student Scores Table")
        
        # Display options
        col1, col2 = st.columns(2)
        with col1:
            show_all = st.checkbox("Show all records", value=False)
        with col2:
            if not show_all:
                num_records = st.slider("Number of records to show", 10, 100, 50)
            else:
                num_records = None
        
        # Get and display student scores
        scores_table = analyzer.get_student_scores_table(top_n=num_records)
        
        # Format the table for better display
        display_table = scores_table[['Name', 'Class', 'Subject', 'Score', 'Grade', 'Average_Score']].copy()
        display_table['Average_Score'] = display_table['Average_Score'].round(1)
        
        st.dataframe(
            display_table,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Name": "Student Name",
                "Class": "Class",
                "Subject": "Subject",
                "Score": st.column_config.NumberColumn("Score", format="%d"),
                "Grade": "Grade",
                "Average_Score": st.column_config.NumberColumn("Avg Score", format="%.1f")
            }
        )
        
        # Download button
        csv = display_table.to_csv(index=False)
        st.download_button(
            label="📥 Download Table as CSV",
            data=csv,
            file_name="student_scores.csv",
            mime="text/csv"
        )
    
    with tab2:
        st.header("📊 Subject Analysis")
        
        # Subject averages
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Average Scores by Subject")
            subject_avg = analyzer.get_subject_averages()
            
            # Display as metrics
            for _, row in subject_avg.iterrows():
                st.metric(
                    label=row['Subject'],
                    value=f"{row['Average_Score']:.1f}",
                    delta=f"±{row['Score_StdDev']:.1f}"
                )
        
        with col2:
            st.subheader("Subject Performance Chart")
            fig_subject = analyzer.create_subject_average_chart()
            st.plotly_chart(fig_subject, use_container_width=True)
        
        # Box plot for score distribution
        st.subheader("Score Distribution by Subject")
        fig_box = analyzer.create_box_plot_by_subject()
        st.plotly_chart(fig_box, use_container_width=True)
        
        # Subject statistics table
        st.subheader("Detailed Subject Statistics")
        st.dataframe(
            subject_avg,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Subject": "Subject",
                "Average_Score": st.column_config.NumberColumn("Avg Score", format="%.2f"),
                "Total_Exams": "Total Exams",
                "Score_StdDev": st.column_config.NumberColumn("Std Dev", format="%.2f"),
                "Unique_Students": "Students"
            }
        )
    
    with tab3:
        st.header("🥧 Grade Distribution")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            # Pie chart
            st.subheader("Grade Distribution")
            fig_pie = analyzer.create_grade_distribution_pie()
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Grade distribution table
            st.subheader("Grade Statistics")
            grade_dist = analyzer.get_grade_distribution()
            
            # Create a more visual representation
            for _, row in grade_dist.iterrows():
                st.metric(
                    label=f"Grade {row['Grade']}",
                    value=f"{row['Count']} students",
                    delta=f"{row['Percentage']}%"
                )
        
        # Score distribution histogram
        st.subheader("Score Distribution Histogram")
        fig_hist = analyzer.create_score_distribution_histogram()
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with tab4:
        st.header("🏆 Top Performers")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Top Students by Average Score")
            top_students = analyzer.get_top_performers(top_n=15)
            
            # Display as a formatted table
            st.dataframe(
                top_students,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "StudentID": "Student ID",
                    "Name": "Student Name",
                    "Class": "Class",
                    "Average_Score": st.column_config.NumberColumn("Average Score", format="%.2f")
                }
            )
        
        with col2:
            st.subheader("Class Performance Comparison")
            fig_class = analyzer.create_class_performance_chart()
            st.plotly_chart(fig_class, use_container_width=True)
            
            # Class performance table
            class_perf = analyzer.get_class_performance()
            st.dataframe(
                class_perf[['Class', 'Average_Score', 'Unique_Students']],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Class": "Class",
                    "Average_Score": st.column_config.NumberColumn("Avg Score", format="%.2f"),
                    "Unique_Students": "Students"
                }
            )
    
    with tab5:
        st.header("📊 Advanced Analytics")
        
        # Heatmap
        st.subheader("Subject vs Class Performance Heatmap")
        fig_heatmap = analyzer.create_subject_class_heatmap()
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Additional statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Performance Insights")
            
            # Calculate some insights
            subject_difficulty = analyzer.get_subject_averages().sort_values('Average_Score')
            hardest_subject = subject_difficulty.iloc[0]['Subject']
            easiest_subject = subject_difficulty.iloc[-1]['Subject']
            
            class_performance = analyzer.get_class_performance().sort_values('Average_Score')
            lowest_class = class_performance.iloc[0]['Class']
            highest_class = class_performance.iloc[-1]['Class']
            
            st.info(f"**Hardest Subject:** {hardest_subject}")
            st.info(f"**Easiest Subject:** {easiest_subject}")
            st.info(f"**Lowest Performing Class:** {lowest_class}")
            st.info(f"**Highest Performing Class:** {highest_class}")
        
        with col2:
            st.subheader("Data Quality Check")
            
            # Check for missing values, outliers, etc.
            total_records = len(filtered_df)
            missing_scores = filtered_df['Score'].isna().sum()
            score_range = filtered_df['Score'].max() - filtered_df['Score'].min()
            
            st.metric("Total Records", total_records)
            st.metric("Missing Scores", missing_scores)
            st.metric("Score Range", score_range)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>School Exam Results Dashboard | Data Science Project</p>
        <p>Built with Streamlit, Pandas, and Plotly</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
