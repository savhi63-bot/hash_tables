# -*- coding: utf-8 -*-
"""
Учебный проект: Хеш-таблицы.
Пункты 01 и 02: класс HashTable с insert, search, delete
и методом resize с перераспределением всех элементов.

Реализация методом цепочек: каждая ячейка таблицы хранит список
пар (ключ, значение). Коллизии обрабатываются естественно —
несколько разных ключей могут попасть в одну ячейку.
"""

class HashTable:
    """Хеш-таблица методом цепочек.

    size          — текущее число ячеек;
    buckets       — список ячеек, каждая — список пар [ключ, значение];
    items_count   — сколько пар реально хранится;
    resize_limit  — порог заполненности, при котором таблица удваивается
                    (среднее число пар на ячейку, коэффициент 1.0).
    """

    def __init__(self, size=8, resize_limit=1.0):
        if size < 1:
            raise ValueError("размер таблицы должен быть не меньше 1")
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.items_count = 0
        self.resize_limit = resize_limit

    def _index(self, key):
        """Номер ячейки для ключа: хеш ключа по модулю числа ячеек."""
        return hash(key) % self.size

    def insert(self, key, value):
        """Вставка или обновление пары (ключ, значение). Ожидаемо O(1)."""
        idx = self._index(key)
        bucket = self.buckets[idx]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value          # ключ уже есть — обновляем значение
                return
        bucket.append([key, value])
        self.items_count += 1
        # Если среднее число пар на ячейку превысило порог — растём.
        if self.items_count / self.size > self.resize_limit:
            self.resize()

    def search(self, key):
        """Поиск по ключу. Возвращает значение или None, если ключа нет."""
        idx = self._index(key)
        for pair in self.buckets[idx]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        """Удаление по ключу. Возвращает True, если ключ найден и удалён."""
        idx = self._index(key)
        bucket = self.buckets[idx]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self.items_count -= 1
                return True
        return False

    def resize(self):
        """Удвоение таблицы и перераспределение всех элементов.

        Старые ячейки разбираются по парам, каждая пара вставляется
        в новую таблицу заново: с удвоением размера меняется и номер
        ячейки (hash(key) % новый размер), поэтому хранить «старые
        индексы» бессмысленно — элементы честно перераспределяются.
        Суммарная работа — O(n): каждая пара вынимается и вставляется
        один раз.
        """
        old_buckets = self.buckets
        self.size *= 2
        self.buckets = [[] for _ in range(self.size)]
        self.items_count = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    def load_factor(self):
        """Коэффициент заполнения: среднее число пар на ячейку."""
        return self.items_count / self.size

    def __repr__(self):
        rows = [f"  ячейка {i}: {bucket}" for i, bucket in enumerate(self.buckets)]
        return "HashTable(\n" + "\n".join(rows) + f"\n  заполненность {self.load_factor():.2f})"


if __name__ == "__main__":
    # --- Пункт 01: базовые операции ---
    print("=== Пункт 01: базовые операции ===")
    ht = HashTable(size=8)
    ht.insert("apple", 150)
    ht.insert("banana", 70)
    ht.insert("cherry", 500)
    print("search('banana'):", ht.search("banana"))
    print("search('pear')  :", ht.search("pear"))
    ht.insert("banana", 75)                # обновление существующего ключа
    print("после обновления search('banana'):", ht.search("banana"))
    print("delete('apple'):", ht.delete("apple"))
    print("delete('apple') повторно:", ht.delete("apple"))
    print("search('apple') после удаления:", ht.search("apple"))
    print()

    # --- Пункт 02: resize на таблице с начальным размером 5 ---
    print("=== Пункт 02: resize (начальный размер 5, добавляем 10 элементов) ===")
    ht = HashTable(size=5, resize_limit=100.0)   # рост отключим, чтобы показать resize вручную
    keys = [f"ключ_{i}" for i in range(10)]
    for i, k in enumerate(keys):
        ht.insert(k, i * i)
    print("10 пар вставлены. Состояние до resize:")
    print(ht)
    print()
    ht.resize()
    print("Состояние после resize():")
    print(ht)
    print()
    # Проверка: все 10 пар дошли до новых ячеек без потерь
    ok = all(ht.search(k) == v for k, v in zip(keys, [i * i for i in range(10)]))
    print("Проверка: все 10 пар доступны после resize:", ok)
    print("search('ключ_7'):", ht.search("ключ_7"))

    # Автоматический рост: таблица удваивается сама при заполненности > 1.0
    print()
    print("=== Дополнительно: автоматический рост при вставке 10-й пары ===")
    ht = HashTable(size=5)
    for i in range(10):
        ht.insert(f"k{i}", i)
        print(f"после вставки k{i}: размер {ht.size}, пар {ht.items_count}, заполненность {ht.load_factor():.2f}")
