# Gold_Price-Prediction

Project Summary
This project is an end-to-end machine learning system designed to predict the price of gold. It analyzes historical data of various financial market indicators to train a model, which is then used to make predictions. The entire process, from data analysis to displaying the final prediction, is wrapped in a user-friendly web application built with Streamlit.

Here are the key components:

The Data (gld_price_data.csv): The project uses a dataset containing daily prices of several financial assets. The goal is to predict the GLD (gold) price based on other features like SPX (S&P 500 index), USO (United States Oil Fund), SLV (silver price), and the EUR/USD exchange rate.
The Analysis (gold_price.ipynb): This Jupyter Notebook is where the core data analysis and model development take place. It involves:

Data Exploration: Loading the dataset and examining it for missing values and correlations between different features.
Model Training: A Random Forest Regressor is chosen for this task. This is a powerful model that can capture complex, non-linear relationships in the data.
Model Evaluation: The model's performance is measured using the R-squared score, which indicates how well the model's predictions approximate the real gold prices.
The Application (app.py): This script creates an interactive web application that brings the project to life. It allows a user to:

View a preview of the dataset.
See statistical descriptions and check for missing values.
Visualize the correlations between different assets with a heatmap.
The app automatically trains the Random Forest model on the data and displays the R-squared score along with a scatter plot comparing the actual vs. predicted gold prices.

Project Flowchart
This flowchart visualizes the two main parts of the project: the initial model building and the final web application workflow.

1. Model Training & Analysis (gold_price.ipynb)
This is the development phase where the predictive model is created and evaluated.

Flow:

Start 🎬

Load Dataset: The process begins by loading the gld_price_data.csv file.
Data Exploration: The notebook checks for missing values and calculates the correlation between all the financial assets to understand their relationships.
Feature Selection: The data is split into features (X), which are the input variables (SPX, USO, SLV, etc.), and the target (y), which is the GLD price to be predicted.
Split Data: The dataset is divided into a training set (to build the model) and a testing set (to evaluate it).
Train the Model: A Random Forest Regressor is trained on the training data.
Evaluate Performance: The model's accuracy is tested by making predictions on the test data and calculating the R-squared score.
End of Analysis 🏆

2. Web Application Workflow (app.py)
This is the deployment phase where the entire analysis is presented in an interactive Streamlit application.

Flow:

Start App 🚀

Load Data: The application loads the gld_price_data.csv file.
Display Data Insights: The user is presented with a data preview, statistical summaries, and a correlation heatmap.
Train the Model: The app automatically trains the Random Forest Regressor model on the dataset.
Make Predictions: The trained model makes predictions on the test portion of the data.
Display Results: The application shows the R-squared score to the user and displays a scatter plot visualizing the Actual vs. Predicted gold prices.

End 🎉
