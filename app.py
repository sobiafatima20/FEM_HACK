
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Service Analytics Dashboard",
    page_icon="💗",
    layout="wide"
)

# Current app.py folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ==========================================
# DARK PINK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #100D16;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #1B1422;
}

h1, h2, h3 {
    color: #FF69B4 !important;
}

p, label {
    color: #E8DCEB;
}

[data-testid="stMetric"] {
    background-color: #241A2D;
    border: 1px solid #A83279;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #FF69B4;
}

.stButton button {
    background-color: #D63384;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)



# ==========================================
# LOAD CSV FILES
# ==========================================

@st.cache_data
def load_data():

    bookings = pd.read_csv(
        os.path.join(BASE_DIR, "bookings_messy.csv")
    )

    customers = pd.read_csv(
        os.path.join(BASE_DIR, "customers_messy.csv")
    )

    payments = pd.read_csv(
        os.path.join(BASE_DIR, "payments_messy.csv")
    )

    return bookings, customers, payments


# ==========================================
# READ ALL THREE DATASETS
# ==========================================

try:

    bookings, customers, payments = load_data()

    bookings = bookings.copy()
    customers = customers.copy()
    payments = payments.copy()

except FileNotFoundError as e:

    st.error(f"CSV file not found: {e.filename}")
    st.write("Available files:", os.listdir(BASE_DIR))
    st.stop()


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("💗 Service Analytics Dashboard")

st.write(
    "A combined dashboard to analyze bookings, "
    "customers and payments."
)

st.markdown("---")


# ==========================================
# CHECK REQUIRED COLUMNS
# ==========================================

required_bookings = [
    "booking_id", "customer_id", "area",
    "booked_at", "status", "quoted_price_pkr"
]

required_customers = [
    "customer_id", "gender", "city", "signup_date"
]

required_payments = [
    "payment_id", "booking_id", "method",
    "amount_pkr", "paid_at", "is_flagged_fraud"
]

if not all(col in bookings.columns for col in required_bookings):
    st.error("Bookings CSV has missing or incorrect columns.")
    st.stop()

if not all(col in customers.columns for col in required_customers):
    st.error("Customers CSV has missing or incorrect columns.")
    st.stop()

if not all(col in payments.columns for col in required_payments):
    st.error("Payments CSV has missing or incorrect columns.")
    st.stop()


# ==========================================
# DATA TYPE CONVERSION
# ==========================================

bookings["booked_at"] = pd.to_datetime(
    bookings["booked_at"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

customers["signup_date"] = pd.to_datetime(
    customers["signup_date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

payments["paid_at"] = pd.to_datetime(
    payments["paid_at"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

payments["amount_pkr"] = pd.to_numeric(
    payments["amount_pkr"],
    errors="coerce"
)

bookings["quoted_price_pkr"] = pd.to_numeric(
    bookings["quoted_price_pkr"],
    errors="coerce"
)


# Standardize payment method names

payments["method"] = (
    payments["method"].astype("string").str.strip()
)

payments["method"] = payments["method"].replace({
    "jazz cash": "JazzCash"
})


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔎 Dashboard Filters")

status_options = ["All"] + sorted(
    bookings["status"].dropna().unique().tolist()
)

area_options = ["All"] + sorted(
    bookings["area"].dropna().unique().tolist()
)

method_options = ["All"] + sorted(
    payments["method"].dropna().unique().tolist()
)

city_options = ["All"] + sorted(
    customers["city"].dropna().unique().tolist()
)

selected_status = st.sidebar.selectbox(
    "Booking Status", status_options
)

selected_area = st.sidebar.selectbox(
    "Booking Area", area_options
)

selected_method = st.sidebar.selectbox(
    "Payment Method", method_options
)

selected_city = st.sidebar.selectbox(
    "Customer City", city_options
)


# ==========================================
# APPLY FILTERS
# ==========================================

filtered_customers = customers.copy()

if selected_city != "All":

    filtered_customers = filtered_customers[
        filtered_customers["city"] == selected_city
    ]


filtered_bookings = bookings.copy()

if selected_status != "All":

    filtered_bookings = filtered_bookings[
        filtered_bookings["status"] == selected_status
    ]

if selected_area != "All":

    filtered_bookings = filtered_bookings[
        filtered_bookings["area"] == selected_area
    ]

# Keep bookings related to selected customers

filtered_bookings = filtered_bookings[
    filtered_bookings["customer_id"].isin(
        filtered_customers["customer_id"]
    )
]


filtered_payments = payments.copy()

if selected_method != "All":

    filtered_payments = filtered_payments[
        filtered_payments["method"] == selected_method
    ]

# Keep payments related to selected bookings

filtered_payments = filtered_payments[
    filtered_payments["booking_id"].isin(
        filtered_bookings["booking_id"]
    )
]


# ==========================================
# DASHBOARD KPIs
# ==========================================

st.markdown("## 📊 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Bookings",
    f"{len(filtered_bookings):,}"
)

col2.metric(
    "Total Customers",
    f"{len(filtered_customers):,}"
)

col3.metric(
    "Total Payments",
    f"{len(filtered_payments):,}"
)

total_revenue = filtered_payments["amount_pkr"].sum()

col4.metric(
    "Total Revenue",
    f"PKR {total_revenue:,.0f}"
)

st.markdown("---")


# ==========================================
# CONNECT THREE DATASETS
# ==========================================

booking_details = filtered_bookings[
    ["booking_id", "customer_id", "area", "status", "booked_at"]
]

combined_data = filtered_payments.merge(
    booking_details,
    on="booking_id",
    how="left"
)

customer_details = filtered_customers[
    ["customer_id", "gender", "city"]
]

combined_data = combined_data.merge(
    customer_details,
    on="customer_id",
    how="left"
)


# ==========================================
# CHARTS
# ==========================================

st.markdown("## 📈 Bookings Analysis")

tab1, tab2, tab3 = st.tabs([
    "Bookings",
    "Customers",
    "Payments"
])


# ==========================================
# BOOKINGS TAB
# ==========================================

with tab1:

    col1, col2 = st.columns(2)

    with col1:

        if not filtered_bookings.empty:

            status_chart = px.pie(
                filtered_bookings,
                names="status",
                title="Booking Status Distribution",
                hole=0.4
            )

            st.plotly_chart(
                status_chart,
                use_container_width=True
            )

        else:
            st.info("No booking records found.")

    with col2:

        if not filtered_bookings.empty:

            area_data = (
                filtered_bookings["area"]
                .value_counts()
                .reset_index()
            )

            area_chart = px.bar(
                area_data,
                x="area",
                y="count",
                title="Bookings by Area",
                labels={
                    "area": "Area",
                    "count": "Bookings"
                }
            )

            st.plotly_chart(
                area_chart,
                use_container_width=True
            )

    if not filtered_bookings.empty:

        booking_trend = filtered_bookings.dropna(
            subset=["booked_at"]
        ).copy()

        if not booking_trend.empty:

            booking_trend["Month"] = (
                booking_trend["booked_at"]
                .dt.to_period("M").astype(str)
            )

            trend_data = booking_trend.groupby(
                "Month"
            ).size().reset_index(name="Bookings")

            trend_chart = px.line(
                trend_data,
                x="Month",
                y="Bookings",
                markers=True,
                title="Monthly Booking Trends"
            )

            st.plotly_chart(
                trend_chart,
                use_container_width=True
            )


# ==========================================
# CUSTOMERS TAB
# ==========================================

with tab2:

    col1, col2 = st.columns(2)

    with col1:

        if not filtered_customers.empty:

            gender_chart = px.pie(
                filtered_customers,
                names="gender",
                title="Customer Gender Distribution",
                hole=0.4
            )

            st.plotly_chart(
                gender_chart,
                use_container_width=True
            )

        else:
            st.info("No customer records found.")

    with col2:

        if not filtered_customers.empty:

            city_data = (
                filtered_customers["city"]
                .value_counts()
                .reset_index()
            )

            city_chart = px.bar(
                city_data,
                x="city",
                y="count",
                title="Customers by City",
                labels={
                    "city": "City",
                    "count": "Customers"
                }
            )

            st.plotly_chart(
                city_chart,
                use_container_width=True
            )

    if not filtered_customers.empty:

        signup_data = filtered_customers.dropna(
            subset=["signup_date"]
        ).copy()

        if not signup_data.empty:

            signup_data["Month"] = (
                signup_data["signup_date"]
                .dt.to_period("M").astype(str)
            )

            signup_trend = signup_data.groupby(
                "Month"
            ).size().reset_index(name="Customers")

            signup_chart = px.line(
                signup_trend,
                x="Month",
                y="Customers",
                markers=True,
                title="Monthly Customer Signups"
            )

            st.plotly_chart(
                signup_chart,
                use_container_width=True
            )


# ==========================================
# PAYMENTS TAB
# ==========================================

with tab3:

    col1, col2 = st.columns(2)

    with col1:

        if not filtered_payments.empty:

            method_data = (
                filtered_payments["method"]
                .value_counts()
                .reset_index()
            )

            method_chart = px.bar(
                method_data,
                x="method",
                y="count",
                title="Payment Method Distribution",
                labels={
                    "method": "Payment Method",
                    "count": "Transactions"
                }
            )

            st.plotly_chart(
                method_chart,
                use_container_width=True
            )

        else:
            st.info("No payment records found.")

    with col2:

        if not filtered_payments.empty:

            fraud_chart = px.pie(
                filtered_payments,
                names="is_flagged_fraud",
                title="Fraud Transaction Analysis",
                hole=0.4
            )

            st.plotly_chart(
                fraud_chart,
                use_container_width=True
            )

    if not filtered_payments.empty:

        payment_trend = filtered_payments.dropna(
            subset=["paid_at"]
        ).copy()

        if not payment_trend.empty:

            payment_trend["Month"] = (
                payment_trend["paid_at"]
                .dt.to_period("M").astype(str)
            )

            revenue_data = payment_trend.groupby(
                "Month"
            )["amount_pkr"].sum().reset_index()

            revenue_chart = px.line(
                revenue_data,
                x="Month",
                y="amount_pkr",
                markers=True,
                title="Monthly Payment Revenue"
            )

            st.plotly_chart(
                revenue_chart,
                use_container_width=True
            )


# ==========================================
# COMBINED DATA ANALYSIS
# ==========================================

st.markdown("---")
st.markdown("## 🔗 Combined Customer & Payment Analysis")

if not combined_data.empty:

    combined_chart = px.bar(
        combined_data.groupby(
            "area", dropna=True
        )["amount_pkr"].sum().reset_index(),
        x="area",
        y="amount_pkr",
        title="Payment Revenue by Booking Area",
        labels={
            "area": "Booking Area",
            "amount_pkr": "Revenue (PKR)"
        }
    )

    st.plotly_chart(
        combined_chart,
        use_container_width=True
    )

else:
    st.info("No connected payment and booking records found.")


# ==========================================
# RAW DATA
# ==========================================

st.markdown("---")
st.markdown("## 📋 View Dataset Records")

if st.checkbox("Show Bookings Data"):
    st.dataframe(
        filtered_bookings,
        use_container_width=True
    )

if st.checkbox("Show Customers Data"):
    st.dataframe(
        filtered_customers,
        use_container_width=True
    )

if st.checkbox("Show Payments Data"):
    st.dataframe(
        filtered_payments,
        use_container_width=True
    )

if st.checkbox("Show Combined Data"):
    st.dataframe(
        combined_data,
        use_container_width=True
    )


# ==========================================
# DOWNLOAD CLEANED FILES
# ==========================================

st.markdown("---")
st.markdown("## 📥 Download Cleaned Datasets")

col1, col2, col3 = st.columns(3)

with col1:

    st.download_button(
        "Download Bookings CSV",
        bookings.to_csv(index=False),
        file_name="cleaned_bookings.csv",
        mime="text/csv"
    )

with col2:

    st.download_button(
        "Download Customers CSV",
        customers.to_csv(index=False),
        file_name="cleaned_customers.csv",
        mime="text/csv"
    )

with col3:

    st.download_button(
        "Download Payments CSV",
        payments.to_csv(index=False),
        file_name="cleaned_payments.csv",
        mime="text/csv"
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <h4 style='text-align:center; color:#FF69B4;'>
        Made with 💗 using Streamlit & Plotly
    </h4>
    """,
    unsafe_allow_html=True
)
