"""
Clean global crisis data dataset.
"""
import pandas as pd
import numpy as np
import os
import sys

# Add parent directory to path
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

INPUT_FILE = 'original_datasets/20160923_global_crisis_data.xlsx'
OUTPUT_FILE = 'clean_data/global_crisis_data.csv'


def clean_global_crisis_data() -> pd.DataFrame:
    """Clean global crisis data."""
    # Load raw data
    df_raw = pd.read_excel(INPUT_FILE)
    print(f"Loaded: {df_raw.shape}")
    
    # Start with copy
    df_clean = df_raw.copy()
    
    # Remove first row (metadata)
    first_row_all_x_or_nan = (
        df_clean.iloc[0].isna().sum() + 
        (df_clean.iloc[0] == 'x').sum()
    ) >= len(df_clean.columns) * 0.8
    
    if first_row_all_x_or_nan:
        df_clean = df_clean.iloc[1:].reset_index(drop=True)
        print(f"Removed metadata row")
    
    log_shape_change(df_raw, df_clean, "After removing metadata row")
    
    # Clean column names
    df_clean = clean_column_names(df_clean)
    
    # Shorten long column names
    column_rename_map = {
        'sovereign_external_debt_1_default_and_restructurings_1800_2012_does_not_include_defaults_on_wwi_debt_to_united_states_and_united_kingdom_and_post_1975_defaults_on_official_external_creditors': 'external_debt_default_1',
        'sovereign_external_debt_2_default_and_restructurings_1800_2012_does_not_include_defaults_on_wwi_debt_to_united_states_and_united_kingdom_but_includes_post_1975_defaults_on_official_external_creditors': 'external_debt_default_2',
        'inflation_annual_percentages_of_average_consumer_prices': 'inflation_annual_pct',
        'domestic_debt_notes_sources': 'domestic_debt_notes',
        'exch_primary_source_code': 'exch_source_code'
    }
    df_clean = df_clean.rename(columns=column_rename_map)
    
    # Convert Year to int
    rows_before = len(df_clean)
    df_clean = df_clean[df_clean['year'].notna()].copy()
    df_clean['year'] = df_clean['year'].astype(int)
    print(f"Dropped {rows_before - len(df_clean)} rows with missing Year")
    
    # Convert binary indicators
    binary_columns = [
        'banking_crisis', 'systemic_crisis', 'gold_standard',
        'domestic_debt_in_default', 'currency_crises', 'inflation_crises',
        'independence', 'external_debt_default_1', 'external_debt_default_2'
    ]
    
    for col in binary_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].replace('x', 1)
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce').fillna(0).astype(int)
    
    # Convert exchange rates to numeric
    exch_columns = ['exch_usd', 'exch_usd_alt1', 'exch_usd_alt2', 'exch_usd_alt3']
    for col in exch_columns:
        if col in df_clean.columns:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
    
    # Handle GDP_Weighted_default and '<' column
    if 'gdp_weighted_default' in df_clean.columns:
        df_clean['gdp_weighted_default'] = pd.to_numeric(
            df_clean['gdp_weighted_default'], errors='coerce'
        )
    
    if '<' in df_clean.columns:
        df_clean = df_clean.rename(columns={'<': 'gdp_weighted_default_flag'})
        if 'gdp_weighted_default_flag' in df_clean.columns:
            df_clean['gdp_weighted_default_flag'] = df_clean['gdp_weighted_default_flag'].replace('x', 1)
            df_clean['gdp_weighted_default_flag'] = pd.to_numeric(
                df_clean['gdp_weighted_default_flag'], errors='coerce'
            ).fillna(0).astype(int)
    
    # Remove duplicates
    df_clean = remove_duplicates_safe(df_clean, subset=['case', 'cc3', 'country', 'year'])
    
    # Validate
    validate_schema(df_clean, ['case', 'cc3', 'country', 'year'])
    assert pd.api.types.is_integer_dtype(df_clean['year']), "Year should be integer"
    check_completeness(df_clean, ['country', 'year'])
    validate_ranges(df_clean, {'year': (1800, 2020)})
    
    # Save
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_clean.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    
    log_shape_change(df_raw, df_clean, "Final")
    print(f"[OK] Saved to {OUTPUT_FILE}")
    
    return df_clean


if __name__ == '__main__':
    clean_global_crisis_data()

