# Databricks notebook source
dbutils.widgets.text(
    "input",
    '',
    "Input parameters"
)

import json

params_str = dbutils.widgets.get("input")
params = json.loads(params_str) if params_str else {}

a = int(params.get('a', 0))
b = int(params.get('b', 0))
c = int(params.get('c', 0))

display(
    [{"a": a, "b": b, "c": c}]
)

# COMMAND ----------

