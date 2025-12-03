# Data Dictionary

This document describes the cleaned datasets and their transformations.

---

## 1. Global Crisis Data

**Source:** `original_datasets/20160923_global_crisis_data.xlsx`  
**Output:** `clean_data/global_crisis_data.csv`  
**Rows:** 15,190 (after removing metadata row)  
**Columns:** 27

### Description
Historical global financial crisis data with country-year observations covering banking crises, currency crises, inflation, debt defaults, and exchange rates from 1800-2012.

### Columns

| Column Name | Type | Description | Missing Values Strategy |
|------------|------|-------------|------------------------|
| `case` | float64 | Case identifier | Kept as-is |
| `cc3` | object | 3-letter country code (ISO) | Kept as-is |
| `country` | object | Country name | Required, no nulls |
| `year` | int64 | Year of observation | Required, rows with missing year dropped |
| `banking_crisis` | int64 | Binary indicator (0/1) for banking crisis | Converted from 'x'/0/1 to 0/1 |
| `banking_crisis_notes` | object | Notes on banking crisis | Kept as-is |
| `systemic_crisis` | int64 | Binary indicator (0/1) for systemic crisis | Converted from 'x'/0/1 to 0/1 |
| `gold_standard` | int64 | Binary indicator (0/1) for gold standard | Converted from 'x'/0/1 to 0/1 |
| `exch_usd` | float64 | Exchange rate to USD (primary) | Kept as NaN if missing |
| `exch_usd_alt1` | float64 | Exchange rate to USD (alternative 1) | Kept as NaN if missing |
| `exch_usd_alt2` | float64 | Exchange rate to USD (alternative 2) | Kept as NaN if missing |
| `exch_usd_alt3` | float64 | Exchange rate to USD (alternative 3) | Kept as NaN if missing |
| `conversion_notes` | object | Notes on currency conversions | Kept as-is |
| `national_currency` | object | National currency name | Kept as-is |
| `exch_source_code` | object | Exchange rate source code | Kept as-is |
| `exch_sources` | object | Exchange rate sources | Kept as-is |
| `domestic_debt_in_default` | int64 | Binary indicator (0/1) for domestic debt default | Converted from 'x'/0/1 to 0/1 |
| `domestic_debt_notes` | object | Notes on domestic debt | Kept as-is |
| `external_debt_default_1` | int64 | Binary indicator (0/1) for external debt default (definition 1) | Converted from 'x'/0/1 to 0/1 |
| `external_debt_default_2` | float64 | Binary indicator (0/1) for external debt default (definition 2) | Converted from 'x'/0/1 to 0/1 |
| `defaults_external_notes` | object | Notes on external debt defaults | Kept as-is |
| `gdp_weighted_default` | float64 | GDP-weighted default indicator | Kept as NaN if missing |
| `gdp_weighted_default_flag` | int64 | Flag for GDP-weighted default | Converted from 'x'/0/1 to 0/1 |
| `inflation_annual_pct` | object | Annual inflation percentage | Kept as-is |
| `independence` | int64 | Binary indicator (0/1) for independence | Converted from 'x'/0/1 to 0/1 |
| `currency_crises` | int64 | Binary indicator (0/1) for currency crisis | Converted from 'x'/0/1 to 0/1 |
| `inflation_crises` | int64 | Binary indicator (0/1) for inflation crisis | Converted from 'x'/0/1 to 0/1 |

### Transformations Applied

1. **Removed metadata row** (first row with all NaN/'x')
2. **Cleaned column names** to snake_case
3. **Shortened long column names** for readability
4. **Converted Year** to int64, dropped rows with missing Year
5. **Converted binary indicators** ('x'/0/1) to int64 (0/1)
6. **Converted exchange rates** to float64
7. **Removed duplicates** based on case/country/year

### Assumptions

- First row was metadata and removed
- Binary columns: 'x' = 1, NaN/0 = 0
- Missing exchange rates kept as NaN (multiple alt series available)
- Text columns (notes, sources) kept as-is with missing values

---

## 2. Bank Aggregates

**Source:** `original_datasets/bank_aggregates.xlsx`  
**Output:** `clean_data/bank_aggregates.csv`  
**Rows:** 113  
**Columns:** 38

### Description
Time-series bank sector aggregate statistics including assets, liabilities, loans, and financial ratios from 1991-2020 (quarterly data).

### Key Columns

