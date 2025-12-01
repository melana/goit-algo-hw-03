from pathlib import Path
from shutil import copyfile
import sys


def read_folder(source: Path, dist: Path) -> None: # основна функція, яка читає і копіює файли
    for el in source.iterdir():
        if el.is_dir():
            read_folder(el, dist)
        else:
            copy_file(el, dist)


def copy_file(file: Path, dist: Path) -> None: # функція копіювання файлів
    ext = file.suffix
    if not ext:  # обробка файлів без розширення
         ext = "no_extension"
    new_path = dist / ext
    new_path.mkdir(exist_ok=True, parents=True)
    copyfile(file, new_path / file.name)


def main():
    # обробка аргументів командного рядка
    if len(sys.argv) < 2:
        print("Потрібно вказати принаймні вихідну директорію")
        sys.exit(1)
    elif len(sys.argv) > 3:
        print("Потрібно вказати вхідну та вихідну(опційно) директорію")
        sys.exit(1)

    source_path = Path(sys.argv[1])
    
    if not source_path.exists() or not source_path.is_dir(): # перевірка існування вихідної директорії
        print(f"Помилка: Директорія {source_path} не існує")
        sys.exit(1)
    
    if len(sys.argv) > 2:
        dest_path = Path(sys.argv[2])
    else:
        dest_path = Path("dist")  # за замовчуванням
    
    dest_path.mkdir(exist_ok=True, parents=True) # створення директорії призначення
    
    try:
        read_folder(source_path, dest_path)
        print("Копіювання завершено успішно!")
    except Exception as e:
        print(f"Помилка під час копіювання: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()