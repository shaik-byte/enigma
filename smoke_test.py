"""Execute each notebook in isolation with local MLflow storage."""
import json
import tempfile
from pathlib import Path

import mlflow
import pandas as pd

with tempfile.TemporaryDirectory() as directory:
    mlflow.set_tracking_uri(Path(directory).as_uri())
    mlflow.set_experiment("iris-test")
    inputs = {}
    for path in sorted(Path(__file__).with_name("notebooks").glob("*.ipynb")):
        scope = inputs.copy()
        for cell in json.loads(path.read_text())["cells"]:
            if cell["cell_type"] == "code":
                exec(compile("".join(cell["source"]), str(path), "exec"), scope)
        inputs = {key: scope[key] for key in ("run_id", "model_uri") if key in scope}

    run = mlflow.get_run(inputs["run_id"])
    metrics = run.data.metrics
    assert metrics["test_accuracy"] >= 0.85
    output = pd.read_csv(mlflow.artifacts.download_artifacts(
        run_id=run.info.run_id, artifact_path="predictions.csv"
    ))
    assert len(output) == metrics["batch_rows"] == 15
    assert output.confidence.between(0, 1).all()
    print(metrics)
