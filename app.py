import streamlit as st
import pickle
import pandas as pd
from nav import home, predict, result_visualization, logs, data_analysis
from auth_db import create_users_table, register_user, validate_user

st.set_page_config(
    page_title="Weather Based Crop Recommendation System",
    layout="wide"
)

# ------------------ INIT DB ------------------
create_users_table()

# ------------------ LOAD MODELS ------------------
with open("precomputation/models.pkl", "rb") as f:
    models = pickle.load(f)

with open("precomputation/metrics.pkl", "rb") as f:
    metrics = pickle.load(f)

with open("precomputation/label_encoder.pkl", "rb") as f:
    le = pickle.load(f)

df = pd.read_csv("dataset/crop_recommendation.csv")
X = df.drop("label", axis=1)

# ------------------ SESSION ------------------
if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None

# ------------------ LOGIN / REGISTER ------------------
def login_register():
    st.title("Weather Based Crop Recommendation System")
    st.markdown("Machine Learning Driven Decision Support")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user_id = validate_user(username, password)
            if user_id:
                st.session_state.user_id = user_id
                st.session_state.username = username
                st.rerun()
            else:
                st.error("Invalid username or password")

    with tab2:
        new_user = st.text_input("New Username")
        new_pass = st.text_input("New Password", type="password")

        if st.button("Register"):
            success = register_user(new_user, new_pass)
            if success:
                st.success("Registration successful. Please login.")
            else:
                st.error("Username already exists")

# ------------------ LOGOUT ------------------
def logout():
    st.session_state.user_id = None
    st.session_state.username = None
    st.rerun()

# ------------------ MAIN APP ------------------
if st.session_state.user_id is None:
    login_register()

else:
    st.markdown(
        f"""
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <h2>Weather Based Crop Recommendation Dashboard</h2>
                <p>Welcome, {st.session_state.username}</p>
            </div>
        </div>
        <hr>
        """,
        unsafe_allow_html=True
    )

    with st.sidebar:
        st.markdown("### Navigation")
        page = st.radio(
            "",
            ["Home", "Predict", "Result Visualization", "Data Analysis", "Logs"]
        )
        st.markdown("---")
        st.button("Logout", on_click=logout)

    if page == "Home":
        home.show()

    elif page == "Predict":
        predict.show(models, metrics, le, X.columns)

    elif page == "Result Visualization":
        result_visualization.show(models, metrics, le, X)

    elif page == "Data Analysis":
        data_analysis.main()

    elif page == "Logs":
        logs.show_logs()
