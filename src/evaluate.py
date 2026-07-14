import numpy as np
import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)

from sklearn.metrics import(
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

def evaluated_model(model, x_train, x_test, y_train, y_test):

    """
    Evaluated Train Regression model
    """

    y_pred = model.predict(x_test)


    results = {

        "MAE" : mean_absolute_error(y_test, y_pred),
        "MSE" : mean_squared_error(y_test, y_pred),
        "RMSE" : np.sqrt(mean_squared_error(y_test, y_pred)),
        "R2" : r2_score(y_test, y_pred),
        "Training Score" : model.score(x_train, y_train),
        "Testing Score" : model.score(x_test, y_test)

    }

    return results