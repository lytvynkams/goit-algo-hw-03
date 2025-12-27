import sys
from pathlib import Path
import shutil


def copy_files_recursive(source_dir: Path, dest_dir: Path):
    try:
        for item in source_dir.iterdir():
            if item.is_dir():
                # Рекурсивно обходимо піддиректорії
                copy_files_recursive(item, dest_dir)

            elif item.is_file():
                # Отримуємо розширення файлу без крапки
                ext = item.suffix[1:] if item.suffix else "no_extension"

                # Створюємо директорію для цього типу файлів
                target_dir = dest_dir / ext
                target_dir.mkdir(parents=True, exist_ok=True)

                # Копіюємо файл
                shutil.copy2(item, target_dir)
                print(f"Скопійовано: {item} → {target_dir}")

    except PermissionError:
        print(f"Немає доступу до: {source_dir}")
    except Exception as e:
        print(f"Помилка: {e}")


def main():
    if len(sys.argv) < 2:
        print("Використання: python script.py <source_dir> [destination_dir]")
        sys.exit(1)

    source = Path(sys.argv[1])

    if not source.exists() or not source.is_dir():
        print("Вихідна директорія не існує або не є директорією")
        sys.exit(1)

    # Директорія призначення
    destination = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")
    destination.mkdir(exist_ok=True)

    copy_files_recursive(source, destination)


if __name__ == "__main__":
    main()
