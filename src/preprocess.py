import pandas as pd 
import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)


def preprocess_data(df):

    """
    preprocessing the student performance 
    
    step 1 : Handling the missing value 
    step 2 : Encoding the categorical feature
    
    """

    df = df.copy()

    # --- Step 1: Filling the missing values ---

    df["Teacher_Quality"] = df["Teacher_Quality"].fillna(df["Teacher_Quality"].mode()[0])

    df["Parental_Education_Level"] = df["Parental_Education_Level"].fillna(df["Parental_Education_Level"].mode()[0])

    df["Distance_from_Home"] = df["Distance_from_Home"].fillna(df["Distance_from_Home"].mode()[0])


    # --- Step 2: Dictionaries ---

    # Low / Medium / High
    level_map = {
        "Low": 0,
        "Medium": 1,
        "High": 2
    }

    # Yes / No
    yes_no_map = {
        "No": 0,
        "Yes": 1
    }

    # Gender
    gender_map = {
        "Female": 0,
        "Male": 1
    }

    # School Type
    school_map = {
        "Public": 0,
        "Private": 1
    }

    # Distance
    distance_map = {
        "Near": 0,
        "Moderate": 1,
        "Far": 2
    }

    education_map = {
        "High School": 0,
        "College": 1,
        "Postgraduate": 2
    }

    # Peer Influence (Negative / Neutral / Positive)
    peer_map = {
        "Negative": 0,
        "Neutral": 1,
        "Positive": 2
    }

    # --- Step 3: Mapping ---

    if df["Parental_Involvement"].dtype == 'object':
        df["Parental_Involvement"] = df["Parental_Involvement"].map(level_map)

    if df["Access_to_Resources"].dtype == 'object':
        df["Access_to_Resources"] = df["Access_to_Resources"].map(level_map)

    if df["Extracurricular_Activities"].dtype == 'object':
        df["Extracurricular_Activities"] = df["Extracurricular_Activities"].map(yes_no_map)

    if df["Motivation_Level"].dtype == 'object':
        df["Motivation_Level"] = df["Motivation_Level"].map(level_map)

    if df["Internet_Access"].dtype == 'object':
        df["Internet_Access"] = df["Internet_Access"].map(yes_no_map)

    if df["Family_Income"].dtype == 'object':
        df["Family_Income"] = df["Family_Income"].map(level_map)

    if df["Teacher_Quality"].dtype == 'object':
        df["Teacher_Quality"] = df["Teacher_Quality"].map(level_map)

    if df["School_Type"].dtype == 'object':
        df["School_Type"] = df["School_Type"].map(school_map)

    if df["Peer_Influence"].dtype == 'object':
        df["Peer_Influence"] = df["Peer_Influence"].map(peer_map)

    if df["Learning_Disabilities"].dtype == 'object':
        df["Learning_Disabilities"] = df["Learning_Disabilities"].map(yes_no_map)

    if df["Parental_Education_Level"].dtype == 'object':
        df["Parental_Education_Level"] = df["Parental_Education_Level"].map(education_map)

    if df["Distance_from_Home"].dtype == 'object':
        df["Distance_from_Home"] = df["Distance_from_Home"].map(distance_map)

    if df["Gender"].dtype == 'object':
        df["Gender"] = df["Gender"].map(gender_map)

    # Backup fillna 
    df = df.fillna(0)

    return df