"""
Execute all data cleaning scripts to generate cleaned datasets.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from code.clean_global_crisis import clean_global_crisis_data
from code.clean_bank_aggregates import clean_bank_aggregates
from code.clean_fdic_banks import clean_fdic_banks

if __name__ == '__main__':
    print("=" * 60)
    print("Starting data cleaning pipeline...")
    print("=" * 60)
    
    print("\n[1/3] Cleaning Global Crisis Data...")
    clean_global_crisis_data()
    
    print("\n[2/3] Cleaning Bank Aggregates...")
    clean_bank_aggregates()
    
    print("\n[3/3] Cleaning FDIC Failed Banks...")
    clean_fdic_banks()
    
    print("\n" + "=" * 60)
    print("All datasets cleaned successfully!")
    print("=" * 60)

