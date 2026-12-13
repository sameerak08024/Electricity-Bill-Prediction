## ⚡ Electricity Bill Prediction | Machine Learning

An end-to-end Machine Learning project that predicts household electricity consumption and electricity bills based on household characteristics, appliance usage, weather conditions, and seasonal patterns.

The project uses Ridge Regression and integrates the trained model into an interactive Streamlit application to generate electricity consumption and bill estimates.

Live Demo: Electricity Bill Predictor

## Project Overview:

The objective is to develop a predictive system that helps estimate household electricity consumption using relevant household and environmental factors.

The model considers approximately 90,000 household records and uses multiple input features to generate predictions.

## Key Features:

Predicts household electricity consumption (kWh) and estimated electricity bills.

Considers household size, appliance usage, and previous electricity bills.

Incorporates temperature information using the OpenWeather API.

Accounts for seasonal variations and peak-hour consumption.

Provides an interactive Streamlit interface with visualizations and electricity-saving suggestions.

## Tech Stack:

Programming: Python

Data Analysis: Pandas, NumPy

Visualization: Matplotlib, Seaborn, Plotly

Machine Learning: Scikit-learn, Ridge Regression

Deployment: Streamlit

API Integration: OpenWeather API

Model Serialization: Pickle

## Methodology

Data Preprocessing: Cleaning and preparing household energy consumption data.

Exploratory Data Analysis: Identifying consumption patterns and relationships between variables.

Feature Engineering: Preparing household, appliance, weather, and seasonal features.

Model Development: Training a Ridge Regression model using Scikit-learn.

Model Evaluation: Assessing prediction performance using Mean Absolute Error (MAE).

Deployment: Integrating the trained model into a Streamlit web application.
