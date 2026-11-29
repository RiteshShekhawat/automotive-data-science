# Automotive Data Science Project

## Project
Vehicle Performance, Fuel Economy and Reliability Analysis

## Objective
Analyze public automotive data using Python to understand fuel-economy patterns and
reliability/safety-related reporting signals.

## Public Data Sources
- FuelEconomy.gov / U.S. EPA
- NHTSA Datasets and APIs
- NHTSA Vehicle Complaints
- NHTSA Vehicle Recalls
- NHTSA FARS (optional future extension)

## Planned Workflow
1. Data acquisition
2. Data profiling
3. Cleaning and standardization
4. Dataset integration
5. Feature engineering
6. Exploratory data analysis
7. Statistical analysis
8. Baseline modelling
9. Model evaluation
10. Documentation

## Planned Models
- Baseline mean/median predictor
- Linear Regression
- Random Forest Regressor
- Gradient Boosting / HistGradientBoosting

## Metrics
- MAE
- RMSE
- R²
- Cross-validation

## Important Interpretation Note
NHTSA complaint counts are reporting signals and must not be interpreted as direct
failure rates or proof of a safety defect without appropriate exposure data and further analysis.

## Structure
- `data/raw/` - original downloaded datasets
- `data/interim/` - intermediate cleaned data
- `data/processed/` - final analytical datasets
- `notebooks/` - Jupyter notebooks
- `src/` - reusable Python code
- `reports/` - report and figures
