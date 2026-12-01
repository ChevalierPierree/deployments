from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:b53039f823c850d3d9a0ae144b5b8e81219f082a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/chevalierpierree/kraken-bootstrap:b53039f823c850d3d9a0ae144b5b8e81219f082a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
