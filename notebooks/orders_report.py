# Databricks notebook source
# MAGIC %md
# MAGIC # Orders report (Git folders lab)
# MAGIC Imports `add_tax` from `src/pricing.py` in the same Git folder, so a change to the
# MAGIC Python file shows up here after you switch branches or pull.

# COMMAND ----------

import os, sys

# The notebook runs with its own folder (notebooks/) as the working directory,
# so add the repo root (one level up) to the import path.
repo_root = os.path.abspath("..")
if repo_root not in sys.path:
    sys.path.append(repo_root)

import importlib
import src.pricing as pricing
importlib.reload(pricing)  # pick up edits without restarting Python

print("TAX_RATE =", pricing.TAX_RATE)

# COMMAND ----------

orders = [(101, 40.00), (102, 15.50), (103, 22.00)]
rows = [(oid, amt, pricing.add_tax(amt)) for oid, amt in orders]
df = spark.createDataFrame(rows, "order_id INT, amount DOUBLE, amount_with_tax DOUBLE")
display(df)
