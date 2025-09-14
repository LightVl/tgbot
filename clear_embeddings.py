# clear_embeddings.py
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

# Удаляем коллекцию
try:
    client.delete_collection("events")
    print("Коллекция 'events' удалена!")
except Exception as e:
    print(f"Ошибка: {e}")

# Проверяем что удалилось
collections = client.list_collections()
print(f"Оставшиеся коллекции: {collections}")