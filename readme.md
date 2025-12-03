Let's clean and preprocess the datasets (present in folder - original_datasets) and output those datasets in the folder (clean_data)

Help me think through how to break this into iterative pieces and write a plan.md.

Purpose
This README guides the creation of plan.md - a systematic approach to analyzing financial crisis and banking datasets with rigor and reproducibility.

1. Requirements

What Makes a Clean Dataset
- Consistent data types: Dates as datetime, numbers as float/int, categorical as strings
- No duplicates: Unless duplicates represent distinct events
- Handled missing values: Explicit strategy (impute, drop, or flag)
- Standardized naming: snake_case columns, no spaces or special characters
- Validated ranges: Dates in logical order, values within expected bounds
- Documented transformations: Track every change from raw to clean

E2E Tests
- Schema validation: Column names, types, and expected ranges
- Completeness checks: Required fields have no nulls
- Referential integrity: Cross-dataset relationships maintained
- Statistical sanity: Distributions match expectations, no impossible values
- Reproducibility: Same input always produces same output

2. Libraries and Frameworks

Core Stack
- pandas: Data manipulation and cleaning
- numpy: Numerical operations
- pytest: Testing framework

3. Workflow Structure

Phase Approach
each dataset has one phase.
first phase of getting your weapons ready and sword sharpened
last phase is making sure things are great.


important: create individual ipynb file for each dataset and keep those files in 'code' folder, each file must be clean, clear, to the point, with good comments.

1. Inspect: Understand raw data structure, identify issues
2. Clean: Apply transformations, document decisions
3. Validate: Run tests, verify quality
4. Output the cleaned datasets(CSVs) in the folder 'clean_data'

Documentation Standards
- a document
- Comment WHY, not WHAT
- Log all assumptions explicitly
- Track data lineage (source to transformation to output)

4. Error Handling

- Fail fast: Catch issues early in pipeline
- Be explicit: No silent failures or assumptions
- Log everything: Errors, warnings, and transformation steps
- Provide context: Error messages should guide debugging