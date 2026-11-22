
from mlflow_tracking.experiment_tracker import (
    setup_experiment,
    log_parameters,
    log_metrics
)


def track_retrieval_experiment(
    chunk_size,
    overlap,
    top_k,
    retrieval_method,
    precision,
    recall,
    latency
):
    """Track a retrieval configuration and its performance."""

    setup_experiment("Retrieval_Experiments")

    import mlflow

    with mlflow.start_run():
        log_parameters({
            "chunk_size": chunk_size,
            "overlap": overlap,
            "top_k": top_k,
            "retrieval_method": retrieval_method
        })

        log_metrics({
            "precision_at_k": precision,
            "recall_at_k": recall,
            "latency_seconds": latency
        })
