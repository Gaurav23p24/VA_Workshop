# Data Cleaning Plan

## Overview
Systematic cleaning and preprocessing of 3 financial datasets with rigorous validation and reproducibility.

**Datasets:**
1. `20160923_global_crisis_data.xlsx` - Global crisis data
2. `bank_aggregates.xlsx` - Bank aggregate statistics
3. `FDIC Failed Bank List (US).csv` - US bank failure records

**Output:** Cleaned CSVs in `clean_data/` folder

---

## Phase 0: Setup & Infrastructure

### Objectives
- Prepare environment and tools
- Establish validation framework
- Create folder structure

### Tasks
1. **Environment Setup**
   - Create `code/` folder for notebooks
   - Create `clean_data/` folder for outputs
   - Verify pandas, numpy, pytest installed
   - Set up Jupyter environment

2. **Validation Framework**
   - Create `tests/` folder
   - Define reusable validation functions:
     - Schema validator (columns, dtypes, ranges)
     - Completeness checker (required fields)
     - Statistical sanity checks
     - Shape change logger

3. **Utilities Module**
   - Create `code/utils.py` with:
     - Standard column name cleaner (to snake_case)
     - Date parser with error handling
     - Shape change logger
     - Type coercion helpers

### Deliverables
- Folder structure: `code/`, `clean_data/`, `tests/`
- `code/utils.py` with helper functions
- `tests/test_utils.py` with basic tests

---

## Phase 1: Global Crisis Data

### Dataset: `20160923_global_crisis_data.xlsx`

### Notebook: `code/01_global_crisis_data.ipynb`

#### Step 1: Inspect
- Load raw data, check shape and memory usage
- Display first/last rows, sample data
- Identify:
  - Column names and types
  - Missing value patterns
  - Date columns and formats
  - Duplicate rows
  - Outliers/impossible values
  - Encoding issues

#### Step 2: Clean
- **Column Names**: Convert to snake_case, remove special chars
- **Data Types**:
  - Dates → datetime (handle multiple formats)
  - Numerics → float/int (handle currency, percentages)
  - Categorical → string
- **Missing Values**: Document strategy per column
  - Drop if <5% missing and not critical
  - Impute with median/mean if numeric
  - Flag with indicator if business-critical
  - Document why each decision
- **Duplicates**: Remove unless represent distinct events
- **Validation**: Check date ranges, numeric bounds
- **Shape Logging**: `print(f"{len(df_raw)} → {len(df_clean)}")`

#### Step 3: Validate
- Schema: Column names match expected, dtypes correct
- Completeness: Required fields have no nulls
- Ranges: Dates logical, values within bounds
- Statistical: Distributions reasonable, no impossible values
- Assertions: Fail fast on violations

#### Step 4: Output
- Save to `clean_data/global_crisis_data.csv`
- Log transformation summary
- Document assumptions in notebook

---

## Phase 2: Bank Aggregates

### Dataset: `bank_aggregates.xlsx`

### Notebook: `code/02_bank_aggregates.ipynb`

#### Step 1: Inspect
- Load raw data (check for multiple sheets)
- Display structure, sample data
- Identify:
  - Column names and types
  - Missing value patterns
  - Date columns and formats
  - Duplicate rows
  - Aggregation levels (bank-level, time-series, etc.)
  - Outliers/impossible values

#### Step 2: Clean
- **Column Names**: Convert to snake_case
- **Data Types**:
  - Dates → datetime
  - Financial metrics → float (handle currency symbols)
  - Identifiers → string
- **Missing Values**: Document strategy
  - Financial aggregates: May have structural zeros (document)
  - Time-series gaps: Interpolate or flag
- **Duplicates**: Remove unless distinct aggregations
- **Validation**: Check financial metric ranges (non-negative where applicable)
- **Shape Logging**: Track row/column changes

#### Step 3: Validate
- Schema: Expected columns and types
- Completeness: Critical fields non-null
- Ranges: Financial values within expected bounds
- Statistical: Aggregates sum correctly, no negative balances
- Cross-checks: If time-series, check temporal consistency

