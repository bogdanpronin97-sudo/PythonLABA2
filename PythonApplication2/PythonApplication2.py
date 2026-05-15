import os
import re

def create_test_environment(music_dir, tracklist_file):
    """
    Автоматически создает тестовую папку, файл со списком
    и несколько пустых аудиофайлов для демонстрации работы.
    """
    print("=== 1. Создание тестовой среды ===")
    
    # Создаем папку для музыки
    os.makedirs(music_dir, exist_ok=True)
    print(f"[+] Создана папка: {os.path.abspath(music_dir)}")

    # Создаем тестовый список треков
    tracklist_content = (
        "01. Freefall [6:12]\n"
        "02. Sunrise [4:45]\n"
        "03. Night Drive [5:20]\n"
    )
    with open(tracklist_file, 'w', encoding='utf-8') as f:
        f.write(tracklist_content)
    print(f"[+] Создан файл со списком треков: {tracklist_file}")

    # Создаем тестовые аудиофайлы (без номеров в названии)
    # Добавим один лишний файл ("Unknown Track"), которого нет в списке, для проверки
    dummy_files = ["Freefall.mp3", "Sunrise.mp3", "Night Drive.mp3", "Unknown Track.mp3"]
    for file_name in dummy_files:
        file_path = os.path.join(music_dir, file_name)
        with open(file_path, 'w') as f:
            pass  # Создаем пустой файл
        print(f"[+] Создан пустой аудиофайл: {file_name}")
    
    print("===================================\n")


def rename_music_files(music_dir, tracklist_file):
    """Переименовывает музыкальные файлы на основе текстового списка."""
    print("=== 2. Процесс переименования ===")
    track_map = {}
    line_pattern = re.compile(r"^(\d+\.\s*)(.*?)(?:\s*\[[^\]]+\])?\s*$")

    try:
        with open(tracklist_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                match = line_pattern.match(line)
                if match:
                    number_prefix = match.group(1)
                    title = match.group(2).strip()
                    track_map[title.lower()] = f"{number_prefix}{title}"
    except FileNotFoundError:
        print(f"Ошибка: Текстовый файл '{tracklist_file}' не найден.")
        return

    try:
        files = os.listdir(music_dir)
    except FileNotFoundError:
        print(f"Ошибка: Директория '{music_dir}' не найдена.")
        return

    renamed_count = 0
    for filename in files:
        old_path = os.path.join(music_dir, filename)
        if os.path.isdir(old_path):
            continue
            
        name_without_ext, ext = os.path.splitext(filename)
        cleaned_name = name_without_ext.strip().lower()
        
        if cleaned_name in track_map:
            new_filename = track_map[cleaned_name] + ext
            new_path = os.path.join(music_dir, new_filename)
            
            if filename == new_filename:
                continue
                
            try:
                os.rename(old_path, new_path)
                print(f"Успешно: '{filename}' -> '{new_filename}'")
                renamed_count += 1
            except Exception as e:
                print(f"Не удалось переименовать '{filename}': {e}")
        else:
            print(f"Пропущен (нет в списке): '{filename}'")

    print(f"\nПереименование завершено. Файлов изменено: {renamed_count}")
    print("===================================\n")


# --- Настройки путей ---
# Использование папки "test_album" в текущей директории скрипта
MUSIC_DIRECTORY = "test_album" 
TRACKLIST_TXT = os.path.join(MUSIC_DIRECTORY, "tracks.txt")

if __name__ == "__main__":
    # Сначала создаем папки и файлы для теста
    create_test_environment(MUSIC_DIRECTORY, TRACKLIST_TXT)
    
    # Затем запускаем их переименование
    rename_music_files(MUSIC_DIRECTORY, TRACKLIST_TXT)