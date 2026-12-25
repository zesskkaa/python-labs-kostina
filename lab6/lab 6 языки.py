"""
Лабораторная работа № 6
Вариант 1
Введение в объектно-ориентированное программирование в Python.

Автор: Костина К.С.
Группа: ОИБАС-21
"""


class User:
    """Класс пользователя системы."""

    def __init__(self, username, password, role, is_blocked=False):
        """
        Создаёт пользователя.

        username (str): имя пользователя.
        password (str): пароль пользователя.
        role (str): роль пользователя.
        is_blocked (bool): статус блокировки.
        """
        self.username = username
        self.password = password
        self.role = role
        self.is_blocked = is_blocked

    def check_password(self, input_password):
        """Проверяет введённый пароль и возвращает True или False."""
        return self.password == input_password

    def block_user(self):
        """Блокирует пользователя."""
        self.is_blocked = True
        print(f"Пользователь {self.username} заблокирован.")


class AccessControl:
    """Класс для проверки разрешений пользователей."""

    def __init__(self, permissions):
        """
        Создаёт систему контроля доступа.

        permissions (dict): словарь ролей и разрешённых действий.
        """
        self.permissions = permissions

    def check_permission(self, role, action):
        """Проверяет, разрешено ли роли выполнить указанное действие."""
        return action in self.permissions.get(role, [])


class Incident:
    """Класс инцидента безопасности."""

    def __init__(self, severity, description):
        """
        Создаёт инцидент.

        severity (int): уровень серьёзности от 1 до 10.
        description (str): описание инцидента.
        """
        if not isinstance(severity, int) or not 1 <= severity <= 10:
            raise ValueError("Уровень серьёзности должен быть от 1 до 10.")

        self.severity = severity
        self.description = description

    def is_critical(self):
        """Возвращает True, если уровень инцидента не меньше 8."""
        return self.severity >= 8


if __name__ == "__main__":
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА № 6. ВАРИАНТ 1")
    print("=" * 60)

    # Задание 1. cоздание пользователя и проверка пароля
    print("Задание 1.")

    user1 = User("kristina", "Qwerty123", "user")
    user2 = User("admin", "Admin123", "admin")

    print(f"Пользователь: {user1.username}")
    print(f"Роль: {user1.role}")
    print(f"Проверка правильного пароля: {user1.check_password('Qwerty123')}")
    print(f"Проверка неправильного пароля: {user1.check_password('12345')}")
    print(f"Статус блокировки до блокировки: {user1.is_blocked}")

    user1.block_user()
    print(f"Статус блокировки после блокировки: {user1.is_blocked}")

    # Задание 2. Проверка разрешений для разных ролей
    print("Задание 2. AccessControl")

    permissions = {
        "admin": ["read", "write", "delete"],
        "user": ["read"]
    }

    access_control = AccessControl(permissions)

    print(
        "Может ли admin читать?",
        access_control.check_permission("admin", "read")
    )
    print(
        "Может ли admin удалять?",
        access_control.check_permission("admin", "delete")
    )
    print(
        "Может ли user читать?",
        access_control.check_permission("user", "read")
    )
    print(
        "Может ли user удалять?",
        access_control.check_permission("user", "delete")
    )
    print(
        "Может ли неизвестная роль писать?",
        access_control.check_permission("guest", "write")
    )

    # Задание 3. Создание и фильтрация инцидентов
    print("Задание 3. Incident")

    incidents = [
        Incident(3, "Незначительная ошибка системы"),
        Incident(6, "Подозрительная активность"),
        Incident(8, "Попытка несанкционированного доступа"),
        Incident(10, "Критический сбой системы"),
        Incident(5, "Несколько неудачных попыток входа")
    ]

    print("Все инциденты:")
    for incident in incidents:
        print(
            f"Уровень: {incident.severity}, "
            f"Описание: {incident.description}, "
            f"Критический: {incident.is_critical()}"
        )

    critical_incidents = list(
        filter(lambda incident: incident.is_critical(), incidents)
    )

    print("\nТолько критические инциденты:")
    for incident in critical_incidents:
        print(
            f"Уровень: {incident.severity}, "
            f"Описание: {incident.description}"
        )

        
