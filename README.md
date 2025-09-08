# School Exam Results Dashboard

## Project Overview
A comprehensive data science project that analyzes and visualizes school exam results across different subjects and classes. This dashboard provides insights into student performance, subject-wise analysis, and grade distributions.


## Project Structure
```
DS-project3/
├── data/
│   └── exam_data.csv          # Sample exam data
├── src/
│   ├── data_generator.py      # Generate sample data
│   ├── data_analysis.py       # Core analysis functions
│   └── dashboard.py           # Streamlit dashboard
├── notebooks/
│   └── exam_analysis.ipynb    # Jupyter notebook for exploration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Setup Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate sample data:
   ```bash
   python src/data_generator.py
   ```

3. Run the dashboard:
   ```bash
   streamlit run src/dashboard.py
   ```

4. Or explore the analysis in Jupyter:
   ```bash
   jupyter notebook notebooks/exam_analysis.ipynb
   ```

## Data Schema
- **StudentID**: Unique identifier for each student
- **Name**: Student name
- **Class**: Class/Grade level
- **Subject**: Subject name
- **Score**: Exam score (0-100)

## Analysis Components
1. **Descriptive Statistics**: Summary statistics for scores
2. **Subject Performance**: Average scores by subject
3. **Class Performance**: Performance comparison across classes
4. **Grade Distribution**: A, B, C, D, F grade breakdown
5. **Top Performers**: Highest scoring students
6. **Subject Difficulty**: Analysis of subject difficulty based on scores

## Visualizations
- Interactive tables with sorting and filtering
- Bar charts for average scores
- Pie charts for grade distributions
- Box plots for score distributions
- Heatmaps for class-subject performance matrix
# School-Exam-Result-Dashboard-DS_Project-
