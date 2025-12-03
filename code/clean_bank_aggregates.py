"""
Clean bank aggregates dataset.
"""
import pandas as pd
import numpy as np
import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

from utils import (
    clean_column_names,
    log_shape_change,
    validate_schema,
    check_completeness,
    validate_ranges,
    remove_duplicates_safe
)

INPUT_FILE = 'original_datasets/bank_aggregates.xlsx'
OUTPUT_FILE = 'clean_data/bank_aggregates.csv'


def clean_bank_aggregates() -> pd.DataFrame:
    """Clean bank aggregates data."""
    df_raw = pd.read_excel(INPUT_FILE)
    print(f"Loaded: {df_raw.shape}")
    
    df_clean = df_raw.copy()
    
    # Clean column names
    df_clean = clean_column_names(df_clean)
    
    # Handle problematic column names
    problematic_cols = [col for col in df_clean.columns if col in ['', ' ', ' .1', ' .2']]
    for col in problematic_cols:
        if col in df_clean.columns:
            if df_clean[col].isna().all():
                df_clean = df_clean.drop(columns=[col])
                print(f"Dropped empty column: '{col}'")
            else:
                new_name = f'unnamed_{col.strip().replace(" ", "_")}' if col.strip() else 'unnamed'
                df_clean = df_clean.rename(columns={col: new_name})
    
    # Verify and sort by date
    assert pd.api.types.is_datetime64_any_dtype(df_clean['date']), "Date column is not datetime"
    df_clean = df_clean.sort_values('date').reset_index(drop=True)
    
    # Ensure numeric columns are float64
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
    if 'date' in numeric_cols:
        numeric_cols.remove('date')
    for col in numeric_cols:
        if df_clean[col].dtype != 'float64':
            df_clean[col] = df_clean[col].astype('float64')
    
    # Remove duplicates
    df_clean = remove_duplicates_safe(df_clean, subset=['date'])
    
    # Validate
    validate_schema(df_clean, ['date'])
    check_completeness(df_clean, ['date'])
    
    date_min = pd.Timestamp('1990-01-01')
    date_max = pd.Timestamp('2025-01-01')
    assert df_clean['date'].min() >= date_min, f"Dates before {date_min} found"
    assert df_clean['date'].max() <= date_max, f"Dates after {date_max} found"
    
    # Save
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_clean.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    
    log_shape_change(df_raw, df_clean, "Final")
    print(f"[OK] Saved to {OUTPUT_FILE}")
    
    return df_clean


if __name__ == '__main__':
    clean_bank_aggregates()

