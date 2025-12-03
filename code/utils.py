"""
Utility functions for data cleaning pipeline.
Reusable helpers for column naming, date parsing, validation, and logging.
"""
import re
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert column names to snake_case, remove special characters.
    
    Args:
        df: Input dataframe
        
    Returns:
        DataFrame with cleaned column names
    """
    df = df.copy()
    
    def to_snake_case(name: str) -> str:
        # Replace spaces and special chars with underscores
        name = re.sub(r'[^\w\s]', '_', str(name))
        # Convert to lowercase
        name = name.lower()
        # Replace multiple underscores with single
        name = re.sub(r'_+', '_', name)
        # Remove leading/trailing underscores
        name = name.strip('_')
        # Replace spaces with underscores
        name = name.replace(' ', '_')
        return name
    
    df.columns = [to_snake_case(col) for col in df.columns]
    return df


def parse_dates_safe(
    df: pd.DataFrame, 
    date_columns: List[str],
    date_format: Optional[str] = None
) -> pd.DataFrame:
    """
    Parse date columns with error handling.
    Tries multiple date formats if format not specified.
    
    Args:
        df: Input dataframe
        date_columns: List of column names to parse as dates
        date_format: Optional specific format string
        
    Returns:
        DataFrame with parsed date columns
    """
    df = df.copy()
    
    for col in date_columns:
        if col not in df.columns:
            continue
            
        if date_format:
            df[col] = pd.to_datetime(df[col], format=date_format, errors='coerce')
        else:
            # Try common formats
            df[col] = pd.to_datetime(df[col], errors='coerce', infer_datetime_format=True)
    
    return df


def log_shape_change(
    df_before: pd.DataFrame,
    df_after: pd.DataFrame,
    operation: str = "transformation"
) -> None:
    """
    Log shape changes during transformations.
    
    Args:
        df_before: DataFrame before transformation
        df_after: DataFrame after transformation
        operation: Description of the operation
    """
    rows_before, cols_before = df_before.shape
    rows_after, cols_after = df_after.shape
    
    print(f"{operation}: {rows_before} rows x {cols_before} cols -> {rows_after} rows x {cols_after} cols")


def validate_schema(
    df: pd.DataFrame,
    expected_columns: List[str],
    expected_dtypes: Optional[Dict[str, type]] = None
) -> bool:
    """
    Validate that dataframe has expected columns and optionally dtypes.
    
    Args:
        df: DataFrame to validate
        expected_columns: List of required column names
        expected_dtypes: Optional dict mapping column names to expected types
        
    Returns:
        True if validation passes
        
    Raises:
        AssertionError if validation fails
    """
    missing_cols = set(expected_columns) - set(df.columns)
    assert len(missing_cols) == 0, f"Missing columns: {missing_cols}"
    
    if expected_dtypes:
        for col, expected_type in expected_dtypes.items():
            if col in df.columns:
                actual_type = df[col].dtype
                assert pd.api.types.is_dtype_equal(actual_type, expected_type), \
                    f"Column {col}: expected {expected_type}, got {actual_type}"
    
    return True


def check_completeness(
    df: pd.DataFrame,
    required_fields: List[str],
    allow_nulls: bool = False
) -> bool:
    """
    Check that required fields have no nulls (unless allowed).
    
    Args:
        df: DataFrame to check
        required_fields: List of column names that must be non-null
        allow_nulls: If True, only warn instead of assert
        
    Returns:
        True if validation passes
        
    Raises:
        AssertionError if validation fails and allow_nulls=False
    """
    for field in required_fields:
        if field not in df.columns:
            if not allow_nulls:
                raise AssertionError(f"Required field {field} not found in dataframe")
            continue
            
        null_count = df[field].isna().sum()
        null_pct = (null_count / len(df)) * 100
        
        if null_count > 0:
            msg = f"Field {field}: {null_count} nulls ({null_pct:.2f}%)"
            if allow_nulls:
                print(f"WARNING: {msg}")
            else:
                raise AssertionError(f"{msg} - required field cannot have nulls")
    
    return True


def validate_ranges(
    df: pd.DataFrame,
    range_checks: Dict[str, Tuple[Optional[float], Optional[float]]]
) -> bool:
    """
    Validate that numeric columns are within expected ranges.
    
    Args:
        df: DataFrame to validate
        range_checks: Dict mapping column names to (min, max) tuples.
                     Use None for unbounded min/max.
        
    Returns:
        True if validation passes
        
    Raises:
        AssertionError if validation fails
    """
    for col, (min_val, max_val) in range_checks.items():
        if col not in df.columns:
            continue
            
        if min_val is not None:
            actual_min = df[col].min()
            assert actual_min >= min_val, \
                f"Column {col}: min value {actual_min} < expected min {min_val}"
        
        if max_val is not None:
            actual_max = df[col].max()
            assert actual_max <= max_val, \
                f"Column {col}: max value {actual_max} > expected max {max_val}"
    
    return True


def remove_duplicates_safe(
    df: pd.DataFrame,
    subset: Optional[List[str]] = None,
    keep: str = 'first'
) -> pd.DataFrame:
    """
    Remove duplicate rows with logging.
    
    Args:
        df: Input dataframe
        subset: Columns to consider for duplicates (None = all columns)
        keep: Which duplicates to keep ('first', 'last', False)
        
    Returns:
        DataFrame with duplicates removed
    """
    df = df.copy()
    rows_before = len(df)
    
    df = df.drop_duplicates(subset=subset, keep=keep)
    rows_after = len(df)
    
    if rows_before != rows_after:
        print(f"Removed {rows_before - rows_after} duplicate rows")
    
    return df


def coerce_numeric(
    df: pd.DataFrame,
    columns: List[str],
    remove_currency: bool = True
) -> pd.DataFrame:
    """
    Coerce columns to numeric, handling currency symbols and percentages.
    
    Args:
        df: Input dataframe
        columns: List of column names to coerce
        remove_currency: If True, remove $, commas, and % symbols
        
    Returns:
        DataFrame with coerced numeric columns
    """
    df = df.copy()
    
    for col in columns:
        if col not in df.columns:
            continue
            
        if remove_currency:
            # Remove currency symbols, commas, and percentage signs
            df[col] = df[col].astype(str).str.replace(r'[\$,\%]', '', regex=True)
        
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    return df

