import mysql.connector
import csv
import os

def load_large_csv():
    conn = mysql.connector.connect(
        host='localhost',
        user='analyst',
        password='analyst123',
        database='web_analytics',
        port=3306
    )
    cursor = conn.cursor()
    
    # Загрузка sessions
    print("Загрузка sessions...")
    with open('data/cleaned_ga_sessions.csv', 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)
        
        for i, row in enumerate(reader):
            if len(row) == 15:
                try:
                    cursor.execute("""
                        INSERT IGNORE INTO sessions 
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                    """, row)
                except Exception as e:
                    print(f"Ошибка в строке {i}: {e}")
            
            if i % 10000 == 0:
                print(f"Обработано {i} строк sessions")
                conn.commit()
    
    conn.commit()
    print("Sessions загружены")
    
    # Загрузка hits
    print("Загрузка hits...")
    with open('data/cleaned_ga_hits.csv', 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)
        
        for i, row in enumerate(reader):
            if len(row) == 9:
                try:
                    cursor.execute("""
                        INSERT IGNORE INTO hits 
                        (session_id, hit_date, hit_number, hit_type, hit_referer, hit_page_path, event_category, event_action, event_label, created_at)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                    """, row)
                except Exception as e:
                    print(f"Ошибка в строке {i}: {e}")
            
            if i % 10000 == 0:
                print(f"Обработано {i} строк hits")
                conn.commit()
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Все данные загружены")

if __name__ == "__main__":
    load_large_csv()
