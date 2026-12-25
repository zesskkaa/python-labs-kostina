"""
Лабораторная работа № 8
Вариант 1
Прикладные инструменты ИБ: хеширование и сети.
Автор: Костина К.С.
Группа: ОИБАС-21
"""

import hashlib
import hmac
import os
import socket


def hash_string(text, algorithm="md5"):
    """Вычисляет хеш переданной строки выбранным алгоритмом"""
    try:
        # Проверяем тип аргумента перед преобразованием в байты.
        if not isinstance(text, str):
            raise TypeError("аргумент text должен быть строкой")

        # Переводим строку в байты и вычисляем хеш.
        hasher = hashlib.new(algorithm)
        hasher.update(text.encode("utf-8"))
        return hasher.hexdigest()
    except TypeError as error:
        print(f"Ошибка типа данных: {error}")
        return None
    except ValueError:
        print(f"Ошибка: алгоритм {algorithm} не поддерживается.")
        return None


def scan_port_range(host, start_port, end_port):
    """Проверяет порты в заданном диапазоне и возвращает список открытых."""
    open_ports = []

    # Проверяем корректность диапазона портов.
    if not isinstance(start_port, int) or not isinstance(end_port, int):
        print("Ошибка: номера портов должны быть целыми числами.")
        return open_ports

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("Ошибка:указан некорректный диапазон портов.")
        return open_ports

    # Проверка выполняется только для хоста, к которому есть разрешение.
    for port in range(start_port, end_port + 1):
        try:
            # Для каждого порта создаём отдельный TCP-сокет.
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(0.5)
                result = sock.connect_ex((host, port))

                if result == 0:
                    open_ports.append(port)

        except socket.timeout:
            # Если соединение не установлено за 0,5 секунды, идём дальше.
            continue
        except socket.gaierror:
            print(f"ошибка:не удалось определить адрес хоста {host}.")
            return open_ports
        except OSError as error:
            print(f"Сетевая ошибка при проверке порта {port}: {error}")
            continue

    return open_ports


def verify_integrity(filepath, expected_hash):
    """сравнивает SHA-256 файла с эталонным хешем и возвращает результат."""
    try:
        hasher = hashlib.sha256()

        # Читаем файл блоками, чтобы не загружать его целиком в память.
        with open(filepath, "rb") as file:
            for block in iter(lambda: file.read(4096), b""):
                hasher.update(block)

        actual_hash = hasher.hexdigest()

        if not isinstance(expected_hash, str):
            return False, "Эталонный хеш должен быть строкой."

        # Сравниваем хеши без зависимости от регистра символов.
        if hmac.compare_digest(actual_hash, expected_hash.lower()):
            return True, "Целостность подтверждена"

        return False, "Хеши не совпадают: файл был изменён или эталон неверен."

    except FileNotFoundError:
        return False, f"Файл {filepath} не найден."
    except PermissionError:
        return False, f"Нет прав на чтение файла {filepath}."
    except OSError as error:
        return False, f"Ошибка при чтении файла: {error}"


# --- Демонстрация работы всех функций ---
if __name__ == "__main__":
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА № 8. ВАРИАНТ 1")
    print("=" * 60)

    # Задание 1. Вычисление хеша строки.
    print("\n--- Задание 1. Хеширование строки ---")
    text_for_hash = "Информационная безопасность на водном транспорте"
    string_hash = hash_string(text_for_hash)
    print(f"Исходная строка: {text_for_hash}")
    print(f"Хеш MD5: {string_hash}")

    # Задание 2. Проверка небольшого диапазона портов
    # на локальном компьютере (127.0.0.1).
    print("\n--- Задание 2. Проверка диапазона портов ---")
    local_host = "127.0.0.1"
    open_ports = scan_port_range(local_host, 8000, 8002)
    print(f"Открытые порты на {local_host}: {open_ports}")

    # Задание 3. Проверка целостности тестового файла.
    print("\n--- Задание 3. Проверка целостности файла ---")
    data_directory = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "data"
    )
    test_filepath = os.path.join(data_directory, "test_integrity.txt")

    try:
        os.makedirs(data_directory, exist_ok=True)

        with open(test_filepath, "w", encoding="utf-8") as file:
            file.write("Тестовый файл для проверки целостности данных.")

        # Получаем эталонный SHA-256 для демонстрационного файла.
        with open(test_filepath, "rb") as file:
            expected_hasher = hashlib.sha256()
            for block in iter(lambda: file.read(4096), b""):
                expected_hasher.update(block)
        expected_hash = expected_hasher.hexdigest()

        print(f"Эталонный SHA-256: {expected_hash}")
        result, message = verify_integrity(test_filepath, expected_hash)
        print(f"Результат проверки: {result}")
        print(f"Сообщение: {message}")

        # Дополнительно проверяем случай несовпадения хешей.
        result, message = verify_integrity(test_filepath, "0" * 64)
        print(f"\nПроверка с неверным хешем: {result}")
        print(f"Сообщение: {message}")

    except OSError as error:
        print(f"Ошибка при создании тестового файла: {error}")
