"""
Модуль для работы с хешами.Содержит функции вычисления хеша строки и файла,
а также проверки целостности данных.
Автор:Костина К.С.
Дата:03.10.2026 
"""

import hashlib

# Задание 2.1.Вычисление хеша строки

def calculate_hash(data, algorithm="sha256"):
    """Вычисление хеша строки.
Параметры: data (str): данные для хеширования.algorithm (str): алгоритм хеширования.
Возвращает: str: хеш строки в шестнадцатеричном формате. """

    hash_object = hashlib.new(algorithm)
    hash_object.update(data.encode("utf-8"))

    return hash_object.hexdigest()

# Задание 2.2.Вычисление хеша файла

def calculate_file_hash(filepath, algorithm="sha256"):
    """Вычисление хеша файла.
Параметры: filepath (str): путь к файлу.
algorithm (str): алгоритм хеширования.
Возвращает:str: хеш файла. """

    hash_object = hashlib.new(algorithm)

    with open(filepath, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            hash_object.update(data)

    return hash_object.hexdigest()


# Задание 2.3.Проверка целостности данных

def verify_checksum(data, expected_hash, algorithm="sha256"):
    """
    Проверка целостности данных.
    Параметры:
    data (str): исходные данные.
    expected_hash (str): эталонный хеш.
    algorithm (str): алгоритм хеширования.
    Возвращает:
    bool: True, если хеши совпадают, иначе False.
    """

    actual_hash = calculate_hash(data, algorithm)

    return actual_hash == expected_hash.strip()


# Тестирование модуля

if __name__ == "__main__":
    print("=== Тестирование crypto_utils ===")

    data = "Информационная безопасность"

    hash_value = calculate_hash(data)
    print("Хеш строки:", hash_value)

    print("Проверка целостности:",
          verify_checksum(data, hash_value))

    print("Хеш файла config.txt:")

    try:
        print(calculate_file_hash("config.txt"))
    except OSError:
        print("Ошибка: файл config.txt не найден или не удалось его прочитать")
