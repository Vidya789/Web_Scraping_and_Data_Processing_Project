# Data Visualisation and Exploratory Analysis

import logging
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_PATH = Path("data/all_products.csv")
OUT_DIR = Path("reports/figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def load_data(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

def plot_nutriscore_distribution(df: pd.DataFrame, out_dir: Path):
    order = ["a","b","c","d","e"]
    plt.figure(figsize=(8,5))
    sns.countplot(x="nutriscore", data=df, order=order)
    plt.title("NutriScore distribution")
    plt.xlabel("NutriScore")
    plt.ylabel("Count")
    plt.tight_layout()
    p = out_dir / "nutriscore_distribution.png"
    plt.savefig(p, dpi=150)
    plt.close()
    logging.info("Saved %s", p)

def plot_energy_by_nutriscore(df: pd.DataFrame, out_dir: Path):
    plt.figure(figsize=(8,5))
    sns.boxplot(x="nutriscore", y="energy_100g", data=df, order=["a","b","c","d","e"])
    plt.title("Energy (kcal/100g) by NutriScore")
    plt.tight_layout()
    p = out_dir / "energy_by_nutriscore.png"
    plt.savefig(p, dpi=150)
    plt.close()
    logging.info("Saved %s", p)

def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
    df = load_data(DATA_PATH)
    logging.info("Loaded data shape: %s", df.shape)
    plot_nutriscore_distribution(df, OUT_DIR)
    plot_energy_by_nutriscore(df, OUT_DIR)

if __name__ == "__main__":
    main()

    
