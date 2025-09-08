import streamlit as st
import pandas as pd
import pickle
import requests
import pycountry

# -------------------- Load Model -------------------- #
with open('electricity_bill_model.pkl', 'rb') as f:
    model = pickle.load(f)

# -------------------- Helper Functions -------------------- #
def estimate_kwh(total_wattage, hours_used):
    return (total_wattage * hours_used) / 1000

def get_avg_temperature(city, api_key):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
        response = requests.get(url).json()
        return response['main']['temp']
    except:
        return None

def get_unit_cost(country):
    unit_cost_dict = {'India': 7.5, 'USA': 12, 'UK': 20, 'Australia': 15}
    return unit_cost_dict.get(country, 10)

def predict_bill(last_month_usage, household_size, avg_temp, has_ac, peak_hours, month, unit_cost):
    has_ac = 1 if has_ac.lower() == 'yes' else 0
    season = (month % 12 + 3) // 3
    season_cols = ['season_2', 'season_3', 'season_4']
    season_values = [0, 0, 0]
    if season == 2: season_values[0] = 1
    elif season == 3: season_values[1] = 1
    elif season == 4: season_values[2] = 1

    input_df = pd.DataFrame([[last_month_usage, household_size, avg_temp, has_ac, peak_hours, *season_values]],
                            columns=['last_month_usage', 'Household_Size', 'Avg_Temperature_C',
                                     'Has_AC', 'Peak_Hours_Usage_kWh'] + season_cols)
    input_df = input_df[model.feature_names_in_]
    predicted_kwh = model.predict(input_df)[0]
    predicted_bill = predicted_kwh * unit_cost
    return predicted_bill, predicted_kwh


# -------------------- Streamlit UI -------------------- #
st.set_page_config(page_title="Electricity Bill Forecaster", page_icon="💡", layout="wide")
# Initialize navigation state
if "page" not in st.session_state:
    st.session_state.page = "Main"


# Background Image
bg_image_url = "https://i.pinimg.com/1200x/47/ca/45/47ca45247604e4cbb542882ba763e139.jpg"
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("{bg_image_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    footer {{
        visibility: hidden;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar with picture and buttons
st.sidebar.image("https://images.pexels.com/photos/414807/pexels-photo-414807.jpeg", use_container_width=True)
st.sidebar.markdown("## 📌 Navigation")
page = None
# Sidebar Navigation
if st.sidebar.button("🏠 Main Page"):
    st.session_state.page = "Main"
if st.sidebar.button("📊 Graphs Page"):
    st.session_state.page = "Graphs"
if st.sidebar.button("💡 Suggestions/Tips"):
    st.session_state.page = "Tips"


# -------------------- Main Page -------------------- #
if st.session_state.page == "Main":
    st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>Electricity Bill Forecaster 💡</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Predict your monthly electricity bill without exact kWh!</p>", unsafe_allow_html=True)

    # All countries
    countries = [c.name for c in pycountry.countries]
    country = st.selectbox("Select Your Country", countries)
    city = st.text_input("Enter Your City", "Mumbai")

    col1, col2 = st.columns(2)

    with col1:
        st.header("Household Details")
        household_size = st.number_input("Household Size", min_value=1, value=4)
        has_ac = st.selectbox("Do you have AC?", ["Yes", "No"])

        # Single merged input
        last_month_bill = st.number_input("Enter Last Month's Bill (₹)", min_value=0.0, value=2000.0)
        unit_cost = get_unit_cost(country)
        last_month_usage = last_month_bill / unit_cost

    with col2:
        st.header("Usage & Time Details")
        peak_hours = st.number_input("Peak Hours Usage (Hours)", min_value=0.0, value=60.0)
        month = st.slider("Month", 1, 12, 7)
        hours_used_slider = st.slider("Appliance Hours per Month (Optional)", 50, 400, 150, step=10)

    api_key = "0c9912cc56bec91725713fc60d19d385"
    avg_temp = get_avg_temperature(city, api_key)
    if avg_temp is None:
        st.warning("Could not fetch temperature from API. Using default 30°C for prediction.")
        avg_temp = 30

    if st.button("Predict Electricity Bill"):
        # Update usage if appliance hours used
        if hours_used_slider:
            total_wattage = 2000
            last_month_usage = estimate_kwh(total_wattage, hours_used_slider)

        predicted_bill, predicted_kwh = predict_bill(last_month_usage, household_size, avg_temp, has_ac, peak_hours, month, unit_cost)

        st.markdown(f"<h2 style='text-align: center; color: green;'>Predicted Bill: ₹{predicted_bill:.2f}</h2>", unsafe_allow_html=True)
        st.markdown(f"<h4 style='text-align: center; color: blue;'>Predicted Consumption: {predicted_kwh:.2f} kWh</h4>", unsafe_allow_html=True)

        if "predicted_data" not in st.session_state:
            st.session_state['predicted_data'] = []

        st.session_state['predicted_data'].append({
            'Appliance_Hours': hours_used_slider,
            'Predicted_Bill': predicted_bill,
            'Actual_Bill': last_month_bill,
            'Predicted_kWh': predicted_kwh
        })


# -------------------- Graphs Page -------------------- #
elif st.session_state.page == "Graphs":
    st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>Interactive Graphs</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Visual comparison of your inputs and predictions.</p>", unsafe_allow_html=True)

    if 'predicted_data' in st.session_state and st.session_state['predicted_data']:
        df_graph = pd.DataFrame(st.session_state['predicted_data'])

        # Graph 1: Bar chart - Predicted vs Actual Bill
        df_bar = df_graph.melt(id_vars="Appliance_Hours",
                               value_vars=["Predicted_Bill", "Actual_Bill"],
                               var_name="Type", value_name="Bill")
        import plotly.express as px
        fig1 = px.bar(df_bar, x="Type", y="Bill",
                      color="Type", barmode="group",
                      title="Predicted vs Actual Bill (₹)", text_auto=True)
        fig1.update_layout(template="plotly_white", yaxis=dict(title="Bill (₹)"))

        # Graph 2: Donut Chart - % Difference
        latest = df_graph.iloc[-1]
        predicted = latest["Predicted_Bill"]
        actual = latest["Actual_Bill"]

        if actual > 0:
            diff = abs(predicted - actual)
            values = [min(predicted, actual), diff]
            labels = ["Matched Amount", "Difference"]
        else:
            values = [predicted]
            labels = ["Predicted Only"]

        fig2 = px.pie(values=values, names=labels, hole=0.5,
                      title="Predicted vs Actual Bill Difference")
        fig2.update_traces(textinfo="percent+label")

        st.plotly_chart(fig1, use_container_width=True)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Please go to the Main Page and click 'Predict Electricity Bill' to generate graphs.")


# -------------------- Tips Page -------------------- #
elif st.session_state.page == "Tips":
    st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>💡 Tips to Save Electricity</h1>", unsafe_allow_html=True)
    tips = [
        "Switch to LED bulbs – they use 80% less energy.",
        "Unplug appliances when not in use – standby mode wastes power.",
        "Use natural light during the day instead of electric lighting.",
        "Run washing machines with full loads to save energy and water.",
        "Set your AC to 24–26°C for optimal efficiency.",
        "Use fans before switching on AC – reduces energy consumption.",
        "Switch off lights and fans when leaving a room."
    ]
    for t in tips:
        st.markdown(f"✅ {t}")


# -------------------- Footer -------------------- #
st.markdown(
    "<p style='text-align: center; font-weight: bold; color: black;'>Created by Sameera, Mounika, Nelson, Sejal, Jesteena, Tanvi.</p>",
    unsafe_allow_html=True
)
