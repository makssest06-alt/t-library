import json
import os
import msvcrt
DB_FILE = "library.json"
books = []
def clr():
    os.system('cls' if os.name == 'nt' else 'clear')
def load():
    global books
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            books = json.load(f)
def save():
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)
def add_book():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     ДОБАВЛЕНИЕ КНИГИ               ║")
    print("╚════════════════════════════════════╝")
    tit = input("📖 Название: ")
    aut = input("✏️  Автор: ")
    gen = input("🏷️  Жанр: ")
    yr = input("📅 Год издания: ")
    desc = input("📝 Описание: ")
    book = {"id": len(books) + 1, "title": tit, "author": aut, "genre": gen, "year": yr, "desc": desc, "read": False, "fav": False}
    books.append(book)
    save()
    print("\n✅ Книга добавлена!")
    input("\nНажмите Enter...")
def view_books(blk):
    if not blk:
        print("\n📭 Список пуст")
        return
    print("╔════════════════════════════════════════════════════════════╗")
    print("║  №   │ Название │ Автор │ Год │ Жанр │ Статус              ║")
    print("╠════════════════════════════════════════════════════════════╣")
    for b in blk:
        st = "📕 прочитана" if b["read"] else "📘 не прочитана"
        fv = " ⭐" if b["fav"] else ""
        print(f"║ {b['id']:>3} │ {b['title'][:20]:<20} │ {b['author'][:15]:<15} │ {b['year']:<4} │ {b['genre'][:10]:<10} │ {st}{fv:<5} ║")
    print("╚════════════════════════════════════════════════════════════╝")
def sort_books(key):
    return sorted(books, key=lambda x: x[key].lower() if isinstance(x[key], str) else x[key])
def filter_books(**kwargs):
    res = books[:]
    for k, v in kwargs.items():
        if v is not None:
            res = [b for b in res if b.get(k) == v]
    return res
def search_books(qry):
    qry = qry.lower()
    return [b for b in books if qry in b["title"].lower() or qry in b["author"].lower() or qry in b["desc"].lower()]
def add_to_fav():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     ДОБАВИТЬ В ИЗБРАННОЕ           ║")
    print("╚════════════════════════════════════╝")
    view_books(books)
    bid = int(input("\nID книги: "))
    for b in books:
        if b["id"] == bid:
            b["fav"] = True
            save()
            print("\n⭐ Добавлено в избранное!")
            input("\nНажмите Enter...")
            return
    print("\n❌ Книга не найдена")
    input("\nНажмите Enter...")
def remove_from_fav():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     УДАЛИТЬ ИЗ ИЗБРАННОГО          ║")
    print("╚════════════════════════════════════╝")
    view_books([b for b in books if b["fav"]])
    bid = int(input("\nID книги: "))
    for b in books:
        if b["id"] == bid:
            b["fav"] = False
            save()
            print("\n❌ Удалено из избранного!")
            input("\nНажмите Enter...")
            return
    print("\n❌ Книга не найдена")
    input("\nНажмите Enter...")
def set_read_status():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     ИЗМЕНИТЬ СТАТУС                ║")
    print("╚════════════════════════════════════╝")
    view_books(books)
    bid = int(input("\nID книги: "))
    st = input("Статус (1 - прочитана, 0 - не прочитана): ")
    for b in books:
        if b["id"] == bid:
            b["read"] = (st == "1")
            save()
            print("\n✅ Статус изменён!")
            input("\nНажмите Enter...")
            return
    print("\n❌ Книга не найдена")
    input("\nНажмите Enter...")
def delete_book():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     УДАЛЕНИЕ КНИГИ                 ║")
    print("╚════════════════════════════════════╝")
    view_books(books)
    bid = int(input("\nID книги: "))
    for i, b in enumerate(books):
        if b["id"] == bid:
            books.pop(i)
            save()
            print("\n✅ Книга удалена!")
            input("\nНажмите Enter...")
            return
    print("\n❌ Книга не найдена")
    input("\nНажмите Enter...")
def show_favorites():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     ИЗБРАННЫЕ КНИГИ                ║")
    print("╚════════════════════════════════════╝")
    favs = [b for b in books if b["fav"]]
    view_books(favs)
    input("\nНажмите Enter...")
def menu():
    clr()
    print("╔═══════════════════════════════════════════════════╗")
    print("║           📚 T-БИБЛИОТЕКА 📚                      ║")
    print("╠═══════════════════════════════════════════════════╣")
    print("║  1. 📖 Добавить книгу                             ║")
    print("║  2. 📋 Просмотреть все книги                      ║")
    print("║  3. 🔀 Сортировать книги                          ║")
    print("║  4. 🔍 Фильтровать книги                          ║")
    print("║  5. 🔎 Поиск книги                                ║")
    print("║  6. ⭐ Добавить в избранное                       ║")
    print("║  7. ❌ Удалить из избранного                      ║")
    print("║  8. ✅ Изменить статус прочтения                  ║")
    print("║  9. 💖 Показать избранное                         ║")
    print("║ 10. 🗑️  Удалить книгу                             ║")
    print("║  0. 🚪 Выход                                      ║")
    print("╚═══════════════════════════════════════════════════╝")
def sort_menu():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     СОРТИРОВКА                     ║")
    print("╚════════════════════════════════════╝")
    print("1. По названию")
    print("2. По автору")
    print("3. По году")
    ch = input("Выбор: ")
    key = {"1": "title", "2": "author", "3": "year"}.get(ch)
    if key:
        view_books(sort_books(key))
    input("\nНажмите Enter...")
def filter_menu():
    clr()
    print("╔════════════════════════════════════╗")
    print("║     ФИЛЬТР                         ║")
    print("╚════════════════════════════════════╝")
    gen = input("Жанр (оставьте пустым, если не нужно): ")
    st = input("Статус (прочитана/не прочитана/пусто): ")
    st_val = None
    if st == "прочитана":
        st_val = True
    elif st == "не прочитана":
        st_val = False
    res = filter_books(genre=gen if gen else None, read=st_val)
    view_books(res)
    input("\nНажмите Enter...")
def main():
    load()
    while True:
        menu()
        ch = input("Выбор: ")
        if ch == "1":
            add_book()
        elif ch == "2":
            clr()
            print("╔════════════════════════════════════╗")
            print("║     ВСЕ КНИГИ                      ║")
            print("╚════════════════════════════════════╝")
            view_books(books)
            input("\nНажмите Enter...")
        elif ch == "3":
            sort_menu()
        elif ch == "4":
            filter_menu()
        elif ch == "5":
            clr()
            print("╔════════════════════════════════════╗")
            print("║     ПОИСК                          ║")
            print("╚════════════════════════════════════╝")
            qry = input("Поиск: ")
            res = search_books(qry)
            view_books(res)
            input("\nНажмите Enter...")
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
            clr()
            print("\n👋 Выход...")
            break
        else:
            print("\n❌ Неверный выбор")
            input("\nНажмите Enter...")
if __name__ == "__main__":
    main()
