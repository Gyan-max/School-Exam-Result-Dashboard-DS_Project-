# School Exam Results Dashboard

Data science project analyzing student exam performance across subjects and classes.

## Quick Start

1. **Install dependencies**
   ```bash
   pip install pandas matplotlib seaborn plotly streamlit jupyter
   ```

2. **Generate data**
   ```bash
   python src/data_generator.py
   ```

3. **Run dashboard**
   ```bash
   streamlit run src/dashboard.py
   ```

## Data Format
- **StudentID, Name, Class, Subject, Score**

## Output
- 📋 Student scores table
- 📊 Average score per subject (bar chart)
- 🥧 Grade distribution (pie chart)
- 📈 Interactive dashboard

## Structure
```
DS-project3/
├── data/
│   └── exam_data.csv
├── src/
│   ├── data_generator.py
│   ├── data_analysis.py
│   └── dashboard.py
├── notebooks/
│   └── exam_analysis.ipynb
└── requirements.txt
```
