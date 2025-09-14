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