"""
Clean FDIC failed banks dataset.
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

INPUT_FILE = 'original_datasets/FDIC Failed Bank List (US).csv'
OUTPUT_FILE = 'clean_data/fdic_failed_banks.csv'


def parse_closing_date(date_str: str) -> pd.Timestamp:
    """Parse date in format DD-MMM-YY."""
    if pd.isna(date_str):
        return pd.NaT
    try:
        date = pd.to_datetime(date_str, format='%d-%b-%y', errors='coerce')
        if pd.isna(date):
            date = pd.to_datetime(date_str, errors='coerce')
        return date
    except:
        return pd.NaT


def clean_fdic_banks() -> pd.DataFrame:
    """Clean FDIC failed banks data."""
    # Load with encoding handling
    try:
        df_raw = pd.read_csv(INPUT_FILE, encoding='utf-8')
    except UnicodeDecodeError:
        try:
            df_raw = pd.read_csv(INPUT_FILE, encoding='latin-1')
        except:
            df_raw = pd.read_csv(INPUT_FILE, encoding='cp1252')
    
    print(f"Loaded: {df_raw.shape}")
    
    df_clean = df_raw.copy()
    
    # Fix column names - remove non-breaking spaces
    df_clean.columns = [col.strip().replace('\xa0', '') for col in df_clean.columns]
    
    # Clean column names
    df_clean = clean_column_names(df_clean)
    
    # Parse closing date
    closing_date_col = [col for col in df_clean.columns if 'closing' in col.lower() and 'date' in col.lower()][0]
    df_clean[closing_date_col] = df_clean[closing_date_col].apply(parse_closing_date)
    df_clean = df_clean.rename(columns={closing_date_col: 'closing_date'})
    
    # Standardize state codes
    if 'state' in df_clean.columns:
        df_clean['state'] = df_clean['state'].astype(str).str.upper().str.strip()
    
    # Standardize string columns
    string_cols = ['bank_name', 'city', 'acquiring_institution']
    for col in string_cols:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].astype(str).str.strip()
    
    # Convert cert and fund to integers
    if 'cert' in df_clean.columns:
        df_clean['cert'] = pd.to_numeric(df_clean['cert'], errors='coerce').astype('Int64')
    if 'fund' in df_clean.columns:
        df_clean['fund'] = pd.to_numeric(df_clean['fund'], errors='coerce').astype('Int64')
    
    # Remove duplicates
    df_clean = remove_duplicates_safe(df_clean, subset=['bank_name', 'closing_date', 'cert'])
    
    # Validate
    validate_schema(df_clean, ['bank_name', 'closing_date'])
    assert pd.api.types.is_datetime64_any_dtype(df_clean['closing_date']), "Closing date should be datetime"
    check_completeness(df_clean, ['bank_name', 'closing_date', 'state', 'cert'])
    
    date_min = pd.Timestamp('2000-01-01')
    date_max = pd.Timestamp('2025-12-31')
    validate_ranges(df_clean, {'closing_date': (date_min, date_max)})
    
    if 'state' in df_clean.columns:
        assert df_clean['state'].str.len().min() == 2, "State codes should be 2 letters"
    
    # Save
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_clean.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    
    log_shape_change(df_raw, df_clean, "Final")
    print(f"[OK] Saved to {OUTPUT_FILE}")
    
    return df_clean


if __name__ == '__main__':
    clean_fdic_banks()

