import streamlit as st
import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)

import pandas as pd
from src.predict import predict_score


# Encoding Maping 

level_map = {
    "Low" : 0,
    "Medium" : 1,
    "High" : 2
}

yes_no_map = {
    "No" : 0,
    "Yes" : 1
}

gender_map = {
    "Male" : 1,
    "Female" : 0
}

school_map = {
    "Public": 0,
    "Private" : 1
}

education_map = {
    "High School": 0,
    "College": 1,
    "Postgraduate": 2
}

distance_map = {
    "Near": 0,
    "Moderate": 1,
    "Far": 2
}

st.set_page_config(

    page_title = "Student Score Prediction",
    page_icon = "🎓",
    layout = "wide"
)

st.title("🎓 Student Performance Prediction")

st.success("✅ Best Model : Linear Regression (R² = 0.7709)")

st.header("📝 Enter Student Details")

st.markdown("""
This Application Predict the Student **Exam Score**
Using  a Trained **Linear Regression Model** Model.
""")


st.write("Predict Student Exam Score using Machine Learning")

st.sidebar.title("About")

st.sidebar.info(
    """
Model :
Linear Regression

R2 Score :
0.7709

Developer : 
Jatinsinh Solanki
"""
)

col1, col2 = st.columns(2)

with col1:
    
    hours_studied = st.number_input(

        "Hours Studied",
        min_value = 0,
        max_value = 50,
        value = 20
    )

    attendance = st.number_input(
        "Attedance (%)",
        min_value = 0,
        max_value = 100,
        value = 80
    )

    sleep_hours = st.number_input(
        "Sleep Hours",
        min_value = 0,
        max_value = 12,
        value = 8
    )

    previous_score = st.number_input(
        "Previous Score",
        min_value = 0,
        max_value = 100,
        value = 75
    )

    tutoring_sessions = st.number_input(
        "Tutoring Sessions",
        min_value = 0,
        max_value = 10,
        value = 2
    )

    physical_activity = st.number_input(
        "Physical Activity",
        min_value=0,
        max_value=10,
        value=3
    )
    
    extracurricular = st.selectbox(
        "Extracurricular Activities",
        ["No", "Yes"]
    )

    family_income = st.selectbox(
        "Family Income",
        ["Low", "Medium", "High"]
    )

    parental_education = st.selectbox(
        "Parental Education Level",
        ["High School", "College", "Postgraduate"]
    )

with col2:

    parental_involvement = st.selectbox(
        "Parental Involvement",
        ["Low", "Medium", "High"]
    )

    access_to_resources = st.selectbox(
        "Access to Resources",
        ["Low", "Medium", "High"]
    )

    motivation_level = st.selectbox(
        "Motivation Level",
        ["Low", "Medium", "High"]
    )

    teacher_quality = st.selectbox(
        "Teacher Quality",
        ["Low", "Medium", "High"]
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    internet_access = st.selectbox(
        "Internet Access",
        ["No", "Yes"]
    )

    school_type = st.selectbox(
        "School Type",
        ["Public", "Private"]
    )

    peer_influence = st.selectbox(
        "Peer Influence",
        ["Low", "Medium", "High"]
    )

    learning_disabilities = st.selectbox(
        "Learning Disabilities",
        ["No", "Yes"]
    )

    distance_from_home = st.selectbox(
        "Distance From Home",
        ["Near", "Moderate", "Far"]
    )


predict = st.button(
    "🚀 Predict Exam Score",
     use_container_width=True,
     )

if predict:

    input_df = pd.DataFrame({

        "Hours_Studied": [hours_studied],
        "Attendance": [attendance],
        "Parental_Involvement": [level_map[parental_involvement]],
        "Access_to_Resources": [level_map[access_to_resources]],
        "Extracurricular_Activities": [yes_no_map[extracurricular]],
        "Sleep_Hours": [sleep_hours],
        "Previous_Scores": [previous_score],
        "Motivation_Level": [level_map[motivation_level]],
        "Internet_Access": [yes_no_map[internet_access]],
        "Tutoring_Sessions": [tutoring_sessions],
        "Family_Income": [level_map[family_income]],
        "Teacher_Quality": [level_map[teacher_quality]],
        "School_Type": [school_map[school_type]],
        "Peer_Influence": [level_map[peer_influence]],
        "Physical_Activity": [physical_activity],
        "Learning_Disabilities": [yes_no_map[learning_disabilities]],
        "Parental_Education_Level": [education_map[parental_education]],
        "Distance_from_Home": [distance_map[distance_from_home]],
        "Gender": [gender_map[gender]]
    })

    prediction = predict_score(input_df)

    st.subheader("📊 Prediction Result")

    st.metric(
        label="Predicted Exam Score",
        value=f"{prediction:.2f}"
    )

    if prediction >= 80:

        st.balloons()
        st.success("🎉 Excellent Performance!")

    elif prediction >= 60:

        st.info("👍 Good Performance!")

    else:

        st.warning("📚 Needs Improvement!")


    st.markdown("---")
    st.caption(
    "Developed by Jatinsinh Solanki | Machine Learning Project | 2026"
)

