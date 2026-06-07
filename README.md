NBA Salary Archetype Analysis

Overview

This project explores how NBA player archetypes and statistical performance relate to salary valuation across the league. Using NBA player statistics and salary data scraped from Basketball Reference, the project combines data engineering, machine learning clustering, SQL analysis, and business intelligence dashboards to identify player archetypes, analyze salary allocation trends, and evaluate player contract value.

The project uses K-Means clustering and Principal Component Analysis (PCA) to group players into statistical archetypes, then visualizes salary trends and player valuation through interactive Tableau dashboards.

---------------------------------------------------------------------------------------------------------------------
How to Run

* Clone the repository
* Install dependencies (requirements.txt)
* Run scraping scripts
* Run build dataset
* Run create database
* Launch jupyter notebook and run cells to visualize data
* Open Tableau Dashboards to gather insights on data


---------------------------------------------------------------------------------------------------------------------

Key Objectives

* Identify distinct NBA player archetypes using unsupervised machine learning
* Analyze how NBA organizations distribute salary across positions and archetypes
* Explore which player statistics correlate most strongly with salary
* Identify undervalued and overvalued player contracts
* Build an end-to-end analytics workflow using Python, SQL, and Tableau

---------------------------------------------------------------------------------------------------------------------

Technologies Used

Languages & Tools

* Python
* SQL
* SQLite
* Tableau Public
* Jupyter Notebook

Python Libraries

* pandas
* NumPy
* scikit-learn
* Plotly
* seaborn
* Matplotlib

---------------------------------------------------------------------------------------------------------------------

Project Workflow

1. Data Collection

NBA player statistics and salary data were scraped from Basketball Reference, including:

* Per-game statistics
* Advanced statistics
* NBA salary data

2. Data Cleaning & Feature Engineering

The raw datasets were cleaned, merged, and standardized using pandas. Additional analytical metrics were engineered, including:

* SalaryPerBPM
* SalaryPerWinShare
* SalaryPerPoint
* SalaryPerPRABS

3. Database Construction

Processed datasets were stored in a SQLite database for SQL-based analysis and querying.

4. Archetype Clustering

Players were segmented into archetypes using K-Means clustering based on advanced statistical profiles. Separate clustering models were created for:

* Guards
* Forwards
* Centers

5. PCA Visualization

Principal Component Analysis (PCA) was used to reduce multidimensional player statistics into two-dimensional visual representations for dashboard analysis.

6. Business Intelligence Dashboards

Interactive Tableau dashboards were developed to analyze:

* Player archetypes
* Salary allocation trends
* Statistical salary correlations

---------------------------------------------------------------------------------------------------------------------

Dashboard Overview:

Archetype Analysis Dashboard

* Guard archetype clustering
* Forward archetype clustering
* Center archetype clustering
* NBA-wide PCA visualization

Salary Analysis Dashboard

* Salary by archetype
* Salary by position
* Team payroll analysis

Statistical Correlation Dashboard

* Salary vs PTS
* Salary vs USG%
* Salary vs VORP
* Salary vs WS
* Salary vs BPM


---------------------------------------------------------------------------------------------------------------------
Project Structure


NBA-Salary-Archetype-Analysis/
│
├── data/
│   ├── raw/                 # Raw scraped NBA datasets
│   └── processed/           # Cleaned and engineered datasets
│
├── src/                     # Data scraping and preprocessing scripts
│
├── notebooks/               # Clustering, PCA, and exploratory analysis
│
├── sql/                     # SQL analysis queries
│
├── dashboard/               # Tableau workbook file
│
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── nba_stats.db             # SQLite database
      


---------------------------------------------------------------------------------------------------------------------

Interactive Tableau Public Dashboard:

https://public.tableau.com/app/profile/ayush.katwal/viz/NBAArchetypesandSalaryAnalysis/ArchetypeAnalysis

---------------------------------------------------------------------------------------------------------------------

Future Improvements

* Multi-season historical analysis
* Predictive salary modeling
* Team efficiency analysis
* Interactive filtering enhancements
* Automated ETL pipeline scheduling