| Column Name | Type | Description | Missing Values Strategy |
|------------|------|-------------|------------------------|
| `date` | datetime64[ns] | Date of observation (quarterly) | Required, no nulls |
| `bank_sector_gdp` | float64 | Bank sector assets as % of GDP | Kept as NaN if missing |
| `number_of_commercial_banks` | int64 | Number of commercial banks | Kept as NaN if missing |
| `cash` | float64 | Cash holdings | Kept as NaN if missing |
| `loans` | float64 | Total loans | Kept as NaN if missing |
| `tier_1_ratio` | float64 | Tier 1 capital ratio | Kept as NaN if missing |
| `net_interest_margin` | float64 | Net interest margin | Kept as NaN if missing |
| `roe` | float64 | Return on equity | Kept as NaN if missing |
| `unlevered_roa` | float64 | Unlevered return on assets | Kept as NaN if missing |

### Transformations Applied

1. **Cleaned column names** to snake_case
2. **Removed empty columns** (unnamed columns with all NaN)
3. **Renamed problematic columns** (' .1', ' .2' to meaningful names)
4. **Verified Date column** is datetime and sorted chronologically
5. **Ensured numeric columns** are float64
6. **Removed duplicates** (none found)

### Assumptions

- Missing values in early periods are structural (data not available) - kept as NaN
- All financial metrics are in appropriate units (no currency conversion needed)
- Date column was already properly formatted as datetime

---

## 3. FDIC Failed Banks

**Source:** `original_datasets/FDIC Failed Bank List (US).csv`  
**Output:** `clean_data/fdic_failed_banks.csv`  
**Rows:** 572  
**Columns:** 7

### Description
List of US banks that have failed, including bank names, locations, closing dates, and acquiring institutions.

### Columns

| Column Name | Type | Description | Missing Values Strategy |
|------------|------|-------------|------------------------|
| `bank_name` | object | Name of failed bank | Required, no nulls |
| `city` | object | City where bank was located | Required, no nulls |
| `state` | object | 2-letter US state code (uppercase) | Required, no nulls |
| `cert` | Int64 | FDIC certificate number | Required, no nulls |
| `acquiring_institution` | object | Name of acquiring institution | Required, no nulls |
| `closing_date` | datetime64[ns] | Date bank was closed | Required, no nulls |
| `fund` | Int64 | Fund identifier | Required, no nulls |

### Transformations Applied

1. **Fixed encoding issues** - removed non-breaking spaces (\\xa0) from column names
2. **Cleaned column names** to snake_case
3. **Parsed closing dates** from 'DD-MMM-YY' format to datetime
4. **Standardized state codes** to uppercase 2-letter format
5. **Converted cert and fund** to integers
6. **Standardized string columns** (bank_name, city, acquiring_institution)
7. **Removed duplicates** based on bank_name/closing_date/cert

### Assumptions

- All fields in raw data are complete (no nulls found)
- Closing dates in format DD-MMM-YY with 2-digit years (2000s for < 50, 1900s for >= 50)
- State codes are standard 2-letter US state abbreviations
- Cert numbers are unique bank identifiers

---

## Data Quality Metrics

### Global Crisis Data
- **Completeness:** Country and Year are 100% complete
- **Consistency:** All binary indicators are 0/1
- **Validity:** Years in range 1800-2020

### Bank Aggregates
- **Completeness:** Date is 100% complete
- **Consistency:** All dates are datetime, sorted chronologically
- **Validity:** Dates in range 1991-2020

### FDIC Failed Banks
- **Completeness:** All fields 100% complete
- **Consistency:** State codes are 2-letter uppercase, dates are datetime
- **Validity:** Closing dates in range 2000-2025

---

## Cross-Dataset Relationships

Currently, there are no explicit foreign key relationships between the datasets. However:

- **Temporal alignment:** Bank aggregates and FDIC failed banks both cover US banking sector
- **Potential links:** FDIC cert numbers could potentially link to bank-level data (not in current datasets)

---

## Limitations

1. **Global Crisis Data:**
   - Many missing values in exchange rate and notes columns
   - Some binary indicators may have ambiguous coding
   - Historical data may have accuracy limitations

2. **Bank Aggregates:**
   - Missing values in early time periods (structural)
   - Some columns have unclear definitions (unnamed columns removed)

3. **FDIC Failed Banks:**
   - Limited to US banks only
   - No financial metrics included
   - Closing dates use 2-digit years (assumed 2000s)

---

## Reproducibility

All cleaning scripts are deterministic:
- Same input always produces same output
- No random operations
- All transformations are documented

To reproduce:
```bash
python code/clean_global_crisis.py
python code/clean_bank_aggregates.py
python code/clean_fdic_banks.py
```

