"""
Lab 1: Handling Missing Data in Titanic Dataset

In this lab, you will learn how to detect, handle, and 
impute missing values in the Titanic dataset. 
The dataset contains passenger information such 
as age, fare, class, and survival status. Several 
columns (e.g., Age, Cabin, Embarked) contain 
missing values, which can negatively affect 
machine learning models if left untreated. 
The goal is to build a reproducible Python 
script that identifies missing data, applies 
appropriate imputation strategies, and saves a 
cleaned dataset for further analysis.

------------------------------------------------
This script demonstrates how to:
1. Load the Titanic dataset using Pandas.
2. Inspect the dataset for missing values.
3. Apply imputation strategies (median, mode).
4. Drop columns with excessive missingness.
5. Save the cleaned dataset for downstream tasks.

Author: AI ALCHEMYHUB
Date: June 3, 2026
"""

import pandas as pd
from sklearn.impute import SimpleImputer
from colorama import Fore, Style, init

# Initialize Colorama for cross-platform support
init(autoreset=True)


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Load the Titanic dataset from a CSV file.

    Parameters
    ----------
    file_path : str
        Path to the Titanic CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset as a Pandas DataFrame.
    """
    print(Fore.CYAN + "📂 Loading dataset from:", file_path)
    df = pd.read_csv(file_path)
    print(Fore.GREEN + f"✅ Dataset loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns.")
    return df


def inspect_missing_values(df: pd.DataFrame) -> None:
    """
    Print summary of missing values in the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        Titanic dataset.

    Returns
    -------
    None
    """
    print(Fore.YELLOW + "\n🔍 Inspecting missing values...")
    print(df.isnull().sum())


def impute_age(df: pd.DataFrame) -> pd.DataFrame:
    """
    Impute missing Age values using the median strategy.

    Parameters
    ----------
    df : pd.DataFrame
        Titanic dataset.

    Returns
    -------
    pd.DataFrame
        Dataset with imputed Age values.
    """
    print(Fore.CYAN + "\n🛠 Imputing missing Age values with median...")
    imputer = SimpleImputer(strategy="median")
    df["Age"] = imputer.fit_transform(df[["Age"]])
    print(Fore.GREEN + "✅ Age column imputed successfully.")
    return df


def impute_embarked(df: pd.DataFrame) -> pd.DataFrame:
    """
    Impute missing Embarked values using the mode strategy.

    Parameters
    ----------
    df : pd.DataFrame
        Titanic dataset.

    Returns
    -------
    pd.DataFrame
        Dataset with imputed Embarked values.
    """
    print(Fore.CYAN + "\n🛠 Imputing missing Embarked values with mode...")
    mode_value = df["Embarked"].mode()[0]
    df["Embarked"].fillna(mode_value, inplace=True)
    print(Fore.GREEN + f"✅ Embarked column imputed successfully with mode value: {mode_value}")
    return df


def drop_cabin(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop the Cabin column due to excessive missing values.

    Parameters
    ----------
    df : pd.DataFrame
        Titanic dataset.

    Returns
    -------
    pd.DataFrame
        Dataset without the Cabin column.
    """
    print(Fore.CYAN + "\n🛠 Dropping Cabin column due to excessive missing values...")
    df = df.drop(columns=["Cabin"])
    print(Fore.GREEN + "✅ Cabin column dropped successfully.")
    return df


def save_cleaned_dataset(df: pd.DataFrame, output_path: str) -> None:
    """
    Save the cleaned dataset to a CSV file.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned Titanic dataset.
    output_path : str
        Path to save the cleaned dataset.

    Returns
    -------
    None
    """
    df.to_csv(output_path, index=False)
    print(Fore.GREEN + f"\n💾 Cleaned dataset saved to {output_path}")


if __name__ == "__main__":
    print(Fore.MAGENTA + Style.BRIGHT + "\n🚀 Starting Lab 1: Handling Missing Data in Titanic Dataset...\n")

    # Step 1: Load dataset
    dataset = load_dataset("../datasets/titanic.csv")

    # Step 2: Inspect missing values
    inspect_missing_values(dataset)

    # Step 3: Apply imputations
    dataset = impute_age(dataset)
    dataset = impute_embarked(dataset)

    # Step 4: Drop Cabin column
    dataset = drop_cabin(dataset)

    # Step 5: Save cleaned dataset
    save_cleaned_dataset(dataset, "../datasets/titanic_clean.csv")

    print(Fore.MAGENTA + Style.BRIGHT + "\n🎉 Lab 1 completed successfully! Titanic dataset is now cleaned and ready for visualization.\n")
 
