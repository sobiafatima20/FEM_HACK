# Sahulat Data Cleaning & Analytics Dashboard

![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly&logoColor=white)

## Project Overview

**Sahulat** is an end-to-end data cleaning and analytics project built for a service marketplace. The project cleans messy customer, booking and payment data, validates the cleaning process, performs exploratory data analysis (EDA), and presents the results in an interactive Streamlit dashboard.

The application uses a dark pink theme and allows users to filter service analytics by booking status, area, payment method and customer city.

## Key Features

- Cleans and standardizes customer, booking and payment datasets
- Removes duplicates and handles missing or invalid values
- Standardizes dates, numeric fields, text fields and categorical values
- Connects customers, bookings and payments using their IDs
- Shows booking, customer and revenue KPIs
- Provides interactive tabs for bookings, customers and payments
- Adds sidebar filters for booking status, area, city and payment method
- Displays booking trends, signup trends, payment trends and fraud distribution
- Shows the cleaned datasets and merged combined dataset
- Allows users to download cleaned CSV files
- Includes test reports for the cleaning process

## Dashboard Preview

The dashboard contains:

- **Business Overview:** Total bookings, customers, payments and revenue
- **Bookings Analysis:** Status distribution, bookings by area and monthly trends
- **Customers Analysis:** Gender distribution, customers by city and signup trends
- **Payments Analysis:** Payment methods, fraud analysis and monthly revenue
- **Combined Analysis:** Revenue grouped by booking area
- **Raw Dataset View:** Toggleable tables for each dataset
- **Data Download:** Cleaned booking, customer and payment CSV exports

## Project Structure

```text
FEM_HACK/
|-- app.py                              # Streamlit analytics dashboard
|-- README.md                           # Project documentation
|-- Sahulat_Data_Cleaning_EDA.ipynb     # Cleaning and EDA notebook
|
|-- customers_messy.csv                 # Raw customer data
|-- bookings_messy.csv                  # Raw booking data
|-- payments_messy.csv                  # Raw payment data
|
|-- customers_cleaned.csv               # Cleaned customer data
|-- bookings_cleaned.csv                # Cleaned booking data
|-- cleaned_payments.csv                # Cleaned payment data
|
|-- customers_test_report.csv           # Customer cleaning test report
|-- bookings_test_report.csv            # Booking cleaning test report
|-- payments_test_report.csv            # Payment cleaning test report
|
|-- customers_cleaning_flowchart.png    # Customer cleaning workflow
|-- messey/                             # Additional messy/source files
|-- .venv/                              # Local Python virtual environment
```

## Dataset Details

### Customers

The customer dataset contains 1,225 raw records and includes:

- `customer_id`
- `full_name`
- `gender`
- `email`
- `phone`
- `area`
- `city`
- `signup_date`
- `preferred_language`

The cleaned customer output contains 1,200 records.

### Bookings

The booking dataset contains 8,133 raw records and includes:

- `booking_id`
- `customer_id`
- `provider_id`
- `service_id`
- `area`
- `booked_at`
- `scheduled_for`
- `status`
- `quoted_price_pkr`
- `channel`

The cleaned booking output contains 8,073 records.

### Payments

The payment dataset contains 5,088 records and includes:

- `payment_id`
- `booking_id`
- `method`
- `amount_pkr`
- `paid_at`
- `is_flagged_fraud`

## Data Cleaning Workflow

1. Load the three messy CSV files.
2. Inspect columns, data types, duplicates and missing values.
3. Remove or correct invalid and duplicate records.
4. Parse date fields into consistent datetime values.
5. Convert numeric fields such as price and amount into numeric values.
6. Trim text fields and standardize categories such as payment methods.
7. Validate required columns and relationships between datasets.
8. Export cleaned datasets for analysis and dashboard use.
9. Run test/report checks and record expected versus actual results.

The customer cleaning flow is also documented visually in `customers_cleaning_flowchart.png`.

## Technologies Used

- **Python**
- **Pandas** - Data cleaning and manipulation
- **NumPy** - Numerical operations
- **Streamlit** - Interactive web dashboard
- **Plotly Express** - Interactive charts
- **Jupyter Notebook** - Data cleaning and EDA
- **CSV** - Dataset storage and exports

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd FEM_HACK
```

### 2. Create a virtual environment

```bash
py -3 -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```cmd
.venv\Scripts\activate.bat
```

### 4. Install the required packages

```bash
pip install streamlit pandas plotly numpy matplotlib seaborn jupyter
```

## Run the Dashboard

From the project directory, run:

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Run the Jupyter Notebook

```bash
jupyter notebook Sahulat_Data_Cleaning_EDA.ipynb
```

You can also open the notebook directly in VS Code or JupyterLab.

## Dashboard Filters

The sidebar provides the following filters:

- **Booking Status**
- **Booking Area**
- **Payment Method**
- **Customer City**

Changing a filter updates the KPI cards, charts, data tables and combined analysis.

## Data Relationships

The dashboard connects the datasets using:

```text
customers.customer_id -> bookings.customer_id
bookings.booking_id   -> payments.booking_id
```

This allows the app to generate combined booking, customer and payment insights.

## Test Reports

The project includes CSV test reports for:

- Customer data cleaning
- Booking data cleaning
- Payment data cleaning

Each report contains test cases, input conditions, expected results, actual results and pass/fail status.

## Future Improvements

- Add a downloadable PDF or Excel dashboard report
- Add date-range filtering
- Add provider and service analytics
- Add machine-learning-based fraud detection
- Add database integration instead of static CSV files
- Deploy the dashboard to Streamlit Community Cloud
- Add automated unit tests

## Credits

Created for the FEM_HACK project using Python, Pandas, Streamlit and Plotly.