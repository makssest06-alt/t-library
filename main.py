import json
import os
DB_FILE = "library.json"
books = []
def load():
    global books
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            books = json.load(f)
def save():
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)
def add_book():
    print("\n=== Добавление книги ===")
    tit = input("Название: ")
    aut = input("Автор: ")
    gen = input("Жанр: ")
    yr = input("Год издания: ")
    desc = input("Описание: ")
    book = {"id": len(books) + 1, "title": tit, "author": aut, "genre": gen, "year": yr, "desc": desc, "read": False, "fav": False}
    books.append(book)
    save()
    print("Книга добавлена!")
def view_books(blk):
    if not blk:
        print("Список пуст")
        return
    for b in blk:
        st = "прочитана" if b["read"] else "не прочитана"
        fv = " [Избранное]" if b["fav"] else ""
        print(f"{b['id']}. {b['title']} - {b['author']} ({b['year']}) [{b['genre']}] - {st}{fv}")
def sort_books(key):
    return sorted(books, key=lambda x: x[key].lower() if isinstance(x[key], str) else x[key])
def filter_books(**kwargs):
    res = books[:]
    for k, v in kwargs.items():
        if v:
            res = [b for b in res if b.get(k) == v]
    return res
def search_books(qry):
    qry = qry.lower()
    return [b for b in books if qry in b["title"].lower() or qry in b["author"].lower() or qry in b["desc"].lower()]
def add_to_fav():
    print("\n=== Добавление в избранное ===")
    view_books(books)
    bid = int(input("ID книги: "))
    for b in books:
        if b["id"] == bid:
            b["fav"] = True
            save()
            print("Добавлено в избранное!")
            return
    print("Книга не найдена")
def remove_from_fav():
    print("\n=== Удаление из избранного ===")
    view_books([b for b in books if b["fav"]])
    bid = int(input("ID книги: "))
    for b in books:
        if b["id"] == bid:
            b["fav"] = False
            save()
            print("Удалено из избранного!")
            return
    print("Книга не найдена")
def set_read_status():
    print("\n=== Изменение статуса ===")
    view_books(books)
    bid = int(input("ID книги: "))
    st = input("Статус (1 - прочитана, 0 - не прочитана): ")
    for b in books:
        if b["id"] == bid:
            b["read"] = (st == "1")
            save()
            print("Статус изменён!")
            return
    print("Книга не найдена")
def delete_book():
    print("\n=== Удаление книги ===")
    view_books(books)
    bid = int(input("ID книги: "))
    for i, b in enumerate(books):
        if b["id"] == bid:
            books.pop(i)
            save()
            print("Книга удалена!")
            return
    print("Книга не найдена")
def show_favorites():
    print("\n=== Избранные книги ===")
    favs = [b for b in books if b["fav"]]
    view_books(favs)
def menu():
    print("\n=== T-Библиотека ===")
    print("1. Добавить книгу")
    print("2. Просмотреть все книги")
    print("3. Сортировать книги")
    print("4. Фильтровать книги")
    print("5. Поиск книги")
    print("6. Добавить в избранное")
    print("7. Удалить из избранного")
    print("8. Изменить статус прочтения")
    print("9. Показать избранное")
    print("10. Удалить книгу")
    print("0. Выход")
def sort_menu():
    print("\nСортировка:")
    print("1. По названию")
    print("2. По автору")
    print("3. По году")
    ch = input("Выбор: ")
    key = {"1": "title", "2": "author", "3": "year"}.get(ch)
    if key:
        view_books(sort_books(key))
def filter_menu():
    print("\nФильтр:")
    gen = input("Жанр (оставьте пустым, если не нужно): ")
    st = input("Статус (прочитана/не прочитана/пусто): ")
    st_val = None
    if st == "прочитана":
        st_val = True
    elif st == "не прочитана":
        st_val = False
    res = filter_books(genre=gen if gen else None, read=st_val)
    view_books(res)
def main():
    load()
    while True:
        menu()
        ch = input("Выбор: ")
        if ch == "1":
            add_book()
        elif ch == "2":
            view_books(books)
        elif ch == "3":
            sort_menu()
        elif ch == "4":
            filter_menu()
        elif ch == "5":
            qry = input("Поиск: ")
            res = search_books(qry)
            view_books(res)
        elif ch == "6":
            add_to_fav()
        elif ch == "7":
            remove_from_fav()
        elif ch == "8":
            set_read_status()
        elif ch == "9":
            show_favorites()
        elif ch == "10":
            delete_book()
        elif ch == "0":
            print("Выход...")
            break
        else:
            print("Неверный выбор")
if __name__ == "__main__":
    main()
