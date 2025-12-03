"""
Tests for utility functions.
"""
import pytest
import pandas as pd
import numpy as np
from code.utils import (
    clean_column_names,
    parse_dates_safe,
    log_shape_change,
    validate_schema,
    check_completeness,
    validate_ranges,
    remove_duplicates_safe,
    coerce_numeric
)


def test_clean_column_names():
    """Test column name cleaning to snake_case."""
    df = pd.DataFrame({
        'Bank Name': [1, 2],
        'Date (YYYY-MM-DD)': [1, 2],
        'Total Assets$': [1, 2]
    })
    
    df_clean = clean_column_names(df)
    
    assert 'bank_name' in df_clean.columns
    assert 'date_yyyy_mm_dd' in df_clean.columns
    assert 'total_assets' in df_clean.columns


def test_parse_dates_safe():
    """Test date parsing with error handling."""
    df = pd.DataFrame({
        'date': ['2020-01-01', '2020-02-01', 'invalid'],
        'value': [1, 2, 3]
    })
    
    df_parsed = parse_dates_safe(df, ['date'])
    
    assert pd.api.types.is_datetime64_any_dtype(df_parsed['date'])
    assert df_parsed['date'].isna().sum() == 1  # invalid date becomes NaT


def test_validate_schema():
    """Test schema validation."""
    df = pd.DataFrame({
        'col1': [1, 2, 3],
        'col2': ['a', 'b', 'c']
    })
    
    # Should pass
    validate_schema(df, ['col1', 'col2'])
    
    # Should fail
    with pytest.raises(AssertionError):
        validate_schema(df, ['col1', 'col2', 'col3'])


def test_check_completeness():
    """Test completeness checking."""
    df = pd.DataFrame({
        'required': [1, 2, 3],
        'optional': [1, None, 3]
    })
    
    # Should pass
    check_completeness(df, ['required'])
    
    # Should fail
    with pytest.raises(AssertionError):
        check_completeness(df, ['optional'])


def test_validate_ranges():
    """Test range validation."""
    df = pd.DataFrame({
        'value': [1, 2, 3, 4, 5]
    })
    
    # Should pass
    validate_ranges(df, {'value': (0, 10)})
    
    # Should fail
    with pytest.raises(AssertionError):
        validate_ranges(df, {'value': (0, 3)})


def test_remove_duplicates_safe():
    """Test duplicate removal with logging."""
    df = pd.DataFrame({
        'id': [1, 1, 2, 3],
        'value': [10, 10, 20, 30]
    })
    
    df_clean = remove_duplicates_safe(df)
    
    assert len(df_clean) == 3
    assert len(df) == 4


def test_coerce_numeric():
    """Test numeric coercion with currency removal."""
    df = pd.DataFrame({
        'amount': ['$1,000', '$2,500', '3000']
    })
    
    df_clean = coerce_numeric(df, ['amount'])
    
    assert df_clean['amount'].dtype in [np.float64, np.int64]
    assert df_clean['amount'].iloc[0] == 1000.0

