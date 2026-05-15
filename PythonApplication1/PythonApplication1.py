import os
import hashlib
from collections import defaultdict

def get_md5(file_path, chunk_size=8192):
    """
    Вычисляет MD5 хеш файла. 
    Читает файл блоками, чтобы не переполнять оперативную память.
    """
    hasher = hashlib.md5()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                hasher.update(chunk)
        return hasher.hexdigest()
    except (IOError, OSError, PermissionError):
        # Игнорируем файлы, к которым нет доступа (например, системные)
        return None

def find_duplicates(directory):
    """
    Находит дубликаты файлов в указанной директории и всех её подпапках.
    """
    # Шаг 1: Группируем все файлы по их размеру (в байтах)
    files_by_size = defaultdict(list)
    
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                # Получаем размер файла
                size = os.path.getsize(filepath)
                # Игнорируем пустые файлы (размер 0 байт), если они вам не нужны
                if size > 0: 
                    files_by_size[size].append(filepath)
            except (IOError, OSError, PermissionError):
                continue

    # Шаг 2: Вычисляем MD5 только для файлов, у которых совпадает размер
    duplicates = defaultdict(list)
    
    for size, file_paths in files_by_size.items():
        # Если файлов с таким размером больше одного — это потенциальные дубликаты
        if len(file_paths) > 1: 
            for filepath in file_paths:
                file_hash = get_md5(filepath)
                if file_hash:
                    duplicates[file_hash].append(filepath)

    # Шаг 3: Оставляем только те группы хешей, где реально больше одного файла
    duplicate_groups = [paths for paths in duplicates.values() if len(paths) > 1]
    
    return duplicate_groups

# Запуск скрипта
if __name__ == "__main__":
    # Запрашиваем путь у пользователя
    target_dir = input("Введите путь к директории для поиска дубликатов: ").strip()
    
    # Убираем кавычки, если путь был скопирован из проводника
    target_dir = target_dir.strip('\'"')
    
    if not os.path.isdir(target_dir):
        print("Ошибка: Указанная директория не существует.")
    else:
        print("Начинаю сканирование. Это может занять некоторое время...")
        
        dupe_groups = find_duplicates(target_dir)
        
        if not dupe_groups:
            print("\nДубликатов не найдено!")
        else:
            print(f"\nСканирование завершено. Найдено групп дубликатов: {len(dupe_groups)}\n")
            for i, group in enumerate(dupe_groups, 1):
                print(f"--- Группа {i} ---")
                for filepath in group:
                    print(f"  {filepath}")
                print()