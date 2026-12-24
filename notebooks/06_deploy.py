# Databricks notebook source
from datetime import timedelta

from databricks.sdk import WorkspaceClient
from databricks.sdk.errors import NotFound
from databricks.sdk.service.serving import EndpointCoreConfigInput, ServedEntityInput

api = WorkspaceClient().serving_endpoints
endpoint = "enigma-iris-live"
model = dbutils.widgets.get("registered_model")
version = dbutils.jobs.taskValues.get(taskKey="register", key="version")
entities = [ServedEntityInput(
    entity_name=model,
    entity_version=version,
    workload_size="Small",
    scale_to_zero_enabled=True,
)]

try:
    current = api.get(endpoint)
except NotFound:
    deployment = api.create(
        name=endpoint, config=EndpointCoreConfigInput(name=endpoint, served_entities=entities)
    )
else:
    existing = current.config.served_entities or []
    if len(existing) != 1 or existing[0].entity_name != model:
        raise RuntimeError("Endpoint belongs to another model or has split traffic")
    deployment = api.update_config(name=endpoint, served_entities=entities)

ready = deployment.result(timeout=timedelta(minutes=35))
if ready.config.served_entities[0].entity_version != version:
    raise RuntimeError("Expected model version is not active")

# COMMAND ----------

sample = {
    "sepal length (cm)": 5.1, "sepal width (cm)": 3.5,
    "petal length (cm)": 1.4, "petal width (cm)": 0.2,
}
result = api.query(name=endpoint, dataframe_records=[sample])
if list(result.predictions) != [0]:
    raise RuntimeError(f"Unexpected prediction: {result.predictions}")
print(f"{endpoint} served {model} v{version}. Live sample predicted setosa.")
