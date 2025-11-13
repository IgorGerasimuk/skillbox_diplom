import json
import pandas as pd
import os

def process_json(file_path: str) -> pd.DataFrame:
    filename = os.path.basename(file_path)
    print(f"\n Обрабатываем файл: {filename}")

    # Загружаем данные
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    records = list(data.values())[0]
    df = pd.DataFrame(records)

    # Определяем тип файла и очищаем
    if filename.startswith("ga_hits"):
        df, report = clean_hits(df)
        file_type = "hits"
    elif filename.startswith("ga_sessions"):
        df, report = clean_sessions(df)
        file_type = "sessions"
    else:
        raise ValueError("Неизвестный тип файла!")

    # Отчёт по исправлениям
    print(f" Отчёт по файлу ({file_type}):")
    total_filled = 0
    for line in report:
        print(f"  - {line}")
        # подсчёт числа исправленных строк
        if "Заполнено пропусков" in line:
            filled = int(line.split(":")[1].split()[0])
            total_filled += filled

    print(f" Общее число исправленных пропусков: {total_filled}")
    print(f"Размер после очистки: {df.shape[0]} строк × {df.shape[1]} столбцов")

    return df

def clean_hits(df: pd.DataFrame):
    report = []
    initial_rows = df.shape[0]

    # Удаление дубликатов
    df = df.drop_duplicates()
    duplicates_removed = initial_rows - df.shape[0]
    if duplicates_removed > 0:
        report.append(f"Удалено дубликатов: {duplicates_removed}")

    # Преобразование даты
    df['hit_date'] = pd.to_datetime(df['hit_date'], utc=True)

    # Заполнение пропусков
    for col in ['hit_referer', 'event_label']:
        missing = df[col].isnull().sum()
        if missing > 0:
            most_freq = df[col].mode()[0]
            df[col] = df[col].fillna(most_freq)
            report.append(f"Заполнено пропусков в '{col}': {missing} значений (наиболее частое: '{most_freq}')")

    # Удаляем ненужные колонки
    df = df.drop(['hit_time', 'event_value'], axis=1, errors='ignore')

    return df, report

def clean_sessions(df: pd.DataFrame):
    report = []

    # Преобразование дат
    df['visit_date'] = pd.to_datetime(df['visit_date'], utc=True)
    df['visit_time'] = pd.to_datetime(df['visit_time'], utc=True)

    # Заполнение пропусков
    columns_to_fill = ['utm_campaign', 'utm_source', 'utm_adcontent', 'device_brand']
    for col in columns_to_fill:
        missing = df[col].isnull().sum()
        if missing > 0:
            most_freq = df[col].mode()[0]
            df[col].fillna(most_freq, inplace=True)
            report.append(f"Заполнено пропусков в '{col}': {missing} значений (наиболее частое: '{most_freq}')")

    # Удаляем ненужные колонки
    df = df.drop(['utm_keyword', 'device_os', 'device_model'], axis=1, errors='ignore')

    return df, report

if __name__ == "__main__":
    folder_path = "/opt/airflow/data/new_data"

    # Проходим по всем JSON-файлам в папке
    for filename in os.listdir(folder_path):
        if filename.endswith(".json"):
            file_path = os.path.join(folder_path, filename)
            df = process_json(file_path)
