import pandas as pd
from rapidfuzz import process
import os

csv_path = os.path.join(
    os.path.dirname(__file__),
    "medicine_db.csv"
)

df = pd.read_csv(csv_path)

medicine_list = df["medicine_name"].tolist()

def find_medicine(text):
    return process.extractOne(text, medicine_list)