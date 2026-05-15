import os
import re

def find_time_substrings():
    # Запрос имени файла у пользователя
    filename = input("Введите имя текстового файла: ").strip()

    # Проверка существования файла
    if not os.path.isfile(filename):
        print(f"Ошибка: Файл '{filename}' не найден.")
        return

    # Регулярное выражение для корректного времени в формате ЧЧ:ММ:СС
    # Часы: 00-19 или 20-23
    # Минуты и секунды: 00-59
    time_pattern = re.compile(r'\b(?:[0-1]\d|2[0-3]):[0-5]\d:[0-5]\d\b')

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            match_count = 0
            
            # Построчное чтение файла (нумерация строк с 1)
            for line_num, line in enumerate(file, start=1):
                # Поиск всех совпадений в текущей строке
                for match in time_pattern.finditer(line):
                    match_count += 1
                    # match.start() + 1 используется для человекочитаемого вывода (позиция с 1)
                    position = match.start() + 1
                    time_value = match.group()
                    
                    # Вывод в формате, указанном в примере
                    print(f"Строка {line_num}, позиция {position} : найдено '{time_value}'")
            
            if match_count == 0:
                print("В файле не найдено подстрок, соответствующих формату времени ЧЧ:ММ:СС.")
                
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")

if __name__ == "__main__":
    find_time_substrings()