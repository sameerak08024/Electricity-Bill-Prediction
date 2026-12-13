## ⚡ Electricity Bill Prediction | Machine Learning & Streamlit

## 1. Project Title

**Electricity Bill Prediction – Predicting Household Energy Consumption Using Machine Learning**

An end-to-end Machine Learning project designed to predict household electricity consumption and estimated electricity bills based on household characteristics, appliance usage, weather conditions, and seasonal patterns.

## 2. Purpose

The Electricity Bill Prediction project uses machine learning to estimate household electricity consumption and monthly electricity bills based on multiple household and environmental factors.

The project uses a dataset containing approximately **90,000 household records** and applies **Ridge Regression** to predict electricity consumption.

The trained model is integrated into an interactive Streamlit application, allowing users to enter household details, retrieve weather information, and generate electricity consumption and bill estimates.

## 3. Tech Stack

The project was developed using the following technologies:

- **Python:** Main programming language for data analysis and model development.
- **Pandas & NumPy:** Used for data manipulation, preprocessing, and numerical computations.
- **Scikit-learn:** Used for machine learning model development and evaluation.
- **Ridge Regression:** Predictive modelling algorithm.
- **Matplotlib & Seaborn:** Used for exploratory data analysis and visualization.
- **Streamlit:** Framework for developing the interactive web application.
- **OpenWeather API:** Used to retrieve city-based temperature information.
- **Pickle:** Used to save and load the trained machine learning model.
- **Jupyter Notebook & VS Code:** Used for model development and application implementation.

## 4. Data Source

**Source:** Household Energy Consumption Dataset from Kaggle

The dataset contains approximately 90,000 household records with information related to electricity consumption and household characteristics.

Key variables include:

- Household size.
- Previous electricity bill.
- Appliance usage hours.
- Average temperature.
- Air conditioning availability.
- Peak-hour electricity consumption.
- Month and seasonal information.
- Electricity unit cost.

The dataset provides the information required to explore household energy consumption patterns and develop a predictive model.

## 5. Highlights

### Business Problem

Household electricity consumption varies depending on several factors, including the number of occupants, appliance usage, weather conditions, and seasonal changes.

Estimating electricity consumption and monthly bills can be challenging without considering these variables.

This project addresses questions such as:

- How do household size and appliance usage influence electricity consumption?
- Does temperature affect household energy requirements?
- How does peak-hour usage contribute to electricity consumption?
- How do seasonal changes influence energy usage?
- Can machine learning provide reliable estimates of electricity consumption and monthly bills?

### Goal of the Application

To develop an interactive prediction system that:

- Estimates household electricity consumption in kWh.
- Predicts estimated monthly electricity bills.
- Considers household and environmental factors.
- Incorporates location-based weather information.
- Provides visual insights and electricity-saving suggestions.

### Walkthrough of Key Features

**1. Household Information Input**

Users can enter household-related information, including household size, previous electricity bill, and air conditioning availability.

**2. Appliance Usage Analysis**

Considers appliance operating hours to estimate electricity consumption based on household usage patterns.

**3. Location-Based Weather Integration**

Integrates the OpenWeather API to retrieve temperature information based on the selected city, incorporating weather conditions into the prediction process.

**4. Seasonal and Peak-Hour Factors**

Considers monthly and seasonal variations, along with peak-hour electricity usage between 6 PM and 10 PM.

**5. Electricity Consumption Prediction**

Uses the trained Ridge Regression model to estimate household electricity consumption in kWh based on the submitted inputs.

**6. Estimated Electricity Bill**

Provides an estimated monthly electricity bill using predicted consumption and applicable electricity unit costs.

**7. Interactive Visualizations and Suggestions**

Displays prediction results through visualizations and provides electricity-saving suggestions to help users understand their consumption patterns.

### Model Development & Evaluation

**Algorithm: Ridge Regression**

Ridge Regression was selected for predicting household electricity consumption. It applies L2 regularization to control model complexity and reduce the impact of large coefficients.

**Model Performance:**

| Evaluation Metric | Result |
|---|---:|
| Algorithm | Ridge Regression |
| Dataset Size | ~90,000 records |
| Mean Absolute Error (MAE) | 0.62 kWh |

The model achieved an MAE of **0.62 kWh**, representing the average absolute difference between actual and predicted electricity consumption.

### Business Impact & Insights

- **Consumption Prediction:** Helps estimate household electricity requirements using multiple input variables.
- **Usage Analysis:** Explores the influence of household size and appliance usage on electricity consumption.
- **Weather-Based Analysis:** Incorporates temperature variations into energy consumption predictions.
- **Bill Estimation:** Provides estimated monthly electricity bills based on predicted consumption and unit costs.
- **Energy Awareness:** Offers consumption insights and electricity-saving suggestions to encourage informed energy usage.

## 6. Application Deployment

The trained Ridge Regression model was saved using Pickle and integrated into a Streamlit application.

The application is deployed online and can be accessed through the following link:

**Live Application:** https://electricity-bill-predictor.streamlit.app/

## 7. Project Files

The GitHub repository includes:

- `Electricity Bill Prediction.ipynb` – Model development and analysis.
- `app.py` – Streamlit application.
- `electricity_bill_model.pkl` – Trained machine learning model.
- `household_energy_consumption.csv` – Dataset.
- `requirements.txt` – Project dependencies.

## 8. Future Improvements

- Experiment with additional regression algorithms.
- Improve model performance through hyperparameter tuning.
- Incorporate historical electricity consumption patterns.
- Enhance interactive visualizations and consumption comparisons.
- Explore time-series forecasting for future energy demand estimation.

---
**Project Links:** [GitHub Repository](https://github.com/sameerak08024/Electricity-Bill-Prediction) | [Live Application](https://electricity-bill-predictor.streamlit.app/)
