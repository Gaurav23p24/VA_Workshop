"""
End-to-end tests for data cleaning pipeline.
"""
import pytest
import pandas as pd
import os
import sys

# Add parent directory to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

from code.clean_global_crisis import clean_global_crisis_data
from code.clean_bank_aggregates import clean_bank_aggregates
from code.clean_fdic_banks import clean_fdic_banks


class TestGlobalCrisisData:
    """Tests for global crisis data."""
    
    def test_pipeline_runs(self):
        """Test that cleaning pipeline runs without errors."""
        df = clean_global_crisis_data()
        assert df is not None
        assert len(df) > 0
    
    def test_output_file_exists(self):
        """Test that output file is created."""
        assert os.path.exists('clean_data/global_crisis_data.csv')
    
    def test_schema(self):
        """Test schema validation."""
        df = pd.read_csv('clean_data/global_crisis_data.csv')
        required_cols = ['case', 'cc3', 'country', 'year']
        for col in required_cols:
            assert col in df.columns, f"Missing required column: {col}"
    
    def test_completeness(self):
        """Test that critical fields are non-null."""
        df = pd.read_csv('clean_data/global_crisis_data.csv')
        assert df['country'].notna().all(), "Country has nulls"
        assert df['year'].notna().all(), "Year has nulls"
    
    def test_data_types(self):
        """Test data types."""
        df = pd.read_csv('clean_data/global_crisis_data.csv')
        assert pd.api.types.is_integer_dtype(df['year']), "Year should be integer"
    
    def test_reproducibility(self):
        """Test that same input produces same output."""
        df1 = clean_global_crisis_data()
        df2 = clean_global_crisis_data()
        pd.testing.assert_frame_equal(df1, df2)


class TestBankAggregates:
    """Tests for bank aggregates data."""
    
    def test_pipeline_runs(self):
        """Test that cleaning pipeline runs without errors."""
        df = clean_bank_aggregates()
        assert df is not None
        assert len(df) > 0
    
    def test_output_file_exists(self):
        """Test that output file is created."""
        assert os.path.exists('clean_data/bank_aggregates.csv')
    
    def test_schema(self):
        """Test schema validation."""
        df = pd.read_csv('clean_data/bank_aggregates.csv', parse_dates=['date'])
        assert 'date' in df.columns, "Missing date column"
        assert pd.api.types.is_datetime64_any_dtype(df['date']), "Date should be datetime"
    
    def test_completeness(self):
        """Test that critical fields are non-null."""
        df = pd.read_csv('clean_data/bank_aggregates.csv', parse_dates=['date'])
        assert df['date'].notna().all(), "Date has nulls"
    
    def test_temporal_order(self):
        """Test that dates are in chronological order."""
        df = pd.read_csv('clean_data/bank_aggregates.csv', parse_dates=['date'])
        assert df['date'].is_monotonic_increasing, "Dates should be sorted"


class TestFDICBanks:
    """Tests for FDIC failed banks data."""
    
    def test_pipeline_runs(self):
        """Test that cleaning pipeline runs without errors."""
        df = clean_fdic_banks()
        assert df is not None
        assert len(df) > 0
    
    def test_output_file_exists(self):
        """Test that output file is created."""
        assert os.path.exists('clean_data/fdic_failed_banks.csv')
    
    def test_schema(self):
        """Test schema validation."""
        df = pd.read_csv('clean_data/fdic_failed_banks.csv', parse_dates=['closing_date'])
        required_cols = ['bank_name', 'closing_date']
        for col in required_cols:
            assert col in df.columns, f"Missing required column: {col}"
    
    def test_completeness(self):
        """Test that critical fields are non-null."""
        df = pd.read_csv('clean_data/fdic_failed_banks.csv', parse_dates=['closing_date'])
        assert df['bank_name'].notna().all(), "Bank name has nulls"
        assert df['closing_date'].notna().all(), "Closing date has nulls"
    
    def test_state_codes(self):
        """Test that state codes are 2-letter uppercase."""
        df = pd.read_csv('clean_data/fdic_failed_banks.csv')
        if 'state' in df.columns:
            assert (df['state'].str.len() == 2).all(), "State codes should be 2 letters"
            assert df['state'].str.isupper().all(), "State codes should be uppercase"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

