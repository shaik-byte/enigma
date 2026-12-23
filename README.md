# Iris classification on Databricks

The bundle defines a serverless Lakeflow Job named enigma-iris-pipeline. Run the whole job so downstream notebooks receive the MLflow run ID and model URI through task values.

1. Collect the bundled scikit-learn Iris dataset, validate measurements and labels, and snapshot the raw CSV.
2. Remove duplicate rows and stratify the training, test and unlabeled inference splits.
3. Tune standardized logistic regression with five-fold cross-validation. Save the report and publish the fitted pipeline to MLflow if test accuracy reaches 85%.
4. Reload the model and write predictions.csv with species and confidence to the same MLflow run.

## Run in Databricks

Git synchronization makes the source available. If your integration does not already deploy and trigger bundles, run these commands from a synchronized checkout with an authenticated Databricks CLI and access to serverless notebook compute.

    databricks bundle validate
    databricks bundle deploy
    databricks bundle run iris_pipeline

Inspect the enigma-iris experiment in the deploying user's home folder for metrics, data snapshots, report.json and predictions.csv. The experiment and job should run under the same user or have shared permissions.

## Local smoke test

Use Python 3.12 in a virtual environment.

    python -m pip install scikit-learn==1.5.1 mlflow==2.16.2 pandas
    python smoke_test.py

The test executes the notebook cells with temporary MLflow storage and passes task outputs in memory. It does not exercise Databricks authentication or job scheduling.
