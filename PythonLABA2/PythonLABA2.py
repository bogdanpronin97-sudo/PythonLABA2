import os
from collections import Counter

def analyze_letter_frequencies(file_path):
    """
    Читает текстовый файл и выводит частоту букв в порядке убывания.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Ошибка: Файл {file_path} не найден.")
        return

    # Оставляем только буквы (игнорируем цифры, пробелы, пунктуацию) 
    # и переводим в нижний регистр
    letters = [char.lower() for char in text if char.isalpha()]
    
    total_letters = len(letters)
    if total_letters == 0:
        print(f"В файле {file_path} не найдено букв.")
        return

    # Подсчет количества каждой буквы
    letter_counts = Counter(letters)

    print(f"--- Анализ файла: {file_path} ---")
    print(f"Всего распознано букв: {total_letters}")
    print("Буква | Частота (%)")
    print("-" * 19)
    
    # Вывод в порядке убывания частоты
    for letter, count in letter_counts.most_common():
        frequency = (count / total_letters) * 100
        print(f"  {letter:^3} |   {frequency:.2f}%")
    print("\n")

#  тестирования работы скрипта

if __name__ == "__main__":
    # 1. Создаем тестовый текст на английском (фрагмент из Википедии)
    eng_text = """
    Python is a high-level, general-purpose programming language. Its design philosophy emphasizes 
    code readability with the use of significant indentation. Python is dynamically typed and 
    garbage-collected. It supports multiple programming paradigms.
    """
    
    # 2. Создаем тестовый текст на русском (фрагмент из Википедии)
    rus_text = """
    Python — высокоуровневый язык программирования общего назначения с динамической строгой 
    типизацией и автоматическим управлением памятью, ориентированный на повышение 
    производительности разработчика, читаемости кода и его качества.
    """

    # Записываем во временные файлы
    with open("test_english.txt", "w", encoding="utf-8") as f:
        f.write(eng_text)
    with open("test_russian.txt", "w", encoding="utf-8") as f:
        f.write(rus_text)

    # Запускаем анализ
    analyze_letter_frequencies("test_english.txt")
    analyze_letter_frequencies("test_russian.txt")

    # Удаляем временные файлы после проверки
    os.remove("test_english.txt")
    os.remove("test_russian.txt")