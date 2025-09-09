# School Exam Results Dashboard

This project is a **Data Science and Visualization Dashboard** for analyzing student exam performance across subjects and classes. It generates synthetic student exam data, performs exploratory data analysis, and delivers interactive visualizations in a Streamlit dashboard.

## Features
- 📋 Student Scores Table - View detailed exam results of each student.
- 📊 Average Score Analysis - Compare average scores per subject across all students.
- 🥧 Grade Distribution – Visualize performance through a pie chart.
- 📈 Interactive Dashboard – Filter results by class or subject and explore data dynamically.
- 📓 Jupyter Notebook Analysis – Additional exploratory data analysis (EDA) for deeper insights.

## Installation

** Clone the repository and install dependencies:**

```bash
git clone https://github.com/Gyan-max/School-Exam-Result-Dashboard-DS_Project-.git
cd School-Exam-Result-Dashboard-DS_Project-
pip install -r requirements.txt
```

Or install dependencies manually:

```bash
pip install pandas matplotlib seaborn plotly streamlit jupyter
```

##  Data Format
The dataset is a **CSV** format with the following structure:

| Student ID | Name       | Class | Subject | Score |Grade |
|------------|------------|-------|---------|-------|------|
| 1          | Alice      | 10A   | Math    | 85     | A    |
| 2          | Bob        | 10B   | Science | 78     | B    |
| ...        | ...        | ...   | ...     || ...        | ...        | ...   | ...     | ...   | ...  |   
| 100        | Charlie    | 10A   | English | 92     | A    |
| 101        | David      | 10C   | Math    | 67     | C    |
| ...        | ...        | ...   | ...     | ...   | ...  |
```

- **Student ID**: Unique identifier for each student.
- **Name**: Student's name.
- **Class**: Class or grade level of the student.
- **Subject**: Subject of the exam (e.g., Math, Science, English).
- **Score**: Score obtained in the exam (0-100).
- **Grade**: Letter grade based on the score (A, B, C, D, F).
```

## Project Workflow

**Step 1: Generate Data**

Synthetic Student exam data is generated for analysis.

```bash
python src/data_generator.py
```

This creates a CSV file:
```data/exa,_data.csv```

**Step 2: Data Analysis**

Run the analusis script to explore trends programmatically.

```bash
python src/data_analysis.py
```

This script calculates:
- Average scores per subject
- Grade distributions
- Class-level summary statistics

**Step 3: Run Interactive Dashboard**

To launch the dashboard, with Streamlit:

```bash
streamlit run src/dashboard.py
```

The dashboard provides:

- Student Score Table
- Subject-wise average scores (bar chart)
- Grade distribution (pie chart)
- Interactive Filters

**Step 4: Jupyter Notebook EDA**

FOr a detailed exploratory data analysis:

```bash
jupyter notebook notebooks/exam_analysis.ipynb
```
This notebook gives visualizations, insights, and potential recommendations based on the performance data.

## Project Folder Structure

```
DS-project3/
├── data/                   # Generated datasets
│   └── exam_data.csv       # Student exam dataset
├── src/                    # Source code 
│   |__  assets/            # Images and other assets
│   ├── data_generator.py   # Generate synthetic exam data
│   ├── data_analysis.py    # Perform analysis on dataset
│   └── dashboard.py        # Streamlit dashboard app
├── notebooks/              # Exploratory analysis notebooks
│   └── exam_analysis.ipynb
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```


## Dashboard Screenshots
**1. Subject vs Class Performance Heatmap**
![Heatmap](src/assets/heatmap.png)

**2. Top Performers & Class Comparison**
![Top Performers](src/assets/top-performer.png)

**3. Dashboard Key Metrics & Scores Table**
![Dashboard](src/assets/dashboard.png)

**4. Grade Distribution Pie Chart**
![Grade Distribution](src/assets/piechart.png)

## Future Improvements

- Add student performance prediction
- Incorporate attendance/demographic data
- Export reports as PDF/Excel
- Enable authentication and role-based dashboards

## Requirements

- Python 3.8+
- pandas, matplotlib, seaborn, plotly, streamlit, jupyter

## License

Open-source for educational and research use.

