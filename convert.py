import re
import os

def convert_github_to_obsidian(text):
    # Преобразует ссылки из формата GitHub Wiki в формат Obsidian
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'[[\2|\1]]', text)

def convert_obsidian_to_github(text):
    # Преобразует ссылки из формата Obsidian в формат GitHub Wiki
    return re.sub(r'\[\[([^\]]+)\|([^\]]+)\]\]', r'[\2](\1)', text)

def process_file(file_path, conversion_func):
    # Открывает и обрабатывает файл, используя заданную функцию преобразования
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()
    
    # Преобразует текст
    converted_text = conversion_func(text)

    # Сохраняет результат в новый файл (или перезаписывает оригинал)
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(converted_text)

def process_all_md_files(directory, conversion_func):
    # Проходит по всем файлам в директории и обрабатывает .md файлы
    for filename in os.listdir(directory):
        if filename.endswith('.md'):
            file_path = os.path.join(directory, filename)
            print(f'Обрабатываю файл: {file_path}')
            process_file(file_path, conversion_func)

# Выберите, какой тип преобразования использовать
conversion_choice = input("Введите '1' для преобразования GitHub -> Obsidian или '2' для Obsidian -> GitHub: ")

# Убедитесь, что введен правильный выбор
if conversion_choice == '1':
    conversion_func = convert_github_to_obsidian
elif conversion_choice == '2':
    conversion_func = convert_obsidian_to_github
else:
    print("Некорректный выбор. Завершаем выполнение.")
    exit()

# Укажите директорию с файлами .md
directory = './docs'  # Текущая директория
process_all_md_files(directory, conversion_func)
