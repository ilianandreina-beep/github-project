# Vehicles Dashboard

Interactive dashboard for vehicle sales analysis using Streamlit and Plotly Express.

## Project Description

This project is an interactive web application for exploring a dataset of used vehicles in the United States.

The application allows users to explore vehicle data through interactive visualizations and identify relationships between vehicle mileage and price.

The project also includes exploratory data analysis (EDA), data cleaning, and treatment of missing values.

## Live Application

The dashboard is deployed on Render and can be accessed here:

https://vehicles-dashboard-5wlc.onrender.com

## Features

- Interactive histogram showing the distribution of vehicle mileage.
- Interactive scatter plot showing the relationship between mileage and price.
- Interactive buttons to generate visualizations.
- Data visualization using Plotly Express.
- Interactive web interface built with Streamlit.

## Technologies

- Python
- Pandas
- Streamlit
- Plotly Express
- Jupyter Notebook

## Dataset

The project uses the `vehicles_us.csv` dataset containing information about used vehicles, including:

- Price
- Model year
- Model
- Condition
- Cylinders
- Fuel
- Odometer
- Transmission
- Type
- Paint color
- 4WD
- Date posted
- Days listed

## Data Analysis and Cleaning

The exploratory data analysis includes:

- Inspection of the dataset structure and data types.
- Analysis of missing values.
- Treatment of missing model years using the median by vehicle model.
- Treatment of missing cylinder values using the median by vehicle model.
- Treatment of missing odometer values.
- Treatment of missing paint colors using the most frequent value by vehicle model.
- Treatment of missing 4WD values.
- Conversion of date and numerical columns to appropriate data types.

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/ilianandreina-beep/vehicles-dashboard.git
