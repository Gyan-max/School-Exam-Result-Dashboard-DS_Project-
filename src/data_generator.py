"""
Data Generator for School Exam Results
Generates realistic exam data with the schema: StudentID, Name, Class, Subject, Score
"""

import pandas as pd
import numpy as np
import random
from pathlib import Path

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_exam_data(num_students=200, num_classes=5, subjects=None):
    """
    Generate realistic exam data for school dashboard
    
    Parameters:
    - num_students: Number of unique students
    - num_classes: Number of classes (grades)
    - subjects: List of subjects, default provided
    
    Returns:
    - DataFrame with exam results
    """
    
    if subjects is None:
        subjects = ['Mathematics', 'English', 'Science', 'History', 'Geography', 'Physics', 'Chemistry', 'Biology']
    
    # Generate student names
    first_names = ['Emma', 'Liam', 'Olivia', 'Noah', 'Ava', 'Ethan', 'Sophia', 'Mason', 'Isabella', 'William',
                   'Mia', 'James', 'Charlotte', 'Benjamin', 'Amelia', 'Lucas', 'Harper', 'Henry', 'Evelyn', 'Alexander',
                   'Abigail', 'Michael', 'Emily', 'Daniel', 'Elizabeth', 'Jacob', 'Mila', 'Logan', 'Ella', 'Jackson',
                   'Avery', 'Sebastian', 'Sofia', 'Jack', 'Camila', 'Aiden', 'Aria', 'Owen', 'Scarlett', 'Samuel',
                   'Victoria', 'Matthew', 'Madison', 'Joseph', 'Luna', 'Levi', 'Grace', 'Mateo', 'Chloe', 'David']
    
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
                  'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
                  'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson']
    
    # Generate students
    students = []
    for i in range(num_students):
        student_id = f"STU{i+1:04d}"
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        class_level = f"Class {random.randint(6, 6+num_classes-1)}"  # Classes 6-10
        students.append({'StudentID': student_id, 'Name': name, 'Class': class_level})
    
    # Generate exam records
    exam_data = []
    
    for student in students:
        # Each student has scores for 4-6 subjects (random selection)
        student_subjects = random.sample(subjects, random.randint(4, min(6, len(subjects))))
        
        # Generate base performance level for student (some students are generally better)
        base_performance = np.random.normal(75, 15)  # Mean 75, std 15
        base_performance = max(30, min(95, base_performance))  # Clamp between 30-95
        
        for subject in student_subjects:
            # Subject-specific difficulty adjustment
            subject_difficulty = {
                'Mathematics': -5,  # Slightly harder
                'Physics': -8,      # Harder
                'Chemistry': -6,    # Harder
                'English': 3,       # Easier
                'History': 0,       # Average
                'Geography': 2,     # Slightly easier
                'Science': -2,      # Slightly harder
                'Biology': -3       # Slightly harder
            }
            
            # Generate score with some randomness
            score = base_performance + subject_difficulty.get(subject, 0) + np.random.normal(0, 10)
            
            # Ensure score is within valid range
            score = max(0, min(100, round(score)))
            
            exam_data.append({
                'StudentID': student['StudentID'],
                'Name': student['Name'],
                'Class': student['Class'],
                'Subject': subject,
                'Score': score
            })
    
    return pd.DataFrame(exam_data)

def add_grade_column(df):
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

if __name__ == "__main__":
    # Generate the data
    print("Generating exam data...")
    df = generate_exam_data(num_students=150, num_classes=5)
    
    # Add grades
    df = add_grade_column(df)
    
    # Create data directory if it doesn't exist
    data_dir = Path(__file__).parent.parent / 'data'
    data_dir.mkdir(exist_ok=True)
    
    # Save to CSV
    output_path = data_dir / 'exam_data.csv'
    df.to_csv(output_path, index=False)
    
    print(f"Generated {len(df)} exam records for {df['StudentID'].nunique()} students")
    print(f"Data saved to: {output_path}")
    
    # Display sample data
    print("\nSample data:")
    print(df.head(10))
    
    # Basic statistics
    print(f"\nData Summary:")
    print(f"Total records: {len(df)}")
    print(f"Unique students: {df['StudentID'].nunique()}")
    print(f"Classes: {', '.join(sorted(df['Class'].unique()))}")
    print(f"Subjects: {', '.join(sorted(df['Subject'].unique()))}")
    print(f"Score range: {df['Score'].min()} - {df['Score'].max()}")
    print(f"Average score: {df['Score'].mean():.2f}")
