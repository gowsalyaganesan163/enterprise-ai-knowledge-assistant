
import mlflow


def setup_experiment(experiment_name="Enterprise_AI_Assistant"):
    """Create or select the MLflow experiment."""
    mlflow.set_experiment(experiment_name)


def start_run(run_name=None):
    """Start an MLflow experiment run."""
    return mlflow.start_run(run_name=run_name)


def log_parameters(parameters):
    """Log experiment configuration parameters."""
    mlflow.log_params(parameters)


def log_metrics(metrics):
    """Log numeric evaluation metrics."""
    mlflow.log_metrics(metrics)


def log_artifact(file_path):
    """Log a file as an experiment artifact."""
    mlflow.log_artifact(file_path)


def log_model_info(model_name, model_version=None):
    """Record model metadata as parameters."""
    parameters = {"model_name": model_name}

    if model_version is not None:
        parameters["model_version"] = model_version

    mlflow.log_params(parameters)
