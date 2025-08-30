# Mitez

Mitez is a lightweight Python library designed to merge and reconcile data from multiple CSV sources, handling inconsistent column names, filling missing data, and identifying potentially conflicting records.

---

## Features

- Load multiple CSV files and align differing column names
- Merge datasets based on similarity threshold on a key column
- Fill missing data intelligently
- Separate records that are similar but not identical (not merged)
- Provide confidence scores on merged records

---

## Installation

```bash
pip install mitez
