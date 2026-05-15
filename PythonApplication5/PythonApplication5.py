#!/usr/bin/env python3
# reorganize.py

import argparse
import shutil
from pathlib import Path
from datetime import datetime


def move_file(file_path: Path, target_dir: Path):
    """
    Перемещает файл в указанную папку.
    Если файл уже существует — добавляет суффикс.
    """

    target_dir.mkdir(exist_ok=True)

    destination = target_dir / file_path.name

    counter = 1
    while destination.exists():
        destination = target_dir / f"{file_path.stem}_{counter}{file_path.suffix}"
        counter += 1

    shutil.move(str(file_path), str(destination))


def main():

    parser = argparse.ArgumentParser(
        description="Сортировка файлов по возрасту и размеру"
    )

    parser.add_argument(
        "--source",
        required=True,
        help="Путь к директории"
    )

    parser.add_argument(
        "--days",
        type=int,
        required=True,
        help="Файлы старше этого количества дней попадут в Archive"
    )

    parser.add_argument(
        "--size",
        type=int,
        required=True,
        help="Файлы меньше этого размера попадут в Small"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)

    # Создаем папку source автоматически
    if not source_dir.exists():
        source_dir.mkdir(parents=True)
        print(f"Создана директория: {source_dir}")

    archive_files = []
    small_files = []

    now = datetime.now()

    # Проверяем файлы в папке
    for item in source_dir.iterdir():

        # Пропускаем папки
        if not item.is_file():
            continue

        stat = item.stat()

        # Возраст файла
        modified_time = datetime.fromtimestamp(stat.st_mtime)
        age_days = (now - modified_time).days

        # Размер файла
        file_size = stat.st_size

        if age_days > args.days:
            archive_files.append(item)

        if file_size < args.size:
            small_files.append(item)

    # Перемещение старых файлов
    if archive_files:

        archive_dir = source_dir / "Archive"

        for file in archive_files:
            if file.exists():
                move_file(file, archive_dir)

        print(f"Перемещено в Archive: {len(archive_files)} файлов")

    # Перемещение маленьких файлов
    if small_files:

        small_dir = source_dir / "Small"

        for file in small_files:
            if file.exists():
                move_file(file, small_dir)

        print(f"Перемещено в Small: {len(small_files)} файлов")

    if not archive_files and not small_files:
        print("Подходящих файлов не найдено")

    print("Готово.")


if __name__ == "__main__":
    main()