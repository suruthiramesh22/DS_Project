# Day 1: Data Integration and Preprocessing (ETL)

## 1. Introduction

This report details the Data Integration and Preprocessing (ETL) phase for the "Energy Consumption Forecasting and Demand-Side Management" project. The primary objective of this phase is to ingest raw energy consumption and related data, clean it, transform it into a suitable format for analysis, and load it into a star schema data model. This process ensures data quality and prepares the foundation for subsequent analytical tasks.

## 2. Data Source

The project utilizes a **synthetic master dataset** named `MasterEnergy_Utilities_Data.xlsx`. This dataset was generated to simulate realistic energy consumption patterns, demand fluctuations, weather conditions, energy generation mix, pricing, and customer demographics. It includes approximately 18,200 rows, covering a period of 6 months (January 1, 2024, to June 30, 2024), and incorporates simulated anomalies for fraud detection exercises.

### Dataset Columns:

| Column Name           | Description                                       | Data Type |
| :-------------------- | :------------------------------------------------ | :-------- |
| `CustomerID`          | Unique identifier for each customer               | String    |
| `Segment`             | Customer segment (Residential, Commercial, Industrial) | String    |
| `Region`              | Geographical region of the customer               | String    |
| `Date`                | Date of the consumption record                    | Date      |
| `Consumption_kWh`     | Daily energy consumption in kilowatt-hours        | Numeric   |
| `Temperature`         | Average daily temperature in Celsius              | Numeric   |
| `Humidity`            | Average daily humidity                            | Numeric   |
| `WindSpeed`           | Average daily wind speed                          | Numeric   |
| `IsPeakPeriod`        | Binary flag indicating a peak demand period       | Boolean   |
| `Renewable_Gen_MW`    | Renewable energy generation in Megawatts          | Numeric   |
| `NonRenewable_Gen_MW` | Non-renewable energy generation in Megawatts      | Numeric   |
| `Tariff_Rate`         | Energy tariff rate                                | Numeric   |
| `IsAnomaly`           | Binary flag indicating a simulated anomaly        | Boolean   |

## 3. ETL Process Overview

The ETL process involves the following steps:

1.  **Extraction**: Loading data from the `MasterEnergy_Utilities_Data.xlsx` file using Python's `pandas` library.
2.  **Transformation**: 
    *   Handling missing values by imputing numerical columns with the median and categorical columns with the mode.
    *   Converting the `Date` column to datetime objects.
    *   Ensuring correct numerical data types.
    *   Designing and populating a star schema data model, consisting of dimension tables (`DimCustomer`, `DimDate`, `DimWeather`) and a fact table (`FactEnergyConsumption`).
3.  **Loading**: Saving the transformed dimension and fact tables into separate CSV files for easy access and further analysis. Additionally, SQL Data Definition Language (DDL) statements are generated for creating these tables in a relational database.

## 4. Star Schema Design

A star schema was chosen for its simplicity and optimized query performance, especially for analytical workloads. It consists of a central fact table and multiple dimension tables linked to it.

### Dimension Tables:

*   **`DimCustomer`**: Contains unique customer information, including `CustomerID`, `Segment`, `Region`, `Age`, and `HouseholdSize`. A `CustomerKey` (surrogate key) is introduced.
*   **`DimDate`**: Contains detailed date attributes such as `Year`, `Month`, `Day`, `DayOfWeek`, `DayName`, `MonthName`, `Quarter`, and `WeekOfYear`. A `DateKey` (surrogate key) is introduced.
*   **`DimWeather`**: Stores weather-related information including `Date`, `Temperature`, `Humidity`, and `WindSpeed`. A `WeatherKey` (surrogate key) is introduced.

### Fact Table:

*   **`FactEnergyConsumption`**: The central table containing measurements and foreign keys linking to the dimension tables. It includes `CustomerKey`, `DateKey`, `WeatherKey`, `Consumption_kWh`, `IsPeakPeriod`, `Renewable_Gen_MW`, `NonRenewable_Gen_MW`, `Tariff_Rate`, and `IsAnomaly`.

## 5. Data Quality Assessment

After the ETL process, several visualizations were generated to assess the quality and distribution of the data:

*   **Missing Values Heatmap**: This heatmap visually represents the presence of any missing values across the dataset. After preprocessing, this should ideally show no missing values, confirming the effectiveness of the imputation steps.
*   **Distribution of Energy Consumption (kWh)**: A histogram showing the frequency distribution of `Consumption_kWh`. This helps in understanding the typical consumption patterns and identifying potential outliers or skewed distributions.
*   **Distribution of Temperature**: A histogram illustrating the distribution of `Temperature` values. This provides insight into the range and common temperatures recorded in the dataset.

## 6. Code Scripts

### Python ETL Script (`etl_script.py`)

The Python script `etl_script.py` performs the complete ETL process. It loads the data, cleans it, transforms it into the star schema, and saves the resulting tables. It also generates the data quality assessment visualizations.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the master dataset
master_df = pd.read_excel("/home/ubuntu/energy_project/MasterEnergy_Utilities_Data.xlsx")

