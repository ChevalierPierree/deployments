from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:0f23d8c07905b54aa2ddec7ea3b559f1b79d21fc'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/chevalierpierree/kraken-bootstrap:0f23d8c07905b54aa2ddec7ea3b559f1b79d21fc',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
