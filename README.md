Data-Driven Nutritional Product Intelligence
Web Scraping + Database + Machine Learning + Dashboard
## Project Overview

This project implements a complete end-to-end data science pipeline:

Web scraping nutritional data from Open Food Facts API

Storing data in PostgreSQL

Performing exploratory data analysis

Building a Power BI interactive dashboard

Engineering predictive features

Training multi-class machine learning models to predict NutriScore

Total Products Analyzed: 5,417

## Technologies Used

Python

Requests

Pandas

PostgreSQL

SQLAlchemy

Power BI

Scikit-learn

Joblib

## Dashboard Insights

Key findings:

80% of products fall under NutriScore D and E

Only 19.9% are classified as healthy (A & B)

Energy and sugar levels increase as NutriScore worsens

Poor nutrition quality strongly correlates with higher energy density

## Dashboard Preview:

To open interactive version:
Download the .pbix file from /dashboard and open using Power BI Desktop.

## Machine Learning Modelling

Problem Type: Multi-class Classification

Models Evaluated:

Model	Accuracy
Logistic Regression	0.572
SVM	                0.621
KNN	                0.743
Gradient Boosting  	0.790
Random Forest  	    0.815


## Best Model: Random Forest
Saved as reusable pipeline using Joblib.
Key Skills Demonstrated

API Data Extraction

Database Integration

Feature Engineering

Handling Class Imbalance

Pipeline Construction

Model Evaluation

Business Insight Generation

## Future Improvements

Hyperparameter tuning

Deployment as web app

API integration

Real-time scoring system

## Author

Vidya Sandeep Nakade