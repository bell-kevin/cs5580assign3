#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CS 5580 — Module 3: Data Mapping and Reduction
Assignment script (no hard-coding).

Expected data files (same directory as this script):
  - acs2015_census_tract_data.csv
  - acs2015_county_data.csv

The script prints:
  Part 1: State with highest population-weighted race % (Hispanic, White, Black, Native, Asian, Pacific)
  Part 2: States with highest/lowest unemployment (population-weighted by TotalPop)
  Part 3: Census tracts with Income >= 50000 AND Poverty > 50%, listing races > 1%
  Part 4: Census tracts with Women/TotalPop > 57% AND TotalPop >= 10000, listing races > 1%
  Part 5: Census tracts where at least 4 of 6 race categories are >= 15%, listing races > 1%
"""

import os
import sys
import pandas as pd
import numpy as np

# -------------------------------
# Helpers
# -------------------------------

RACE_COLS = ["Hispanic", "White", "Black", "Native", "Asian", "Pacific"]
ENCODINGS_TO_TRY = ["latin-1", "utf-8", "ISO-8859-1"]

def read_csv_any_encoding(path):
    last_err = None
    for enc in ENCODINGS_TO_TRY:
        try:
            return pd.read_csv(path, encoding=enc)
        except Exception as e:
            last_err = e
    # final attempt without encoding hint
    try:
        return pd.read_csv(path)
    except Exception:
        raise last_err

def pct(x):
    """Format a number with one decimal place when appropriate."""
    if pd.isna(x):
        return ""
    return f"{x:.1f}".rstrip('0').rstrip('.')  # avoid trailing .0

def races_over_threshold(row, threshold=1.0):
    items = []
    for col in RACE_COLS:
        val = row.get(col, np.nan)
        if pd.notna(val) and val > threshold:
            items.append(f"{col}: {pct(val)}")
    return " ".join(items)

def print_labeled(title):
    print()
    print(title)

def population_weighted_mean(df, value_col, weight_col):
    x = df[value_col].astype(float)
    w = df[weight_col].astype(float)
    if w.sum() == 0:
        return np.nan
    return (x * w).sum() / w.sum()

def safe_numeric(df, cols):
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def exclude_non_states(df):
    """Remove rows that aren't part of the 50 U.S. states."""
    if "State" not in df.columns:
        return df

    # Treat both Puerto Rico and the District of Columbia as non-states.
    mask = ~df["State"].isin(["Puerto Rico", "District of Columbia"])
    return df[mask].copy()

# -------------------------------
# Load data
# -------------------------------

here = os.path.abspath(os.path.dirname(__file__))
tract_path = os.path.join(here, "acs2015_census_tract_data.csv")
county_path = os.path.join(here, "acs2015_county_data.csv")

if not os.path.exists(tract_path) or not os.path.exists(county_path):
    sys.stderr.write("ERROR: Expected CSV files not found in the script directory.\n")
    sys.stderr.write("Looking for:\n")
    sys.stderr.write(f"  - {tract_path}\n")
    sys.stderr.write(f"  - {county_path}\n")
    sys.exit(1)

tracts = read_csv_any_encoding(tract_path)
counties = read_csv_any_encoding(county_path)

# Coerce numerics we care about
tracts = safe_numeric(tracts, ["TotalPop", "Men", "Women", "Income", "IncomePerCap", "Poverty"] + RACE_COLS)
counties = safe_numeric(counties, ["TotalPop", "Income", "Poverty", "Unemployment"])

# -------------------------------
# Output header (Name)
# -------------------------------

print("Name: Kevin Bell")

# -------------------------------
# Part 1: State with highest density (population-weighted %) per race
# -------------------------------

# Exclude Puerto Rico
tracts_states = exclude_non_states(tracts)

# For each state, compute population-weighted average percentage for each race
grouped = tracts_states.groupby("State", dropna=False)

state_weighted = []
for state, g in grouped:
    if "TotalPop" not in g.columns or g["TotalPop"].fillna(0).sum() == 0:
        continue
    rec = {"State": state}
    for race in RACE_COLS:
        if race in g.columns:
            rec[race] = population_weighted_mean(g, race, "TotalPop")
        else:
            rec[race] = np.nan
    state_weighted.append(rec)

state_weighted_df = pd.DataFrame(state_weighted)

# For each race, find the state with the maximum weighted %
print_labeled("Part 1:")
for race in RACE_COLS:
    if race in state_weighted_df.columns:
        idx = state_weighted_df[race].idxmax()
        if pd.isna(idx):
            continue
        best_state = state_weighted_df.loc[idx, "State"]
        print(f"{race}: {best_state}")

# -------------------------------
# Part 2: Highest/Lowest Unemployment by state (population-weighted by TotalPop)
# -------------------------------

counties_states = exclude_non_states(counties)

# FIXED: avoid DeprecationWarning by selecting columns before apply
g2 = (
    counties_states
        .groupby("State", dropna=False)[["Unemployment", "TotalPop"]]
        .apply(lambda df: (df["Unemployment"] * df["TotalPop"]).sum() / df["TotalPop"].sum())
        .reset_index(name="UnemploymentWeighted")
)

# Drop states with NaN unemployment
g2 = g2.dropna(subset=["UnemploymentWeighted"])

highest_idx = g2["UnemploymentWeighted"].idxmax()
lowest_idx  = g2["UnemploymentWeighted"].idxmin()
highest_state = g2.loc[highest_idx, "State"]
lowest_state  = g2.loc[lowest_idx, "State"]

print_labeled("Part 2:")
print(f"Highest Unemployment: {highest_state}")
print(f"Lowest Unemployment: {lowest_state}")

# -------------------------------
# Parts 3, 4, 5 use tract-level filters and print specified columns
# -------------------------------

def emit_tract_rows(df, title):
    print_labeled(title)
    if df.empty:
        print("(no results)")
        return
    # Sort for deterministic output
    df_sorted = df.sort_values(by=["State", "County", "CensusTract"], kind="mergesort")
    for _, row in df_sorted.iterrows():
        races_str = races_over_threshold(row, threshold=1.0)
        ct = row.get("CensusTract", "")
        st = row.get("State", "")
        co = row.get("County", "")
        print(f"{ct} {st} {co} {races_str}".rstrip())

# Part 3: Income >= 50000 and Poverty > 50%
part3 = tracts.copy()
part3 = part3[(part3["Income"] >= 50000) & (part3["Poverty"] > 50)]
emit_tract_rows(part3, "Part 3:")

# Part 4: Women/TotalPop > 57% and TotalPop >= 10000
part4 = tracts.copy()
valid_pop = part4["TotalPop"] > 0
women_pct = np.where(valid_pop, (part4["Women"] / part4["TotalPop"]) * 100.0, np.nan)
part4 = part4[(women_pct > 57.0) & (part4["TotalPop"] >= 10000)]
emit_tract_rows(part4, "Part 4:")

# Part 5: At least 4 of 6 races >= 15%
part5 = tracts.copy()
race_counts = (part5[RACE_COLS] >= 15.0).sum(axis=1, min_count=1)
part5 = part5[race_counts >= 4]
emit_tract_rows(part5, "Part 5:")