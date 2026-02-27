import pandas as pd
import os
from pathlib import Path

def load_inputs():
    """
    Load all CSV/Excel files from the INPUTS folder into a dictionary of DataFrames.

    Returns:
    dict: A dictionary where keys are file names (without extension) and values are DataFrames.
    """

    script_dir = Path(__file__).parent

    full_path = script_dir / "INPUTS"

    data = {}

    for file in full_path.glob("*.csv"):
        df_name = file.stem  # Get the file name without extension
        data[df_name] = pd.read_csv(file)

    for file in full_path.glob("*.xlsx"):
        df_name = file.stem  # Get the file name without extension
        data[df_name] = pd.read_excel(file)

    for file in full_path.glob("*.xls"):
        df_name = file.stem  # Get the file name without extension
        data[df_name] = pd.read_excel(file)

    return data

excelfiles = load_inputs()

print(excelfiles)