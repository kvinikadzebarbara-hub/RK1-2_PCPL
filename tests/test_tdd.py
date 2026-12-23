import unittest
from main_tastks import (
    Database,
    DataTable,
    TableDatabase,
    get_one_to_many,
    get_many_to_many,
    task_b1,
    task_b2,
    task_b3,
)

class TestRK1(unittest.TestCase):
    def setUp(self):
        self.dbs = [
            Database(1, 'Аналитическая БД'),
            Database(2, 'Архивная БД'),
            Database(3, 'Оперативная БД'),
            Database(11, 'Аналитическая (резервная) БД'),
        ]

        self.tables = [
            DataTable(1, 'Аккаунты', 1200, 1),
            DataTable(2, 'Архив_заказов', 5400, 2),
            DataTable(3, 'Клиенты', 800, 3),
            DataTable(4, 'Аналитика_продаж', 350, 3),
            DataTable(5, 'Аудит_операций', 2100, 3),
        ]

        self.tables_dbs = [
            TableDatabase(1, 1),
            TableDatabase(2, 2),
            TableDatabase(3, 3),
            TableDatabase(3, 4),
            TableDatabase(3, 5),
            TableDatabase(11, 1),
        ]

        self.one_to_many = get_one_to_many(self.dbs, self.tables)
        self.many_to_many = get_many_to_many(self.dbs, self.tables, self.tables_dbs)

    def test_task_b1(self):
        expected = [
            ('Аккаунты', 'Аналитическая БД'),
            ('Архив_заказов', 'Архивная БД'),
            ('Аналитика_продаж', 'Оперативная БД'),
            ('Аудит_операций', 'Оперативная БД'),
        ]
        self.assertEqual(task_b1(self.one_to_many), expected)

    def test_task_b2(self):
        expected = [
            ('Оперативная БД', 350),
            ('Аналитическая БД', 1200),
            ('Архивная БД', 5400),
        ]
        self.assertEqual(task_b2(self.dbs, self.one_to_many), expected)

    def test_task_b3(self):
        expected = [
            ('Аккаунты', 'Аналитическая БД'),
            ('Аккаунты', 'Аналитическая (резервная) БД'),
            ('Аналитика_продаж', 'Оперативная БД'),
            ('Архив_заказов', 'Архивная БД'),
            ('Аудит_операций', 'Оперативная БД'),
            ('Клиенты', 'Оперативная БД'),
        ]
        self.assertEqual(task_b3(self.many_to_many), expected)

if __name__ == '__main__':
    unittest.main()
