"""
Лабораторная работа № 7
Вариант 1
Продвинутое ООП и обмен данными в формате JSON.
Автор: Костина К.С.
Группа: ОИБАС-21
"""

import json
import os


class Vessel:
    """Базовый класс судна"""

    def __init__(self, name, mmsi):
        """Создаёт судно с названием и идентификатором MMSI"""
        self.name = name
        self.mmsi = mmsi


class CargoShip(Vessel):
    """Дочерний класс грузового судна"""

    def __init__(self, name, mmsi, cargo_capacity):
        """создаёт грузовое судно и задаёт вместимость груза"""
        super().__init__(name, mmsi)
        if cargo_capacity < 0:
            raise ValueError("вместимость не может быть отрицательной")
        self.cargo_capacity = cargo_capacity

    def calculate_load(self, cargo_weight):
        """Проверяет, не превышает ли груз допустимую вместимость."""
        if cargo_weight < 0:
            raise ValueError("Вес груза не может быть отрицательным.")
        return cargo_weight <= self.cargo_capacity


class User:
    """Базовый класс пользователя"""

    def __init__(self, username, role):
        """создаёт пользователя с именем и ролью."""
        self.username = username
        self.role = role

    def get_permissions(self):
        """Возвращает список разрешений пользователя."""
        return []


class Admin(User):
    """Класс администратора с полным доступом."""

    def __init__(self, username):
        """Создаёт администратора."""
        super().__init__(username, "admin")

    def get_permissions(self):
        """Возвращает полный список разрешений."""
        return ["read", "write", "delete", "manage_users"]


class Guest(User):
    """Класс гостя с доступм только на чтение."""

    def __init__(self, username):
        """Создаёт гостя."""
        super().__init__(username, "guest")

    def get_permissions(self):
        """Возвращает разрешение толко на чтение."""
        return ["read"]


def export_vessels_to_json(vessels, filename):
    """Преобразует суда в список словарей и сохраняет его в JSON."""
    vessels_data = []

    for vessel in vessels:
        vessel_data = {
            "type": vessel.__class__.__name__,
            "name": vessel.name,
            "mmsi": vessel.mmsi
        }
        if isinstance(vessel, CargoShip):
            vessel_data["cargo_capacity"] = vessel.cargo_capacity
        vessels_data.append(vessel_data)

    try:
        directory = os.path.dirname(filename)
        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(vessels_data, file, indent=4, ensure_ascii=False)

        print(f"Данные о судах сохранены в файл: {filename}")
        return True
    except (OSError, TypeError, ValueError) as error:
        print(f"Ошибка сохранения JSON-файла: {error}")
        return False


def read_vessels_config(filename):
    """Читает JSON-файл и возвращает список словарей с данными судов."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            vessels_data = json.load(file)

        if not isinstance(vessels_data, list):
            print("Ошибка: в JSON-файле ожидался список судов.")
            return []

        print(f"Данные загружены из файла: {filename}")
        return vessels_data
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
        return []
    except json.JSONDecodeError:
        print(f"Ошибка: файл {filename} содержит некорректный JSON.")
        return []
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        return []


if __name__ == "__main__":
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА № 7. ВАРИАНТ 1")
    print("=" * 60)

    #Задание
    print("\n--- Задание 1. Классы Vessel и CargoShip ---")
    ship1 = Vessel("Aurora", "123456789")
    cargo_ship1 = CargoShip("Sea Star", "234567890", 5000)

    print(f"Судно: {ship1.name}, MMSI: {ship1.mmsi}")
    print(
        f"Грузовое судно: {cargo_ship1.name}, "
        f"MMSI: {cargo_ship1.mmsi}, "
        f"Вместимость: {cargo_ship1.cargo_capacity} тонн"
    )
    print(
        "Можно загрузить 3500 тонн?",
        cargo_ship1.calculate_load(3500)
    )
    print(
        "Можно загрузить 6000 тонн?",
        cargo_ship1.calculate_load(6000)
    )

    #Задание 2.
    print("\n--- Задание 2. Классы User, Admin и Guest ---")
    users = [
        Admin("admin_kristina"),
        Guest("guest_ivan"),
        User("user_petr", "user")
    ]

    for user in users:
        print(
            f"Пользователь: {user.username}, роль: {user.role}, "
            f"разрешения: {user.get_permissions()}"
        )

    #Задание 3.
    print("\n--- Задание 3. Работа с JSON ---")
    vessels = [
        ship1,
        cargo_ship1,
        CargoShip("North Wind", "345678901", 3200)
    ]

    data_directory = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "data"
    )
    json_filename = os.path.join(data_directory, "vessels.json")

    if export_vessels_to_json(vessels, json_filename):
        loaded_vessels = read_vessels_config(json_filename)
        print("\nЗагруженный список судов:")
        for vessel_data in loaded_vessels:
            print(vessel_data)
