from airflow import DAG
from datetime import datetime, timedelta
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(
    dag_id="my_first_dag",
    description="this is a dag for sales pipeline",
    start_date=datetime(2024, 11, 27, 10, 0),
    schedule="*/5 * * * *",
    catchup=False,
    dagrun_timeout=timedelta(minutes=45),
    tags=["sales", "daily"]
) as dag:

    create_table = SQLExecuteQueryOperator(
        task_id="create_table",
        conn_id="postgres_conn",
        sql='sql/create_table.sql'
    )


    insert_values=SQLExecuteQueryOperator(
        task_id="insert_values",
        conn_id="postgres_conn",
        sql='sql/insert.sql'
    )

    create_table >> insert_values