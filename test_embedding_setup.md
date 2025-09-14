# Простой тестовый контур эмбеддингов для русского языка

## 1. 🗄️ Chroma локально (без Docker)

Установка:
```bash
pip install chromadb
```

Создайте `start_chroma.py`:
```python
import chromadb

# Запускаем Chroma сервер локально
if __name__ == "__main__":
    # Создаем клиент с локальным хранилищем
    client = chromadb.PersistentClient(path="./chroma_db")
    print("Chroma запущена локально с хранилищем в ./chroma_db")
    print("Можно использовать в других скриптах")
```

## 2. 🔥 Ollama - добавить embedding модель

Сначала надо поставить Ollama локально

Используем лучшую мультиязычную модель:

```bash
# Лучший выбор для мультиязычного поиска (русский + английский + еще 10 языков)
ollama pull granite-embedding:278m
```

## 3. 🐍 Установка Python зависимостей

```bash
pip install chromadb ollama
```

## 4. 📊 Скрипт 1: Создание эмбеддингов из SQLite

```python
# create_embeddings.py
import sqlite3
import chromadb
import ollama
import requests

def get_ollama_embedding(text):
    """Получаем эмбеддинг через Ollama API"""
    try:
        response = ollama.embed(model='granite-embedding:278m', input=text)
        return response['embeddings'][0]
    except Exception as e:
        print(f"Ошибка получения эмбеддинга: {e}")
        return None

# Подключаемся к SQLite
conn = sqlite3.connect('events.db')
cursor = conn.cursor()

# Подключаемся к Chroma локально
client = chromadb.PersistentClient(path="./chroma_db")

# Создаем коллекцию (удаляем если существует)
try:
    client.delete_collection("events")
except:
    pass
    
collection = client.create_collection("events")

# Читаем данные из SQLite
cursor.execute("SELECT id, title, description FROM events")
events = cursor.fetchall()

print(f"Обрабатываем {len(events)} мероприятий...")

for event_id, title, description in events:
    # Объединяем заголовок и описание
    text = f"{title}. {description}" if description else title
    
    # Получаем эмбеддинг через Ollama
    embedding = get_ollama_embedding(text)
    
    if embedding:
        # Добавляем в Chroma
        collection.add(
            ids=[str(event_id)],
            embeddings=[embedding],
            documents=[text],
            metadatas=[{
                'title': title,
                'description': description or '',
                'event_id': event_id
            }]
        )
        
        print(f"Добавлено: {event_id} - {title[:50]}...")
    else:
        print(f"Ошибка обработки: {event_id} - {title}")

conn.close()
print("Готово! Эмбеддинги созданы через Ollama Granite-embedding:278m.")
```

## 5. 🔍 Скрипт 2: Семантический поиск

```python
# search_events.py
import chromadb
import ollama

def get_ollama_embedding(text):
    """Получаем эмбеддинг через Ollama API"""
    try:
        response = ollama.embed(model='granite-embedding:278m', input=text)
        return response['embeddings'][0]
    except Exception as e:
        print(f"Ошибка получения эмбеддинга: {e}")
        return None

# Подключаемся к Chroma локально
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection("events")

def search_events(query_text, top_k=5):
    # Создаем вектор для запроса через Ollama
    query_embedding = get_ollama_embedding(query_text)
    
    if not query_embedding:
        print("Не удалось создать вектор для запроса")
        return
    
    # Ищем в Chroma
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
    
    print(f"\nРезультаты поиска по запросу: '{query_text}'")
    print("-" * 60)
    
    for i, (doc, metadata, distance) in enumerate(zip(
        results['documents'][0],
        results['metadatas'][0], 
        results['distances'][0]
    )):
        print(f"{i+1}. {metadata['title']}")
        print(f"   Релевантность: {1-distance:.3f}")
        print(f"   Описание: {metadata['description'][:100]}...")
        print()

# Примеры поиска
if __name__ == "__main__":
    # Интерактивный поиск
    while True:
        query = input("\nВведите поисковый запрос (или 'выход'): ")
        if query.lower() in ['выход', 'exit', 'quit']:
            break
        search_events(query)
```

## 6. 📁 Структура файлов

```
your_project/
├── create_embeddings.py
├── search_events.py
├── check_db.py                     # для проверки базы
├── create_test_db.py              # создание тестовых данных
├── events.db                      # ваша SQLite база
└── chroma_db/                     # папка с векторной базой (создается автоматически)
```

## 7. 🚀 Запуск

```bash
# 1. Устанавливаем зависимости
pip install chromadb ollama

# 2. Создаем тестовую базу (если нужно)
python create_test_db.py

# 3. Создаем эмбеддинги через Ollama
python create_embeddings.py

# 4. Ищем
python search_events.py
```

## ⚠️ Важные моменты:

1. **SQLite структура**: Замените `events`, `title`, `description` на ваши реальные таблицы/поля
2. **Granite-embedding**: Поддерживает 12+ языков включая русский, английский, китайский
3. **Память**: Модель ~1.1GB, быстрая загрузка
4. **Качество**: IBM модель с отличной кросс-языковой производительностью

Готов к запуску!