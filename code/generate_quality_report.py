"""
Generate data quality report for cleaned datasets.
"""
import pandas as pd
import os

def generate_quality_report():
    """Generate quality report for all cleaned datasets."""
    
    datasets = [
        ('Global Crisis Data', 'clean_data/global_crisis_data.csv'),
        ('Bank Aggregates', 'clean_data/bank_aggregates.csv'),
        ('FDIC Failed Banks', 'clean_data/fdic_failed_banks.csv')
    ]
    
    print("=" * 80)
    print("DATA QUALITY REPORT")
    print("=" * 80)
    
    for name, filepath in datasets:
        if not os.path.exists(filepath):
            print(f"\n{name}: File not found - {filepath}")
            continue
        
        print(f"\n{'=' * 80}")
        print(f"{name}")
        print(f"{'=' * 80}")
        
        # Load data
        if 'date' in pd.read_csv(filepath, nrows=1).columns:
            df = pd.read_csv(filepath, parse_dates=['date'])
        elif 'closing_date' in pd.read_csv(filepath, nrows=1).columns:
            df = pd.read_csv(filepath, parse_dates=['closing_date'])
        else:
            df = pd.read_csv(filepath)
        
        # Basic stats
        print(f"\nShape: {df.shape[0]} rows × {df.shape[1]} columns")
        
        # Completeness
        print(f"\nCompleteness (% non-null):")
        completeness = (df.notna().sum() / len(df) * 100).sort_values(ascending=False)
        for col, pct in completeness.items():
            if pct < 100:
                print(f"  {col}: {pct:.1f}%")
        
        # Data types
        print(f"\nData Types:")
        dtype_counts = df.dtypes.value_counts()
        for dtype, count in dtype_counts.items():
            print(f"  {dtype}: {count} columns")
        
        # Missing values summary
        missing = df.isnull().sum()
        total_missing = missing.sum()
        if total_missing > 0:
            print(f"\nTotal missing values: {total_missing:,}")
            print(f"Columns with missing values: {(missing > 0).sum()}")
        else:
            print(f"\nNo missing values")
        
        # Sample statistics for numeric columns
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            print(f"\nNumeric columns: {len(numeric_cols)}")
            print(f"Sample statistics (first 5 numeric columns):")
            for col in numeric_cols[:5]:
                col_data = df[col].dropna()
                if len(col_data) > 0:
                    print(f"  {col}:")
                    print(f"    Min: {col_data.min():.2f}, Max: {col_data.max():.2f}")
                    print(f"    Mean: {col_data.mean():.2f}, Median: {col_data.median():.2f}")
        
        # Date range if date column exists
        date_cols = [col for col in df.columns if 'date' in col.lower() or col == 'year']
        if date_cols:
            for col in date_cols:
                if col == 'year':
                    print(f"\nYear range: {df[col].min()} - {df[col].max()}")
                else:
                    print(f"\nDate range ({col}): {df[col].min()} - {df[col].max()}")
    
    print(f"\n{'=' * 80}")
    print("Report generated successfully")
    print(f"{'=' * 80}")


if __name__ == '__main__':
    generate_quality_report()

