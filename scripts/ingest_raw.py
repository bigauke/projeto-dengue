import pandas as pd
from sqlalchemy import create_engine
import os

def load_to_raw():
    # Parâmetros de conexão (apontando para o container postgres)
    conn_string = "postgresql://airflow:airflow@postgres:5432/dengue_db"
    engine = create_engine(conn_string)
    
    # Caminho dentro do container
    file_path = '/opt/airflow/data/DENGBR26.csv'
    
    print(f"Lendo dados de: {file_path}")
    df = pd.read_csv(file_path, sep=';', low_memory=False, encoding='utf-8')
    
    # Carga na Raw (Requisito: Tabela idêntica à fonte)
    df.to_sql('dengue_2026', engine, schema='raw', if_exists='replace', index=False)
    print("Carga na schema RAW concluída!")

if __name__ == "__main__":
    load_to_raw()