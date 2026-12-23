from operator import itemgetter

class Database:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class DataTable:
    def __init__(self, id, name, rows, db_id):
        self.id = id
        self.name = name
        self.rows = rows
        self.db_id = db_id

class TableDatabase:
    def __init__(self, db_id, table_id):
        self.db_id = db_id
        self.table_id = table_id

def get_one_to_many(dbs, tables):
    return [
        (t.name, t.rows, d.name)
        for d in dbs
        for t in tables
        if t.db_id == d.id
    ]

def get_many_to_many(dbs, tables, tables_dbs):
    many_to_many_temp = [
        (d.name, td.db_id, td.table_id)
        for d in dbs
        for td in tables_dbs
        if d.id == td.db_id
    ]
    return [
        (t.name, t.rows, db_name)
        for db_name, db_id, table_id in many_to_many_temp
        for t in tables
        if t.id == table_id
    ]

def task_b1(one_to_many):
    return [
        (name, db)
        for name, _, db in one_to_many
        if name.startswith('А')
    ]

def task_b2(dbs, one_to_many):
    res_unsorted = []
    for d in dbs:
        d_tables = [item for item in one_to_many if item[2] == d.name]
        if d_tables:
            d_min = min(rows for _, rows, _ in d_tables)
            res_unsorted.append((d.name, d_min))
    return sorted(res_unsorted, key=itemgetter(1))

def task_b3(many_to_many):
    res = sorted(many_to_many, key=itemgetter(0))
    return [(name, db) for name, _, db in res]

def main():
    dbs = [
        Database(1, 'Аналитическая БД'),
        Database(2, 'Архивная БД'),
        Database(3, 'Оперативная БД'),
        Database(11, 'Аналитическая (резервная) БД'),
        Database(22, 'Архивная (резервная) БД'),
        Database(33, 'Оперативная (резервная) БД'),
    ]

    tables = [
        DataTable(1, 'Аккаунты', 1200, 1),
        DataTable(2, 'Архив_заказов', 5400, 2),
        DataTable(3, 'Клиенты', 800, 3),
        DataTable(4, 'Аналитика_продаж', 350, 3),
        DataTable(5, 'Аудит_операций', 2100, 3),
    ]

    tables_dbs = [
        TableDatabase(1, 1),
        TableDatabase(2, 2),
        TableDatabase(3, 3),
        TableDatabase(3, 4),
        TableDatabase(3, 5),
        TableDatabase(11, 1),
        TableDatabase(22, 2),
        TableDatabase(33, 3),
        TableDatabase(33, 4),
        TableDatabase(33, 5),
    ]

    one_to_many = get_one_to_many(dbs, tables)
    many_to_many = get_many_to_many(dbs, tables, tables_dbs)

    print('Задание В1')
    for name, db in task_b1(one_to_many):
        print(f'  таблица «{name}» — БД «{db}»')

    print('\nЗадание В2')
    for name, mn in task_b2(dbs, one_to_many):
        print(f'  БД «{name}»: минимальное число записей = {mn}')

    print('\nЗадание В3')
    for name, db in task_b3(many_to_many):
        print(f'  таблица «{name}» — БД «{db}»')


if __name__ == '__main__':
    main()
