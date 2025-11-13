import os
from sqlalchemy import create_engine

# Параметры подключения к MariaDB
DB_USER = "analyst"
DB_PASSWORD = "analyst123"
DB_HOST = "db"
DB_PORT = "3306"
DB_NAME = "web_analytics"

def load_to_db(df, table_name):
    """
    Загружает DataFrame в указанную таблицу MariaDB через SQLAlchemy.
    """
    if df.empty:
        print(f" DataFrame пустой, таблица {table_name} пропущена")
        return

    # Создаём движок SQLAlchemy
    engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

    # Загружаем данные
    df.to_sql(table_name, con=engine, if_exists='append', index=False)
    print(f" Данные успешно загружены в {table_name}, строк: {df.shape[0]}")
