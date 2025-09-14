import chromadb

# Запускаем Chroma сервер локально
if __name__ == "__main__":
    # Создаем клиент с локальным хранилищем
    client = chromadb.PersistentClient(path="./chroma_db")
    print("Chroma запущена локально с хранилищем в ./chroma_db")
    print("Можно использовать в других скриптах")