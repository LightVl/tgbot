def telegram_format(text):
    # Разделяем исходный текст на строки
    lines = text.split('\n')
    
    # Очищаем лишние пробелы в каждой строке и пропускаем пустые строки
    cleaned_lines = []
    for line in lines:
        stripped_line = line.strip()
        if stripped_line != '':
            cleaned_lines.append(stripped_line)
    
    # Преобразуем первый символ первой строки в заглавный и выделяем её полужирным текстом
    if len(cleaned_lines) > 0 and len(cleaned_lines[0]) > 0:
        first_char = cleaned_lines[0][0].upper() + cleaned_lines[0][1:]
        cleaned_lines[0] = f'**{first_char}**'
    
    # Добавляем пустой промежуток между абзацами
    formatted_text = '\n\n'.join(cleaned_lines)
    
    return formatted_text

# Пример использования
def main():
    sample_text = """
    Привет!
    Это тестовый текст,
    демонстрирующий работу функции.
    """
    print(telegram_format(sample_text))
main()