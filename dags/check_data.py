from airflow import DAG
from datetime import datetime, timedelta
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.common.sql.sensors.sql import SqlSensor
from airflow.providers.standard.operators.python import PythonOperator


def processing_data():
    print("records exist!")


with DAG(
    dag_id="check_data",
    description="this is a dag for sales pipeline",
    start_date=datetime(2024, 11, 27, 10, 0),
    schedule="*/5 * * * *",
    catchup=False,
    dagrun_timeout=timedelta(minutes=45),
    tags=["sales", "daily"]
) as dag:


    check_records=SqlSensor(
        task_id="chech_records",
        conn_id="postgres_conn",
        sql=''' select count(*) > 0 from customers where customer_name='Leo'; ''',
        poke_interval=10,
        timeout=30,
        mode="reschedule",
        soft_fail=True
    )

    processing_data=PythonOperator(
        task_id="processing_data",
        python_callable=processing_data
    )

    check_records >> processing_data