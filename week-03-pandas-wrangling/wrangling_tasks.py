"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE25BCS415"  # e.g., "01FE25BCS122"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:

    initial_memory = df.memory_usage(deep=True).sum()

    optimized_df = df.copy()

    optimized_df["temperature"] = optimized_df["temperature"].astype("float32")
    optimized_df["voltage"] = optimized_df["voltage"].astype("float32")

    optimized_df["error_code"] = optimized_df["error_code"].astype("int16")

    optimized_df["status"] = optimized_df["status"].astype("category")
    optimized_df["operating_mode"] = optimized_df["operating_mode"].astype("category")

    final_memory = optimized_df.memory_usage(deep=True).sum()

    percentage_reduction = (
        (initial_memory - final_memory) / initial_memory
    ) * 100

    return optimized_df, percentage_reduction

def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    
    cleaned["timestamp"] = pd.to_datetime(
        cleaned["timestamp"], format="mixed"
    )

    
    cleaned["status"] = cleaned["status"].astype(str).str.upper()

    
    cleaned = cleaned.drop_duplicates().copy()

   
    overall_temp_median = cleaned["temperature"].median()

    
    cleaned["temperature"] = (
        cleaned.groupby("device_id")["temperature"].ffill()
    )

   
    cleaned["temperature"] = cleaned["temperature"].fillna(
        overall_temp_median
    )

  
    voltage_medians = cleaned.groupby("device_id")["voltage"].transform("median")

    cleaned["voltage"] = cleaned["voltage"].fillna(voltage_medians)

  
    cleaned["voltage"] = cleaned["voltage"].fillna(
        cleaned["voltage"].median()
    )

    return cleaned

def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    pivot = pd.pivot_table(
        df,
        index="operating_mode",
        columns="status",
        values="temperature",
        aggfunc="mean",
        fill_value=0.0
    )

    return pivot.round(2)