# --- Data Cleaning and Preprocessing ---

# Handle missing values (if any - for synthetic data, likely none, but good practice)
# For numerical columns, fill with median or mean
for col in ["Consumption_kWh", "Temperature", "Humidity", "WindSpeed", "Renewable_Gen_MW", "NonRenewable_Gen_MW", "Tariff_Rate"]:
    if master_df[col].isnull().any():
        master_df[col].fillna(master_df[col].median(), inplace=True)

# For categorical columns, fill with mode
for col in ["Segment", "Region"]:
    if master_df[col].isnull().any():
        master_df[col].fillna(master_df[col].mode()[0], inplace=True)

# Convert Date column to datetime objects
master_df["Date"] = pd.to_datetime(master_df["Date"])

# Ensure numerical types are correct
for col in ["Consumption_kWh", "Temperature", "Humidity", "WindSpeed", "Renewable_Gen_MW", "NonRenewable_Gen_MW", "Tariff_Rate"]:
    master_df[col] = pd.to_numeric(master_df[col], errors=\'coerce\

# Drop rows where critical numerical conversions failed (if any)
master_df.dropna(subset=["Consumption_kWh"], inplace=True)

# --- Star Schema Design ---

# Dimension Table: DimCustomer
dim_customer = master_df[["CustomerID", "Segment", "Region", "Age", "HouseholdSize"]].drop_duplicates().reset_index(drop=True)
dim_customer["CustomerKey"] = dim_customer.index + 1 # Surrogate key

# Dimension Table: DimDate
dim_date = master_df[["Date"]].drop_duplicates().sort_values(by="Date").reset_index(drop=True)
dim_date["DateKey"] = dim_date.index + 1 # Surrogate key
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Day"] = dim_date["Date"].dt.day
dim_date["DayOfWeek"] = dim_date["Date"].dt.dayofweek # Monday=0, Sunday=6
dim_date["DayName"] = dim_date["Date"].dt.day_name()
dim_date["MonthName"] = dim_date["Date"].dt.month_name()
dim_date["Quarter"] = dim_date["Date"].dt.quarter
dim_date["WeekOfYear"] = dim_date["Date"].dt.isocalendar().week.astype(int)

# Dimension Table: DimWeather
dim_weather = master_df[["Date", "Temperature", "Humidity", "WindSpeed"]].drop_duplicates().reset_index(drop=True)
dim_weather["WeatherKey"] = dim_weather.index + 1 # Surrogate key

# Fact Table: FactEnergyConsumption
fact_energy = master_df.merge(dim_customer[["CustomerID", "CustomerKey"]], on="CustomerID", how="left")
fact_energy = fact_energy.merge(dim_date[["Date", "DateKey"]], on="Date", how="left")
fact_energy = fact_energy.merge(dim_weather[["Date", "Temperature", "Humidity", "WindSpeed", "WeatherKey"]], on=["Date", "Temperature", "Humidity", "WindSpeed"], how="left")

fact_energy = fact_energy[[
    "CustomerKey", "DateKey", "WeatherKey", 
    "Consumption_kWh", "IsPeakPeriod", "Renewable_Gen_MW", 
    "NonRenewable_Gen_MW", "Tariff_Rate", "IsAnomaly"
]]

# Save dimension and fact tables to CSV
dim_customer.to_csv("/home/ubuntu/energy_project/Day1/DimCustomer.csv", index=False)
dim_date.to_csv("/home/ubuntu/energy_project/Day1/DimDate.csv", index=False)
dim_weather.to_csv("/home/ubuntu/energy_project/Day1/DimWeather.csv", index=False)
fact_energy.to_csv("/home/ubuntu/energy_project/Day1/FactEnergyConsumption.csv", index=False)

print("ETL process completed and star schema tables saved.")

# --- Data Quality Assessment Visualizations ---

# 1. Missing Values Assessment (after cleaning, should be 0)
plt.figure(figsize=(10, 6))
sns.heatmap(master_df.isnull(), cbar=False, cmap=\'viridis\')
plt.title("Missing Values Heatmap (After ETL)")
plt.savefig("/home/ubuntu/energy_project/Day1/missing_values_heatmap.png")
plt.close()

# 2. Distribution of Consumption_kWh
plt.figure(figsize=(10, 6))
sns.histplot(master_df["Consumption_kWh"], bins=50, kde=True)
plt.title("Distribution of Energy Consumption (kWh)")
plt.xlabel("Consumption (kWh)")
plt.ylabel("Frequency")
plt.savefig("/home/ubuntu/energy_project/Day1/consumption_distribution.png")
plt.close()

# 3. Distribution of Temperature
plt.figure(figsize=(10, 6))
sns.histplot(master_df["Temperature"], bins=30, kde=True)
plt.title("Distribution of Temperature")
plt.xlabel("Temperature (Celsius)")
plt.ylabel("Frequency")
plt.savefig("/home/ubuntu/energy_project/Day1/temperature_distribution.png")
plt.close()

print("Data quality assessment visualizations generated.")

# --- SQL DDL Statements ---
sql_ddl = """
-- DimCustomer Table
CREATE TABLE DimCustomer (
    CustomerKey INT PRIMARY KEY,
    CustomerID VARCHAR(50) NOT NULL UNIQUE,
    Segment VARCHAR(50),
    Region VARCHAR(50),
    Age INT,
    HouseholdSize INT
);

-- DimDate Table
CREATE TABLE DimDate (
    DateKey INT PRIMARY KEY,
    Date DATE NOT NULL UNIQUE,
    Year INT,
    Month INT,
    Day INT,
    DayOfWeek INT,
    DayName VARCHAR(10),
    MonthName VARCHAR(10),
    Quarter INT,
    WeekOfYear INT
);

-- DimWeather Table
CREATE TABLE DimWeather (
    WeatherKey INT PRIMARY KEY,
    Date DATE NOT NULL,
    Temperature DECIMAL(5, 2),
    Humidity DECIMAL(5, 2),
    WindSpeed DECIMAL(5, 2),
    UNIQUE (Date, Temperature, Humidity, WindSpeed) -- Assuming unique weather per day
);

-- FactEnergyConsumption Table
CREATE TABLE FactEnergyConsumption (
    FactID INT PRIMARY KEY AUTO_INCREMENT,
    CustomerKey INT NOT NULL,
    DateKey INT NOT NULL,
    WeatherKey INT NOT NULL,
    Consumption_kWh DECIMAL(10, 2),
    IsPeakPeriod BOOLEAN,
    Renewable_Gen_MW DECIMAL(10, 2),
    NonRenewable_Gen_MW DECIMAL(10, 2),
    Tariff_Rate DECIMAL(5, 3),
    IsAnomaly BOOLEAN,
    FOREIGN KEY (CustomerKey) REFERENCES DimCustomer(CustomerKey),
    FOREIGN KEY (DateKey) REFERENCES DimDate(DateKey),
    FOREIGN KEY (WeatherKey) REFERENCES DimWeather(WeatherKey)
);
"""

with open("/home/ubuntu/energy_project/Day1/ddl_statements.sql", "w") as f:
    f.write(sql_ddl)

print("SQL DDL statements generated.")
```

### SQL DDL Statements (`ddl_statements.sql`)

The following SQL DDL statements are provided to create the star schema tables in a relational database. These can be executed in systems like MySQL, PostgreSQL, or SQL Server with minor syntax adjustments if necessary.

```sql
-- DimCustomer Table
CREATE TABLE DimCustomer (
    CustomerKey INT PRIMARY KEY,
    CustomerID VARCHAR(50) NOT NULL UNIQUE,
    Segment VARCHAR(50),
    Region VARCHAR(50),
    Age INT,
    HouseholdSize INT
);

-- DimDate Table
CREATE TABLE DimDate (
    DateKey INT PRIMARY KEY,
    Date DATE NOT NULL UNIQUE,
    Year INT,
    Month INT,
    Day INT,
    DayOfWeek INT,
    DayName VARCHAR(10),
    MonthName VARCHAR(10),
    Quarter INT,
    WeekOfYear INT
);

-- DimWeather Table
CREATE TABLE DimWeather (
    WeatherKey INT PRIMARY KEY,
    Date DATE NOT NULL,
    Temperature DECIMAL(5, 2),
    Humidity DECIMAL(5, 2),
    WindSpeed DECIMAL(5, 2),
    UNIQUE (Date, Temperature, Humidity, WindSpeed) -- Assuming unique weather per day
);

-- FactEnergyConsumption Table
CREATE TABLE FactEnergyConsumption (
    FactID INT PRIMARY KEY AUTO_INCREMENT,
    CustomerKey INT NOT NULL,
    DateKey INT NOT NULL,
    WeatherKey INT NOT NULL,
    Consumption_kWh DECIMAL(10, 2),
    IsPeakPeriod BOOLEAN,
    Renewable_Gen_MW DECIMAL(10, 2),
    NonRenewable_Gen_MW DECIMAL(10, 2),
    Tariff_Rate DECIMAL(5, 3),
    IsAnomaly BOOLEAN,
    FOREIGN KEY (CustomerKey) REFERENCES DimCustomer(CustomerKey),
    FOREIGN KEY (DateKey) REFERENCES DimDate(DateKey),
    FOREIGN KEY (WeatherKey) REFERENCES DimWeather(WeatherKey)
);
```

## 7. Visualizations

Below are the data quality assessment visualizations generated by the ETL script:

### Missing Values Heatmap

![Missing Values Heatmap](./missing_values_heatmap.png)

### Distribution of Energy Consumption (kWh)

![Distribution of Energy Consumption (kWh)](./consumption_distribution.png)

### Distribution of Temperature

![Distribution of Temperature](./temperature_distribution.png)

## 8. Conclusion

Day 1 successfully established a robust ETL pipeline, transforming the raw synthetic data into a clean, structured star schema. The data quality assessment visualizations confirm the integrity of the processed data, providing a solid foundation for advanced analytics in the subsequent phases of the project.
