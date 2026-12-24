# Databricks notebook source
import mlflow

mlflow.set_registry_uri("databricks-uc")
name = dbutils.widgets.get("registered_model")
uri = dbutils.jobs.taskValues.get(taskKey="train", key="model_uri")
version = mlflow.register_model(uri, name, await_registration_for=300)
print(f"Registered {name} version {version.version}")
dbutils.jobs.taskValues.set(key="version", value=str(version.version))
