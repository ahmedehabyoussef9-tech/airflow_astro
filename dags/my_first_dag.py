from airflow import DAG
from datetime import datetime, timedelta
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.models import Variable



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




    select_values=SQLExecuteQueryOperator(
        task_id="select_values",
        conn_id="postgres_conn",
        sql=''' select * from customers where birth_date between %(start_date)s and %(end_date)s''',
        parameters={
            "start_date" : "{{var.value.start_date}}" , "end_date" : "{{var.value.end_date}}"
        }
    )


    create_table >> insert_values >> select_values