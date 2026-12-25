"""
Лабораторная работа № 3
Вариант 1
Использование стандартной библиотеки Python для решения задач
мониторинга безопасности.

Автор: Костина К.С.
Группа: ОИБАС-21
"""

import math
import os
import random
from datetime import datetime


def calculate_entropy(password):
    """
    Вычисляет энтропию пароля по формуле H = L * log2(N).

    password (str): пароль для анализа.
    Возвращает кортеж: (энтропия, оценка надёжности).
    """
    if not isinstance(password, str):
        raise TypeError("Пароль должен быть строкой.")

    length = len(password)

    if length == 0:
        entropy = 0.0
    else:
        unique_chars = len(set(password))
        entropy = length * math.log2(unique_chars)

    if entropy > 40:
        level = "Высокая"
    elif entropy >= 20:
        level = "Средняя"
    else:
        level = "Низкая"

    return entropy, level


def get_file_info(filepath):
    """
    Возвращает информацию о файле: имя, размер, дату создания
    и дату последнего изменения.

    filepath (str): путь к файлу.
    Возвращает словарь с информацией о файле.
    """
    try:
        if not os.path.isfile(filepath):
            return {"ошибка": "Файл не найден."}

        file_name = os.path.basename(filepath)
        file_size = os.path.getsize(filepath)

        creation_time = os.path.getctime(filepath)
        modification_time = os.path.getmtime(filepath)

        creation_date = datetime.fromtimestamp(
            creation_time
        ).strftime("%d.%m.%Y %H:%M:%S")

        modification_date = datetime.fromtimestamp(
            modification_time
        ).strftime("%d.%m.%Y %H:%M:%S")

        return {
            "имя": file_name,
            "размер (байт)": file_size,
            "дата создания": creation_date,
            "дата последнего изменения": modification_date
        }

    except OSError as error:
        return {"ошибка": f"Не удалось получить информацию о файле: {error}"}


def generate_incident_id():
    """
    Генерирует идентификатор инцидента формата INC-YYYYMMDD-XXXX.

    Возвращает строку с уникальным идентификатором.
    """
    current_date = datetime.now().strftime("%Y%m%d")
    incident_number = random.randint(1000, 9999)

    return f"INC-{current_date}-{incident_number}"


if __name__ == "__main__":
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ (ВАРИАНТ 1)")
    print("=" * 60)

    # Задание 1. Расчёт энтропии пароля
    print("\n--- Задание 1. Энтропия пароля ---")

    test_passwords = [
        "abc",
        "password123",
        "Aa1!Bb2@Cc3#",
        "11111111",
        ""
    ]

    for password in test_passwords:
        entropy, level = calculate_entropy(password)
        print(
            f"Пароль: {password!r} | "
            f"Энтропия: {entropy:.2f} бит | "
            f"Надёжность: {level}"
        )

    # Задание 2. Получение информации о файле
    print("\n--- Задание 2. Информация о файле ---")

    current_file = os.path.abspath(__file__)
    file_info = get_file_info(current_file)

    for key, value in file_info.items():
        print(f"{key}: {value}")

    # Дополнительная проверка обработки отсутствующего файла
    print("\nПроверка отсутствующего файла:")
    print(get_file_info("nesushchestvuyushchiy_file.txt"))

    # Задание 3. Генерация идентификатора инцидента
    print("\n--- Задание 3. Генерация ID инцидента ---")

    for _ in range(3):
        print(generate_incident_id())
