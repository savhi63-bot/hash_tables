# -*- coding: utf-8 -*-
"""
Учебный проект: Хеш-таблицы.
Пункт 04: словарь на основе собственной хеш-функции.

Хранилище устроено как настоящая хеш-таблица: ключ строки -> его
хеш-значение. Из-за простоты функции (сумма ASCII-кодов) разные
строки могут давать одинаковый хеш, поэтому в ячейке храним список
пар (строка, хеш) — цепочку, как в классе HashTable.
"""

def string_hash(s):
    """Та же хеш-функция, что и в string_hash.py: сумма ASCII-кодов."""
    return sum(ord(ch) for ch in s)


def hash_dict_create(table_size=16):
    """Создаёт новый пустой хеш-словарь: список ячеек заданного размера."""
    return {"size": table_size, "buckets": [[] for _ in range(table_size)]}


def hash_dict_add(d, key):
    """Добавляет строку-ключ в словарь. Значение — хеш этой строки.

    Если ключ уже есть, его значение (хеш) не меняется — это как dict[key]
    в обычном словаре: повторная вставка того же ключа ничего не портит.
    """
    h = string_hash(key)
    idx = h % d["size"]
    bucket = d["buckets"][idx]
    for pair in bucket:
        if pair[0] == key:
            return h                     # ключ уже добавлен
    bucket.append([key, h])
    return h


def hash_dict_search(d, key):
    """Поиск по ключу. Возвращает хеш строки или None, если ключа нет.

    Внутри ячейки сравниваем сами строки, а не только хеш: так мы
    правильно обрабатываем коллизии — строки с равной суммой кодов
    не перепутаются.
    """
    h = string_hash(key)
    idx = h % d["size"]
    for pair in d["buckets"][idx]:
        if pair[0] == key:
            return pair[1]
    return None


if __name__ == "__main__":
    print("=== Пункт 04: словарь на основе хеш-функции ===")
    d = hash_dict_create(table_size=16)

    added = ["яблоко", "banana", "кот", "солнце", "python", "книга", "bridge", "лес"]
    for key in added:
        h = hash_dict_add(d, key)
        print(f"добавлен {key!r}: хеш {h}")

    print()
    print("Содержимое ячеек:")
    for i, bucket in enumerate(d["buckets"]):
        if bucket:
            print(f"  ячейка {i}: {bucket}")

    print()
    print("Поиск:")
    for key in ["banana", "лес", "груша", "python"]:
        print(f"hash_dict_search({key!r}) = {hash_dict_search(d, key)}")

    print()
    ok = all(hash_dict_search(d, k) == string_hash(k) for k in added)
    print("Проверка: все добавленные ключи на месте и дают свои хеши:", ok)

    # Повторное добавление того же ключа не создаёт дубль
    hash_dict_add(d, "banana")
    total = sum(len(b) for b in d["buckets"])
    print("После повторного добавления 'banana' пар в словаре:", total, "(ожидалось 8)")

    # Демонстрация коллизии по перестановке: 'кот' и 'ток'
    print()
    print("string_hash('кот') =", string_hash("кот"))
    print("string_hash('ток') =", string_hash("ток"))
    print("обе строки попали в одну ячейку:", d["buckets"][string_hash("кот") % 16])
