import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "superstore.csv")

CLEAN_DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned", "cleaned_superstore.csv")

LOG_PATH = os.path.join(BASE_DIR, "logs", "etl.log")