"""
Главный скрипт текстового процессора
"""

from modules import caesar_cipher


def show_menu():
    """Показывает главное меню"""
    print("\n" + "=" * 40)
    print("        ТЕКСТОВЫЙ ПРОЦЕССОР")
    print("=" * 40)
    print("1. Шифратор Цезаря")
    print("0. Выход")
    print("=" * 40)


def caesar_menu():
    """Меню для шифратора Цезаря"""
    print("\n--- Шифратор Цезаря ---")

    text = input("Введите текст: ")

    try:
        shift = int(input("Введите сдвиг (целое число): "))
    except ValueError:
        print("Ошибка: Сдвиг должен быть целым числом!")
        return
    
    # Выбор режима
    print("1 - Зашифровать")
    print("2 - Расшифровать")
    mode = input("Выберите режим (1 или 2): ")
    
    decrypt = (mode == "2")

    try:
        result = caesar_cipher.cipher(text, shift, decrypt)
        print("\n" + "=" * 40)
        print("РЕЗУЛЬТАТ:")
        print(result)
        print("=" * 40)
    except ValueError as e:
        print(f"\nОшибка: {e}")


def main():
    """Главная функция программы"""
    while True:
        show_menu()
        choice = input("Ваш выбор: ")
        
        if choice == "1":
            caesar_menu()
        elif choice == "0":
            print("\nДо свидания!")
            break
        else:
            print("\nОшибка: Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()