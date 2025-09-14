# create_test_db.py
import sqlite3

conn = sqlite3.connect('events.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY,
    title TEXT,
    description TEXT
)
''')

test_events = [
    (1, 'Конференция по ИИ', 'Обсуждение новых технологий машинного обучения и нейросетей'),
    (2, 'Мастер-класс по Python', 'Изучение основ программирования на Python для начинающих'),
    (3, 'Семинар по маркетингу', 'Современные методы продвижения товаров в интернете'),
    (4, 'Лекция по истории', 'История развития компьютерных технологий в России'),
    (5, 'Воркшоп по дизайну', 'Создание пользовательских интерфейсов мобильных приложений')
]

cursor.executemany('INSERT OR REPLACE INTO events (id, title, description) VALUES (?, ?, ?)', test_events)
conn.commit()
conn.close()

print("Тестовая база создана!")