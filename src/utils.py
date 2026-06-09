import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA_DIR = ROOT / "data"
MODELS_DIR = ROOT / "models"
OUTPUTS_DIR = ROOT / "outputs"


def load_csv(filename: str, **kwargs) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / filename, **kwargs)


def save_csv(df: pd.DataFrame, filename: str, index: bool = False) -> None:
    OUTPUTS_DIR.mkdir(exist_ok=True)
    df.to_csv(OUTPUTS_DIR / filename, index=index)


def describe_df(df: pd.DataFrame) -> None:
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"\nNull counts:\n{df.isnull().sum()}")
    print(f"\nDtypes:\n{df.dtypes}")
