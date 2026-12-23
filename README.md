# Iris classification on Databricks

The bundle defines a serverless Lakeflow Job named enigma-iris-pipeline. Run the whole job so downstream notebooks receive the MLflow run ID and model URI through task values.

1. Collect the bundled scikit-learn Iris dataset, validate measurements and labels, and snapshot the raw CSV.
2. Remove duplicate rows and stratify the training, test and unlabeled inference splits.
3. Tune standardized logistic regression with five-fold cross-validation. Save the report and publish the fitted pipeline to MLflow if test accuracy reaches 85%.
4. Reload the model and write predictions.csv with species and confidence to the same MLflow run.

## GitHub Actions setup

Under GitHub repository Settings → Secrets and variables → Actions, create two repository secrets.

- `DATABRICKS_HOST` is the workspace URL including https:// and no page path or query string.
- `DATABRICKS_TOKEN` is a workspace access token with permission to deploy the bundle and run serverless jobs. Keep it out of source files and logs.

Open Actions → Run Iris on Databricks → Run workflow and select main. Subsequent pushes to main also trigger deployment and execution. Missing secrets stop the workflow before deployment. Replace expired tokens in GitHub.

The workflow deploys its own copy of the notebooks. The separate workspace Git folder can still require a pull. Follow execution in GitHub Actions and in Databricks Jobs & Pipelines → enigma-iris-pipeline. Runs use workspace compute quota.

## Manual deployment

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
