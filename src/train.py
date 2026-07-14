import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from src.config import (
    TARGET_COLUMN,
    TEST_SIZE,
    RANDOM_STATE,
    N_ESTIMATORS
)

def train_model(df, model_type="linear"):
    """
    Training the different Regression model

    model_type : str,
    linear
    decision_tree,
    random_forest,
    gradient_boosting
    """

    x = df.drop(TARGET_COLUMN,axis=1)
    y = df[TARGET_COLUMN]

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size= TEST_SIZE,
        random_state= RANDOM_STATE
    )

    if model_type == "linear":
        model = LinearRegression()
    
    elif model_type == "decision_tree":
        model = DecisionTreeRegressor(random_state= RANDOM_STATE)

    elif model_type == "random_forest":
        model = RandomForestRegressor(
            n_estimators= N_ESTIMATORS,
            random_state= RANDOM_STATE
        )

    elif model_type == "gradient_boosting":
        model = GradientBoostingRegressor(random_state= RANDOM_STATE)


    else:
        raise ValueError("Invalid Model_type")

    model.fit(x_train,y_train)

    return model, x_train, x_test, y_train, y_test