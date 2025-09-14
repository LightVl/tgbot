# check_db.py
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

# Список всех коллекций (в v0.6.0 возвращает только имена)
collections = client.list_collections()
print(f"Коллекции: {collections}")

# Информация о коллекции events
collection = client.get_collection("events")
print(f"Количество документов: {collection.count()}")

# Посмотреть все записи
results = collection.get()
print(f"Всего записей: {len(results['ids'])}")

for i, (id, doc, meta) in enumerate(zip(results['ids'], results['documents'], results['metadatas'])):
    print(f"{i+1}. ID: {id}")
    print(f"   Документ: {doc[:100]}...")
    print(f"   Метаданные: {meta}")
    print()

# Размер базы
import os
def get_folder_size(folder):
    total = 0
    for path, dirs, files in os.walk(folder):
        for f in files:
            fp = os.path.join(path, f)
            total += os.path.getsize(fp)
    return total

size_mb = get_folder_size("./chroma_db") / (1024*1024)
print(f"Размер базы: {size_mb:.2f} МБ")