"""
Модуль шифрования/дешифрования текста шифром Цезаря.
Поддерживает русский и английский алфавиты.
Знаки препинания, пробелы и цифры не меняются.
"""

RUS_LOWER = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
RUS_UPPER = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

ENG_LOWER = "abcdefghijklmnopqrstuvwxyz"
ENG_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def cipher(text: str, shift: int, decrypt: bool = False) -> str:
    """
    Шифрует или дешифрует текст шифром Цезаря.

    Параметры:
        text (str): исходный текст
        shift (int): величина сдвига (целое число)
        decrypt (bool): True - дешифровать, False - зашифровать

    Возвращает:
        str: преобразованный текст

    Исключения:
        ValueError: если текст пустой или сдвиг не целое число
    """

    if not text or not text.strip():
        raise ValueError("Ошибка: Текст не может быть пустым!")
    
    if not isinstance(shift, int):
        raise ValueError("Ошибка: Сдвиг должен быть целым числом!")

    if decrypt:
        shift = -shift
    
    result = []

    for char in text:
        if char in RUS_LOWER:
            idx = RUS_LOWER.index(char)
            new_idx = (idx + shift) % 33
            result.append(RUS_LOWER[new_idx])
        
        elif char in RUS_UPPER:
            idx = RUS_UPPER.index(char)
            new_idx = (idx + shift) % 33
            result.append(RUS_UPPER[new_idx])

        elif char in ENG_LOWER:
            idx = ENG_LOWER.index(char)
            new_idx = (idx + shift) % 26
            result.append(ENG_LOWER[new_idx])
        
        elif char in ENG_UPPER:
            idx = ENG_UPPER.index(char)
            new_idx = (idx + shift) % 26
            result.append(ENG_UPPER[new_idx])

        else:
            result.append(char)
    
    return "".join(result)