# Databricks notebook source
import random

param_dict = [{
        "a": random.randint(1, 100),
        "b": random.randint(1, 100),
        "c": str(random.randint(1, 100))
}
    for i in range(10)
]
param_dict

# COMMAND ----------

dbutils.jobs.taskValues.set(key="param", value=param_dict)