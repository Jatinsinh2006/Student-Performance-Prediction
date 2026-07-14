import joblib
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
root_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

if root_dir not in sys.path:
    sys.path.append(root_dir)

def save_model(model, filename):
    """
    Saving the Trained Model
    """

    if "notebooks" in os.getcwd():
        filepath = os.path.join("..", "models", filename)

    else:
        filepath = os.path.join("models", filename)

    joblib.dump(model, filepath)

    print(f"Model Saved Successfully at : {filepath}")

def load_model(filename):
    """
    Loading the Saved Model 
    """

    if "notebooks" in os.getcwd():
        filepath = os.path.join("..", "models", filename)
        
    else:
        filepath = os.path.join("models", filename)

    model = joblib.load(filepath)

    return model