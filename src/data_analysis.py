"""
Data Analysis Module for School Exam Results Dashboard
Contains core analysis functions for exam data processing and visualization
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

class ExamAnalyzer:
    """Class to handle exam data analysis and visualization"""
    
    def __init__(self, data_path=None, df=None):
        """
        Initialize analyzer with data
        
        Parameters:
        - data_path: Path to CSV file
        - df: DataFrame with exam data
        """
        if df is not None:
            self.df = df
        elif data_path:
            self.df = pd.read_csv(data_path)
        else:
            raise ValueError("Either data_path or df must be provided")
        
        # Ensure Grade column exists
        if 'Grade' not in self.df.columns:
            self.df = self._add_grade_column(self.df)
    
    def _add_grade_column(self, df):
        """Add grade column based on score"""
        def score_to_grade(score):
            if score >= 90:
                return 'A'
            elif score >= 80:
                return 'B'
            elif score >= 70:
                return 'C'
            elif score >= 60:
                return 'D'
            else:
                return 'F'
        
        df['Grade'] = df['Score'].apply(score_to_grade)
        return df
    
    def get_summary_stats(self):
        """Get basic summary statistics"""
        stats = {
            'total_records': len(self.df),
            'unique_students': self.df['StudentID'].nunique(),
            'unique_classes': self.df['Class'].nunique(),
            'unique_subjects': self.df['Subject'].nunique(),
            'average_score': self.df['Score'].mean(),
            'median_score': self.df['Score'].median(),
            'min_score': self.df['Score'].min(),
            'max_score': self.df['Score'].max(),
            'std_score': self.df['Score'].std()
        }
        return stats
    
    def get_student_scores_table(self, top_n=None):
        """
        Get formatted student scores table
        
        Parameters:
        - top_n: Number of top records to return
        
        Returns:
        - DataFrame with student scores
        """
        table_df = self.df.copy()
        
        # Add average score per student
        avg_scores = table_df.groupby(['StudentID', 'Name', 'Class'])['Score'].mean().reset_index()
        avg_scores.columns = ['StudentID', 'Name', 'Class', 'Average_Score']
        
        # Merge with original data
        table_df = table_df.merge(avg_scores, on=['StudentID', 'Name', 'Class'])
        
        # Sort by average score descending
        table_df = table_df.sort_values('Average_Score', ascending=False)
        
        if top_n:
            table_df = table_df.head(top_n)
        
        return table_df
    
    def get_subject_averages(self):
        """Get average scores per subject"""
        subject_avg = self.df.groupby('Subject').agg({
            'Score': ['mean', 'count', 'std'],
            'StudentID': 'nunique'
        }).round(2)
        
        # Flatten column names
        subject_avg.columns = ['Average_Score', 'Total_Exams', 'Score_StdDev', 'Unique_Students']
        subject_avg = subject_avg.reset_index()
        subject_avg = subject_avg.sort_values('Average_Score', ascending=False)
        
        return subject_avg
    
    def get_class_performance(self):
        """Get performance analysis by class"""
        class_performance = self.df.groupby('Class').agg({
            'Score': ['mean', 'count', 'std', 'min', 'max'],
            'StudentID': 'nunique'
        }).round(2)
        
        # Flatten column names
        class_performance.columns = ['Average_Score', 'Total_Exams', 'Score_StdDev', 'Min_Score', 'Max_Score', 'Unique_Students']
        class_performance = class_performance.reset_index()
        class_performance = class_performance.sort_values('Average_Score', ascending=False)
        
        return class_performance
    
    def get_grade_distribution(self):
        """Get grade distribution"""
        grade_dist = self.df['Grade'].value_counts().sort_index()
        grade_percentages = (grade_dist / len(self.df) * 100).round(2)
        
        grade_df = pd.DataFrame({
            'Grade': grade_dist.index,
            'Count': grade_dist.values,
            'Percentage': grade_percentages.values
        })
        
        return grade_df
    
    def get_top_performers(self, top_n=10):
        """Get top performing students"""
        student_avg = self.df.groupby(['StudentID', 'Name', 'Class'])['Score'].mean().reset_index()
        student_avg.columns = ['StudentID', 'Name', 'Class', 'Average_Score']
        student_avg = student_avg.sort_values('Average_Score', ascending=False).head(top_n)
        student_avg['Average_Score'] = student_avg['Average_Score'].round(2)
        
        return student_avg
    
    def create_subject_average_chart(self, chart_type='bar'):
        """Create bar chart for average scores per subject"""
        subject_avg = self.get_subject_averages()
        
        if chart_type == 'bar':
            fig = px.bar(
                subject_avg, 
                x='Subject', 
                y='Average_Score',
                title='Average Score by Subject',
                labels={'Average_Score': 'Average Score', 'Subject': 'Subject'},
                color='Average_Score',
                color_continuous_scale='viridis'
            )
            fig.update_layout(xaxis_tickangle=-45, height=500)
        
        elif chart_type == 'horizontal':
            fig = px.bar(
                subject_avg, 
                x='Average_Score', 
                y='Subject',
                orientation='h',
                title='Average Score by Subject',
                labels={'Average_Score': 'Average Score', 'Subject': 'Subject'},
                color='Average_Score',
                color_continuous_scale='viridis'
            )
            fig.update_layout(height=500)
        
        return fig
    
    def create_grade_distribution_pie(self):
        """Create pie chart for grade distribution"""
        grade_dist = self.get_grade_distribution()
        
        fig = px.pie(
            grade_dist,
            values='Count',
            names='Grade',
            title='Grade Distribution',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(height=500)
        
        return fig
    
    def create_class_performance_chart(self):
        """Create class performance comparison chart"""
        class_perf = self.get_class_performance()
        
        fig = px.bar(
            class_perf,
            x='Class',
            y='Average_Score',
            title='Average Score by Class',
            labels={'Average_Score': 'Average Score', 'Class': 'Class'},
            color='Average_Score',
            color_continuous_scale='blues'
        )
        
        fig.update_layout(height=400)
        return fig
    
    def create_score_distribution_histogram(self):
        """Create histogram of score distribution"""
        fig = px.histogram(
            self.df,
            x='Score',
            nbins=20,
            title='Score Distribution',
            labels={'Score': 'Score', 'count': 'Number of Students'},
            color_discrete_sequence=['skyblue']
        )
        
        # Add mean line
        mean_score = self.df['Score'].mean()
        fig.add_vline(x=mean_score, line_dash="dash", line_color="red", 
                     annotation_text=f"Mean: {mean_score:.1f}")
        
        fig.update_layout(height=400)
        return fig
    
    def create_subject_class_heatmap(self):
        """Create heatmap showing average scores by subject and class"""
        pivot_data = self.df.pivot_table(
            values='Score', 
            index='Subject', 
            columns='Class', 
            aggfunc='mean'
        ).round(2)
        
        fig = px.imshow(
            pivot_data,
            title='Average Scores: Subject vs Class Heatmap',
            labels=dict(x="Class", y="Subject", color="Average Score"),
            color_continuous_scale='RdYlBu_r'
        )
        
        fig.update_layout(height=500)
        return fig
    
    def create_box_plot_by_subject(self):
        """Create box plot showing score distribution by subject"""
        fig = px.box(
            self.df,
            x='Subject',
            y='Score',
            title='Score Distribution by Subject',
            labels={'Score': 'Score', 'Subject': 'Subject'}
        )
        
        fig.update_layout(xaxis_tickangle=-45, height=500)
        return fig

def load_and_analyze(data_path):
    """Convenience function to load data and create analyzer"""
    analyzer = ExamAnalyzer(data_path=data_path)
    return analyzer
