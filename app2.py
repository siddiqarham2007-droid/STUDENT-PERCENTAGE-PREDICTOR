import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('pipe.pkl')

# Page config
st.set_page_config(page_title="Student Performance Predictor", layout="wide")

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
h1 {
    color: #2c3e50;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🎓 Student Performance Predictor")
st.markdown("### Predict student academic performance using Machine Learning")

st.write("---")

# Sidebar
st.sidebar.header("📌 About")
st.sidebar.info("""
This app predicts a student's final percentage based on academic and personal factors.
""")

# Form
with st.form("prediction_form"):

    st.header("📘 Academic Details")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("🎂 Age", 10, 25, 16)
        student_class = st.selectbox("🏫 Class", ["9", "10", "11", "12"])
        study_hours = st.number_input("📚 Study Hours Per Day", 0.0, 8.0, 3.5)
        attendance = st.slider("📊 Attendance %", 0, 100, 80)

    with col2:
        math_score = st.number_input("➗ Math Score", 0, 100, 70)
        science_score = st.number_input("🔬 Science Score", 0, 100, 70)
        english_score = st.number_input("📖 English Score", 0, 100, 70)
        previous_score = st.number_input("📈 Previous Year Score", 0, 100, 70)

    st.write("---")

    st.header("👤 Personal Details")

    col3, col4 = st.columns(2)

    with col3:
        gender = st.selectbox("👤 Gender", ["Male", "Female"])
        parent_edu = st.selectbox("🎓 Parental Education",
                                 ["High School", "Graduate", "Postgraduate"])

    with col4:
        internet = st.selectbox("🌐 Internet Access", ["Yes", "No"])
        activities = st.selectbox("⚽ Extracurricular Activities", ["Yes", "No"])
        performance = st.selectbox("📊 Performance Level",['Poor','Average','Good','Excellent']
)
    submitted = st.form_submit_button("🚀 Predict")

# Prediction
if submitted:

    input_data = pd.DataFrame({
        'Age': [age],
        'Gender': [gender],
        'Class': [student_class],
        'Study_Hours_Per_Day': [study_hours],
        'Attendance_Percentage': [attendance],
        'Parental_Education': [parent_edu],
        'Internet_Access': [internet],
        'Extracurricular_Activities': [activities],
        'Math_Score': [math_score],
        'Science_Score': [science_score],
        'English_Score': [english_score],
        'Previous_Year_Score': [previous_score],
        'Performance_Level': [performance]
    })

    prediction = model.predict(input_data)[0]

    st.write("---")
    st.subheader("📊 Prediction Result")

    # Score display
    st.success(f"🎯 Predicted Final Percentage: {prediction:.2f}%")

    # Performance label
    if prediction >= 80:
        st.success("🌟 Excellent Performance")
    elif prediction >= 60:
        st.warning("👍 Good Performance")
    else:
        st.error("⚠️ Needs Improvement")
