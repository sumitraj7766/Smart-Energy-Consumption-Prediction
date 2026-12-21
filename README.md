# Smart Energy Consumption Prediction

A Machine Learning project that predicts building energy consumption (kWh) using environmental, occupancy, and building-related features.

## Overview

Energy consumption prediction can help understand how different factors influence electricity usage. This project uses machine learning algorithms to estimate building energy consumption based on features such as temperature, humidity, occupancy, HVAC usage, lighting usage, and renewable energy.

The project also includes an interactive **Streamlit web application** where users can enter building conditions and receive an energy consumption prediction.

## Objectives

- Analyze building energy consumption data.
- Explore relationships between input features and energy consumption.
- Perform data cleaning and feature engineering.
- Train and compare multiple machine learning models.
- Tune the Random Forest model.
- Build an interactive web application for predictions.

## Dataset

**Source:** [Energy Consumption Prediction Dataset – Kaggle](https://www.kaggle.com/datasets/mrsimple07/energy-consumption-prediction)

The dataset includes the following features:

| Feature | Description |
|---|---|
| Timestamp | Date and time |
| Temperature | Environmental temperature |
| Humidity | Humidity level |
| SquareFootage | Building area |
| Occupancy | Number of occupants |
| HVACUsage | HVAC usage indicator |
| LightingUsage | Lighting usage indicator |
| RenewableEnergy | Renewable energy information |
| DayOfWeek | Day of the week |
| Holiday | Holiday indicator |
| EnergyConsumption | Target variable (kWh) |

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Google Colab

## Machine Learning Workflow

1. Data loading and exploration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering
5. Feature correlation analysis
6. Train-test splitting
7. Model training and comparison
8. Random Forest hyperparameter tuning
9. Model evaluation
10. Model serialization using Joblib
11. Streamlit web application development

## Models Implemented

- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

The Random Forest model was tuned using `RandomizedSearchCV` with time-series cross-validation.

## Model Performance

The tuned Random Forest model achieved the following results on the test dataset:

| Evaluation Metric | Result |
|---|---:|
| MAE | 4.20 kWh |
| RMSE | 5.15 kWh |
| R² Score | 0.568 |

**Note:** These results are based on the selected dataset and test split. Performance on real-world building energy data may differ.

## Project Structure

```text
Smart-Energy-Consumption-Prediction/
│
├── app.py
├── energy_consumption_model (1).pkl
├── training_profile.json
├── feature_importance.csv
├── model_comparison.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/sumitraj7766/Smart-Energy-Consumption-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Smart-Energy-Consumption-Prediction
```

### 3. Create a virtual environment (optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## Web Application

The Streamlit application allows users to:

- Enter building and environmental information.
- Select occupancy and usage conditions.
- Generate energy consumption predictions.
- View predicted energy consumption in kWh.

**Live Demo:** [Add your Streamlit deployment URL here.](https://sumitraj7766-smart-energy-consumption-prediction-app-mkegdo.streamlit.app/)

## Limitations

- The model's performance depends on the dataset quality and distribution.
- The dataset may not represent all real-world building conditions.
- Predictions should be treated as estimates, not exact electricity measurements.
- Further validation on real-world energy consumption data is required.

## Future Improvements

- Test the model using real-world building energy datasets.
- Improve prediction accuracy through additional feature engineering.
- Add interactive data visualizations.
- Develop energy usage forecasting over time.
- Integrate IoT sensors for real-time energy monitoring.
- Explore deployment and integration with smart building systems.

## Author

**Sumit Kumar**

B.Tech – Electrical and Electronics Engineering

- GitHub: [@sumitraj7766](https://github.com/sumitraj7766)
- Portfolio: [sumitraj7766.github.io/portfolio](https://sumitraj7766.github.io/portfolio)

---

If you find this project useful, consider giving the repository a ⭐.
