import pandas as pd 

import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)

from src.train import train_model
from src.evaluate import evaluated_model

def compair_model(df):
    """
    Train and Compair multiple Regression Model
    """

    model_types = {

        "Linear Regression" : "linear",
        "Decision Tree" : "decision_tree",
        "Random Forest" : "random_forest",
        "Gradient Boosting" : "gradient_boosting"
    }

    results = []

    for model_name, model_type in model_types.items():

        model, x_train, x_test, y_train, y_test = train_model(
            df,
            model_type= model_type
        )

        metrics = evaluated_model(
            model,
            x_train,
            x_test,
            y_train,
            y_test
        )

        results.append({

            "Model": model_name,
            "MAE": round(metrics["MAE"], 4),
            "MSE": round(metrics["MSE"], 4),
            "RMSE": round(metrics["RMSE"], 4),
            "R2": round(metrics["R2"], 4),
            "Train Score": round(metrics["Training Score"], 4),
            "Test Score": round(metrics["Testing Score"], 4)

        })

    comparision_df = pd.DataFrame(results)

    comparision_df = comparision_df.sort_values(

        by = "R2",
        ascending= False
    ).reset_index(drop=True)

    comparision_df["Rank"] = comparision_df.index + 1

    cols = ["Rank"] + [ col for col in comparision_df.columns if col != "Rank"]

    comparision_df = comparision_df[cols]

    return comparision_df