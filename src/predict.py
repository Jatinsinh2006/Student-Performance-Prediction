import os
import sys

root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)

from src.utils import load_model
from src.config import BEST_MODEL_NAME

def predict_score(input_data):
    """
    Predicting the Exam Score using the Saved Model
    """

    model = load_model(BEST_MODEL_NAME)

    prediction = model.predict(input_data)

    return prediction[0]