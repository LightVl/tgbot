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