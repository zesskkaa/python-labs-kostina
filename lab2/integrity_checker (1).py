"""
Основной файл проверки целостности данных.
Использует модули network_utils и crypto_utils.
Автор: Костина К.С.
Дата:03.10.2026
"""

import network_utils
import crypto_utils

def main():
    """Основная функция программы.Запрашивает IP-адрес и проверяет
целостность файла config.txt."""

    print("=" * 60)
    print("ПРОВЕРКА ЦЕЛОСТНОСТИ ДАННЫХ")
    print("=" * 60)

    #запрашиваем IP-адрес
    ip = input("Введите IP-адрес: ")

    result = network_utils.validate_ip(ip)

    if result[0]:
        print("IP-адрес корректен")

        masked_ip = network_utils.anonymize_ip(ip)
        print("замаскированный IP:", masked_ip)

        if network_utils.is_private_ip(ip):
            print("IP является частным")
        else:
            print("IP является Публичным")

    else:
        print("Ошибка:", result[1])

    #Проверка хеша файла
    print("\n--- ПровеРка файла config.txt ---")

    try:
        actual_hash = crypto_utils.calculate_file_hash("config.txt")

        with open("expected_hash.txt", "r", encoding="utf-8") as file:
            expected_hash = file.read().strip()

        print("Вычисленный хеш:", actual_hash)
        print("Эталонный хеш:", expected_hash)

        if actual_hash == expected_hash:
            print("Целостность файла подтверждена")
        else:
            print("Целостность файла нарушена")

    except FileNotFoundError:
        print("Ошибка: файл не найден.")


#Запуск программы

if __name__ == "__main__":
    main()
