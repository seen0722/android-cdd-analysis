# Android 15 vs 16 CDD Analysis

This repository contains the Compatibility Definition Documents (CDD) for Android 15 and Android 16, along with tools and analysis reports highlighting the differences.

## Contents

- **CDD Documents**:
  - `android_15_cdd.md` / `.html`: Android 15 CDD
  - `android_16_cdd.md` / `.html`: Android 16 CDD
- **Analysis**:
  - `ANDROID_15_VS_16_CDD_DIFF.md`: Executive summary of key differences (Markdown)
  - `android_15_vs_16_cdd_diff.xlsx`: Detailed Excel spreadsheet of all changes
  - `cdd_diff_15_vs_16.txt`: Raw Unified Diff output
- **Tools**:
  - `fetch_cdd.py`: Script to download and convert CDD from source.android.com
  - `diff_to_excel.py`: Script to convert text diff to Excel format

## Usage

To generate the files yourself:

1. Fetch CDDs:
   ```bash
   python3 fetch_cdd.py 15 16
   ```

2. Generate Diff:
   ```bash
   diff -u android_15_cdd.md android_16_cdd.md > cdd_diff_15_vs_16.txt
   ```

3. Generate Excel Report:
   ```bash
   python3 diff_to_excel.py
   ```
