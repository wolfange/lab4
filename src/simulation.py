import random

from .book import Book, FictionBook, NonFictionBook
from .library import Library


SAMPLE_TITLES = [
    "Война и мир", "Преступление и наказание", "Мастер и Маргарита",
    "1984", "Гарри Поттер", "Властелин колец", "Анна Каренина",
    "Братья Карамазовы", "Идиот", "Отцы и дети", "Евгений Онегин",
    "Мертвые души", "Герой нашего времени", "Обломов", "Горе от ума"
]

SAMPLE_AUTHORS = [
    "Лев Толстой", "Федор Достоевский", "Михаил Булгаков",
    "Джордж Оруэлл", "Джоан Роулинг", "Джон Толкин",
    "Александр Пушкин", "Николай Гоголь", "Михаил Лермонтов",
    "Иван Тургенев", "Александр Грибоедов", "Иван Гончаров"
]

SAMPLE_GENRES = [
    "Роман", "Детектив", "Фантастика", "Фэнтези", "Классика",
    "Драма", "Комедия", "Триллер", "Научная литература", "История"
]

SAMPLE_TOPICS = [
    "Математика", "Физика", "История", "Философия", "Психология",
    "Экономика", "Биология", "Химия", "Программирование"
]


def _generate_random_book() -> Book:
    """
    Генерация случайной книги.
    
    Returns:
        Случайная книга (FictionBook или NonFictionBook)
    """
    title = random.choice(SAMPLE_TITLES)
    author = random.choice(SAMPLE_AUTHORS)
    year = random.randint(1800, 2024)
    genre = random.choice(SAMPLE_GENRES)
    isbn = f"978-{random.randint(100000000, 999999999)}"
    
    if random.random() < 0.6:
        rating = round(random.uniform(3.0, 10.0), 1)
        return FictionBook(title, author, year, genre, isbn, rating)
    else:
        topic = random.choice(SAMPLE_TOPICS)
        return NonFictionBook(title, author, year, genre, isbn, topic)


def _log_event(step: int, message: str) -> None:
    """
    Вывод события симуляции в консоль.
    
    Args:
        step: Номер шага
        message: Сообщение о событии
    """
    print(f"[Шаг {step:3d}] {message}")


def run_simulation(steps: int = 20, seed: int | None = None) -> None:
    """
    Выполнение симуляции библиотеки.
    
    На каждом шаге происходит одно случайное событие:
    - добавление новой книги
    - удаление случайной книги
    - поиск по автору
    - поиск по жанру
    - поиск по году
    - обновление индекса
    - попытка получить книгу, которой нет
    
    Args:
        steps: Количество шагов симуляции (по умолчанию 20)
        seed: Seed для генератора случайных чисел (опционально)
    """
    if seed is not None:
        random.seed(seed)
        print(f"=== Симуляция библиотеки (seed={seed}, steps={steps}) ===\n")
    else:
        print(f"=== Симуляция библиотеки (steps={steps}) ===\n")
    
    library = Library()
    
    for i in range(3):
        book = _generate_random_book()
        library.add_book(book)
        _log_event(0, f"Начальная книга добавлена: {book.title} ({book.author})")
    
    print()
    
    events = [
        "add_book",
        "remove_random_book",
        "search_by_author",
        "search_by_genre",
        "search_by_year",
        "update_index",
        "search_nonexistent_book",
        "search_by_isbn",
    ]
    
    for step in range(1, steps + 1):
        event = random.choice(events)
        
        if event == "add_book":
            book = _generate_random_book()
            library.add_book(book)
            _log_event(step, f"Добавлена книга: {book.title} ({book.author}, {book.year})")
        
        elif event == "remove_random_book":
            if len(library) > 0:
                all_books = library.get_all_books()
                book_to_remove = random.choice(list(all_books))
                library.remove_book(book_to_remove)
                _log_event(step, f"Удалена книга: {book_to_remove.title} (ISBN: {book_to_remove.isbn})")
            else:
                _log_event(step, "Попытка удаления: библиотека пуста")
        
        elif event == "search_by_author":
            if len(library) > 0:
                all_books = library.get_all_books()
                author = random.choice([book.author for book in all_books])
                results = library.find_by_author(author)
                _log_event(step, f"Поиск по автору '{author}': найдено {len(results)} книг")
                if results:
                    for book in results[:3]:
                        _log_event(step, f"  - {book.title} ({book.year})")
            else:
                _log_event(step, "Поиск по автору: библиотека пуста")
        
        elif event == "search_by_genre":
            if len(library) > 0:
                all_books = library.get_all_books()
                genre = random.choice([book.genre for book in all_books])
                results = library.find_by_genre(genre)
                _log_event(step, f"Поиск по жанру '{genre}': найдено {len(results)} книг")
                if results:
                    for book in results[:3]:
                        _log_event(step, f"  - {book.title} ({book.author})")
            else:
                _log_event(step, "Поиск по жанру: библиотека пуста")
        
        elif event == "search_by_year":
            if len(library) > 0:
                all_books = library.get_all_books()
                year = random.choice([book.year for book in all_books])
                results = library.find_by_year(year)
                _log_event(step, f"Поиск по году {year}: найдено {len(results)} книг")
                if results:
                    for book in results[:3]:
                        _log_event(step, f"  - {book.title} ({book.author})")
            else:
                _log_event(step, "Поиск по году: библиотека пуста")
        
        elif event == "update_index":
            library.update_indexes()
            _log_event(step, f"Обновлены индексы библиотеки (всего книг: {len(library)})")
        
        elif event == "search_nonexistent_book":
            fake_isbn = f"978-{random.randint(100000000, 999999999)}"
            book = library.find_by_isbn(fake_isbn)
            if book is None:
                _log_event(step, f"Поиск несуществующей книги (ISBN: {fake_isbn}): не найдена")
            else:
                _log_event(step, f"Поиск несуществующей книги (ISBN: {fake_isbn}): найдена (неожиданно!)")
        
        elif event == "search_by_isbn":
            if len(library) > 0:
                all_books = library.get_all_books()
                book = random.choice(list(all_books))
                found = library.find_by_isbn(book.isbn)
                if found:
                    _log_event(step, f"Поиск по ISBN {book.isbn}: найдена '{found.title}'")
                else:
                    _log_event(step, f"Поиск по ISBN {book.isbn}: не найдена")
            else:
                _log_event(step, "Поиск по ISBN: библиотека пуста")
    
    print(f"\n=== Симуляция завершена. В библиотеке {len(library)} книг ===")