#### Step 4: Output
- Save to `clean_data/bank_aggregates.csv`
- Log transformation summary
- Document assumptions

---

## Phase 3: FDIC Failed Bank List

### Dataset: `FDIC Failed Bank List (US).csv`

### Notebook: `code/03_fdic_failed_banks.ipynb`

#### Step 1: Inspect
- Load raw CSV (check encoding: UTF-8, Latin-1, etc.)
- Display structure, sample data
- Identify:
  - Column names and types
  - Missing value patterns
  - Date columns (failure dates, etc.)
  - Duplicate rows
  - Bank identifiers and formats
  - Location data (states, cities)

#### Step 2: Clean
- **Column Names**: Convert to snake_case
- **Data Types**:
  - Failure dates → datetime
  - Bank identifiers → string
  - Financial amounts → float
  - Locations → string (standardize state codes)
- **Missing Values**: Document strategy
  - Failure dates: Critical, must not be null
  - Bank names: Critical, must not be null
  - Other fields: Document imputation/drop decision
- **Duplicates**: Remove unless distinct failure events
- **Validation**: 
  - Failure dates in logical range (e.g., 2000-2024)
  - Bank names non-empty
  - State codes valid (if applicable)
- **Shape Logging**: Track changes

#### Step 3: Validate
- Schema: Expected columns and types
- Completeness: Failure dates and bank names non-null
- Ranges: Dates within expected bounds
- Statistical: Failure counts by year reasonable
- Referential: If linking to other datasets, verify keys

#### Step 4: Output
- Save to `clean_data/fdic_failed_banks.csv`
- Log transformation summary
- Document assumptions

---

## Phase 4: Final Validation & Integration

### Objectives
- Cross-dataset validation
- End-to-end testing
- Documentation completion

### Tasks
1. **Cross-Dataset Checks**
   - If datasets share keys (bank IDs, dates), verify consistency
   - Check temporal alignment if time-series
   - Validate referential integrity

2. **E2E Tests**
   - Run full pipeline from raw to clean
   - Verify reproducibility (same input → same output)
   - Test edge cases (empty files, malformed data)
   - Performance check (processing time reasonable)

3. **Documentation**
   - Create `DATA_DICTIONARY.md` with:
     - Column descriptions for each cleaned dataset
     - Transformation decisions
     - Assumptions and limitations
   - Update notebooks with final summaries

4. **Quality Report**
   - Generate summary statistics for each cleaned dataset
   - Document data quality metrics:
     - Completeness (% non-null)
     - Consistency (type adherence)
     - Validity (range checks passed)

### Deliverables
- `DATA_DICTIONARY.md`
- `tests/test_e2e.py` with full pipeline tests
- Quality report summary

---

## Execution Checklist

### Before Starting
- [ ] Phase 0 complete: Folders and utilities ready
- [ ] All datasets accessible in `original_datasets/`

### For Each Dataset (Phases 1-3)
- [ ] Notebook created in `code/`
- [ ] Inspection complete, issues documented
- [ ] Cleaning applied with explicit decisions
- [ ] Validation passed (all assertions)
- [ ] Clean CSV saved to `clean_data/`
- [ ] Assumptions documented in notebook

### Final Phase
- [ ] Cross-dataset validation complete
- [ ] E2E tests passing
- [ ] Documentation complete
- [ ] Quality report generated

---

## Principles

1. **Fail Fast**: Assertions catch issues early
2. **Explicit**: No silent failures, document all decisions
3. **Reproducible**: Same input always produces same output
4. **Vectorized**: Use pandas operations, avoid loops
5. **Logged**: Track all shape changes and transformations
6. **Tested**: Validate at each step, not just at end

---

## Notes

- Test on `df.head(100)` first before full dataset
- Use `.copy()` to avoid pandas warnings
- Chain max 3 operations, then break it up
- Comment WHY, not WHAT
- Keep notebooks clean and focused

