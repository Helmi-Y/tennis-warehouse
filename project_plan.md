# Tennis Analytics Data Warehouse

## Project Overview

Build an end-to-end data engineering project that ingests tennis data, stores it in a Snowflake data warehouse, transforms it using dbt, and visualizes insights through Power BI.

### Goal

Demonstrate practical experience with:

- Python
- SQL
- Snowflake
- Data Warehousing
- ETL Pipelines
- dbt
- Power BI
- Data Modeling
- Git/GitHub

---

# Architecture

```text
Tennis Data Source (CSV/API)
            ↓
       Python ETL
            ↓
         Snowflake
            ↓
            dbt
            ↓
         Power BI
            ↓
      Analytics Dashboard
```

---

# Tech Stack

| Layer | Technology |
|---------|------------|
| Programming | Python |
| Data Warehouse | Snowflake |
| Data Transformation | dbt |
| Analytics | Power BI |
| Version Control | Git/GitHub |
| Data Processing | Pandas |
| SQL | Snowflake SQL |

---

# Project Structure

```text
tennis-data-warehouse/

├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── notebooks/
│   └── exploratory_analysis.ipynb
│
├── sql/
│
├── dbt/
│
├── dashboards/
│
├── docs/
│
├── README.md
│
└── requirements.txt
```

---

# Data Sources

## Option 1 (Recommended Initially)

Historical ATP datasets from public sources.

Data includes:

- Players
- Rankings
- Match Results
- Tournament Information
- Surface Types

## Option 2 (Future Enhancement)

Live Tennis APIs

Examples:

- ATP Rankings API
- Match Results API
- Tournament Data API

This would allow automated daily updates.

---

# Data Warehouse Design

## Star Schema

### Fact Table

#### fact_matches

```sql
match_id
date_key
winner_id
loser_id
tournament_id
surface_id
winner_sets
loser_sets
```

---

### Dimension Tables

#### dim_players

```sql
player_id
player_name
country
birth_date
hand
```

#### dim_tournaments

```sql
tournament_id
tournament_name
category
location
```

#### dim_surface

```sql
surface_id
surface_name
```

#### dim_date

```sql
date_key
year
month
quarter
week
day
```

---

# ETL Pipeline

## Extract

Extract data from:

- CSV files
- APIs (future enhancement)

Python Scripts:

```python
extract_players()
extract_rankings()
extract_matches()
```

---

## Transform

Perform:

- Data cleaning
- Remove duplicates
- Handle missing values
- Convert data types
- Create derived columns

Examples:

```python
player_age
ranking_change
season
surface_category
```

---

## Load

Load transformed data into Snowflake.

Tables:

```text
raw_players
raw_rankings
raw_matches
```

---

# dbt Layer

## Staging Models

```text
stg_players
stg_rankings
stg_matches
```

Purpose:

- Standardize naming
- Clean fields
- Basic transformations

---

## Mart Models

### player_performance

Metrics:

- Win percentage
- Matches played
- Surface performance

### ranking_history

Metrics:

- Ranking trends
- Ranking improvements
- ATP points history

### tournament_performance

Metrics:

- Tournament wins
- Deep tournament runs
- Surface-specific performance

---

## dbt Tests

Add:

```yaml
not_null
unique
relationships
accepted_values
```

Examples:

- Player IDs must be unique
- Match IDs must be unique
- Foreign keys must exist

---

# Analytics Dashboard

## Dashboard 1: Player Overview

KPIs:

- Current Ranking
- Total Wins
- Win Percentage
- ATP Points

Visualizations:

- Ranking Trend
- Win/Loss Record
- Surface Performance

---

## Dashboard 2: Ranking Analysis

Visualizations:

- Ranking Over Time
- ATP Points Over Time
- Top Movers

Questions Answered:

- Who improved the most?
- Who has been most consistent?

---

## Dashboard 3: Match Analytics

Visualizations:

- Wins by Surface
- Wins by Tournament
- Match Distribution

Questions Answered:

- Which surface produces the best results?
- Which tournaments are strongest?

---

## Dashboard 4: Head-to-Head Analysis

Visualizations:

- Head-to-Head Record
- Win Percentages
- Match History Timeline

Questions Answered:

- Which opponents cause the most trouble?
- Who dominates specific matchups?

---

# Development Timeline

## Week 1

### Objective

Create foundation.

Tasks:

- Create GitHub repository
- Download tennis datasets
- Create Python project structure
- Load data into Pandas
- Perform exploratory analysis
- Commit initial code

Deliverable:

✅ Working repository with data ingestion

---

## Week 2

### Objective

Build Snowflake warehouse.

Tasks:

- Create Snowflake account
- Design schema
- Create dimension tables
- Create fact table
- Load data into Snowflake

Deliverable:

✅ Data warehouse operational

---

## Week 3

### Objective

Implement dbt.

Tasks:

- Install dbt
- Create staging models
- Create marts
- Add tests
- Generate documentation

Deliverable:

✅ Production-style transformation layer

---

## Week 4

### Objective

Build Power BI dashboards.

Tasks:

- Connect Power BI to Snowflake
- Create dashboards
- Create KPIs
- Create visualizations

Deliverable:

✅ End-to-end analytics solution

---

# Resume Bullet

Designed and implemented an end-to-end tennis analytics data warehouse using Python, Snowflake, dbt, SQL, and Power BI, building automated ETL pipelines and dimensional data models to analyze ATP rankings, player performance, and tournament outcomes.

---

# Future Enhancements

## Automation

- Airflow orchestration
- Scheduled pipeline runs
- Incremental data loads

## Cloud

- AWS S3
- Snowpipe
- Containerized ETL

## Advanced Analytics

- Match outcome prediction
- Elo ratings
- Player performance forecasting

## DevOps

- GitHub Actions
- CI/CD pipelines
- Automated testing
