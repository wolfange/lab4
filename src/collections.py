from .book import Book


class BookCollection:
    """
    Пользовательская списочная коллекция книг через композицию.
    
    Поддерживает:
    - __getitem__ (индексы и срезы)
    - __iter__
    - __len__
    - методы добавления/удаления
    """
    
    def __init__(self, books: list[Book] | None = None):
        """
        Инициализация коллекции книг.
        
        Args:
            books: Начальный список книг (опционально)
        """
        self._books: list[Book] = list(books) if books else []
    
    def __getitem__(self, key: int | slice) -> Book | 'BookCollection':
        """
        Доступ к книге по индексу или срез коллекции.
        
        Args:
            key: Индекс или срез
            
        Returns:
            Книга или новая коллекция (для среза)
        """
        if isinstance(key, slice):
            return BookCollection(self._books[key])
        return self._books[key]
    
    def __setitem__(self, key: int | slice, value: Book | list[Book]) -> None:
        """
        Установка книги по индексу или срезу.
        
        Args:
            key: Индекс или срез
            value: Книга или список книг
        """
        if isinstance(key, slice):
            if not isinstance(value, list):
                raise TypeError("Для среза требуется список книг")
            self._books[key] = value
        else:
            if not isinstance(value, Book):
                raise TypeError("Значение должно быть экземпляром Book")
            self._books[key] = value
    
    def __delitem__(self, key: int | slice) -> None:
        """
        Удаление книги по индексу или срезу.
        
        Args:
            key: Индекс или срез
        """
        del self._books[key]
    
    def __len__(self) -> int:
        """
        Возвращает количество книг в коллекции.
        
        Returns:
            Количество книг
        """
        return len(self._books)
    
    def __iter__(self):
        """
        Итератор по коллекции книг.
        
        Returns:
            Итератор книг
        """
        return iter(self._books)
    
    def __repr__(self) -> str:
        """
        Строковое представление коллекции.
        
        Returns:
            Строка с информацией о коллекции
        """
        return f"BookCollection({len(self._books)} books)"
    
    def __contains__(self, item: Book) -> bool:
        """
        Проверка наличия книги в коллекции.
        
        Args:
            item: Книга для проверки
            
        Returns:
            True, если книга есть в коллекции
        """
        return item in self._books
    
    def append(self, book: Book) -> None:
        """
        Добавление книги в конец коллекции.
        
        Args:
            book: Книга для добавления
        """
        if not isinstance(book, Book):
            raise TypeError("Можно добавлять только экземпляры Book")
        self._books.append(book)
    
    def remove(self, book: Book) -> None:
        """
        Удаление книги из коллекции.
        
        Args:
            book: Книга для удаления
            
        Raises:
            ValueError: Если книга не найдена
        """
        if book not in self._books:
            raise ValueError("Книга не найдена в коллекции")
        self._books.remove(book)
    
    def insert(self, index: int, book: Book) -> None:
        """
        Вставка книги по указанному индексу.
        
        Args:
            index: Индекс для вставки
            book: Книга для вставки
        """
        if not isinstance(book, Book):
            raise TypeError("Можно добавлять только экземпляры Book")
        self._books.insert(index, book)
    
    def pop(self, index: int = -1) -> Book:
        """
        Удаление и возврат книги по индексу.
        
        Args:
            index: Индекс книги (по умолчанию -1, последняя)
            
        Returns:
            Удаленная книга
        """
        return self._books.pop(index)
    
    def clear(self) -> None:
        """Очистка коллекции."""
        self._books.clear()
    
    def get_all(self) -> list[Book]:
        """
        Получение всех книг как обычного списка.
        
        Returns:
            Список всех книг
        """
        return self._books.copy()


class IndexDict:
    """
    Пользовательская словарная коллекция для индексации книг.
    
    Выполняет индексацию книг по:
    - ISBN
    - автору
    - году
    
    Изменения коллекции автоматически отражаются в индексах.
    """
    
    def __init__(self, book_collection: BookCollection | None = None):
        """
        Инициализация словаря индексов.
        
        Args:
            book_collection: Коллекция книг для индексации (опционально)
        """
        self._book_collection = book_collection
        self._isbn_index: dict[str, Book] = {}
        self._author_index: dict[str, list[Book]] = {}
        self._year_index: dict[int, list[Book]] = {}
        
        if book_collection:
            self._rebuild_indexes()
    
    def _rebuild_indexes(self) -> None:
        """Перестроение всех индексов на основе текущей коллекции."""
        self._isbn_index.clear()
        self._author_index.clear()
        self._year_index.clear()
        
        if self._book_collection:
            for book in self._book_collection:
                self._isbn_index[book.isbn] = book
                
                if book.author not in self._author_index:
                    self._author_index[book.author] = []
                self._author_index[book.author].append(book)
                
                if book.year not in self._year_index:
                    self._year_index[book.year] = []
                self._year_index[book.year].append(book)
    
    def set_collection(self, book_collection: BookCollection) -> None:
        """
        Установка коллекции книг и перестроение индексов.
        
        Args:
            book_collection: Коллекция книг
        """
        self._book_collection = book_collection
        self._rebuild_indexes()
    
    def update(self) -> None:
        """Обновление индексов на основе текущей коллекции."""
        self._rebuild_indexes()
    
    def __getitem__(self, key: str | int) -> Book | list[Book]:
        """
        Получение книги/книг по ключу.
        
        Поддерживает:
        - ISBN (str) -> Book
        - Автор (str) -> list[Book]
        - Год (int) -> list[Book]
        
        Args:
            key: ISBN, автор или год
            
        Returns:
            Книга или список книг
        """
        if isinstance(key, str) and key in self._isbn_index:
            return self._isbn_index[key]
        
        if isinstance(key, str) and key in self._author_index:
            return self._author_index[key].copy()
        
        if isinstance(key, int) and key in self._year_index:
            return self._year_index[key].copy()
        
        raise KeyError(f"Ключ '{key}' не найден в индексах")
    
    def __setitem__(self, key: str, book: Book) -> None:
        """
        Добавление книги в индекс по ISBN.
        
        Args:
            key: ISBN книги
            book: Книга для добавления
        """
        if not isinstance(book, Book):
            raise TypeError("Значение должно быть экземпляром Book")
        
        if key in self._isbn_index:
            old_book = self._isbn_index[key]
            self._remove_from_author_index(old_book)
            self._remove_from_year_index(old_book)
        
        self._isbn_index[key] = book
        
        if book.author not in self._author_index:
            self._author_index[book.author] = []
        if book not in self._author_index[book.author]:
            self._author_index[book.author].append(book)
        
        if book.year not in self._year_index:
            self._year_index[book.year] = []
        if book not in self._year_index[book.year]:
            self._year_index[book.year].append(book)
    
    def __delitem__(self, key: str) -> None:
        """
        Удаление книги из индекса по ISBN.
        
        Args:
            key: ISBN книги
        """
        if key not in self._isbn_index:
            raise KeyError(f"ISBN '{key}' не найден")
        
        book = self._isbn_index[key]
        del self._isbn_index[key]
        
        self._remove_from_author_index(book)
        self._remove_from_year_index(book)
    
    def _remove_from_author_index(self, book: Book) -> None:
        """Удаление книги из индекса по автору."""
        if book.author in self._author_index:
            if book in self._author_index[book.author]:
                self._author_index[book.author].remove(book)
            if not self._author_index[book.author]:
                del self._author_index[book.author]
    
    def _remove_from_year_index(self, book: Book) -> None:
        """Удаление книги из индекса по году."""
        if book.year in self._year_index:
            if book in self._year_index[book.year]:
                self._year_index[book.year].remove(book)
            if not self._year_index[book.year]:
                del self._year_index[book.year]
    
    def __len__(self) -> int:
        """
        Возвращает количество уникальных ISBN в индексе.
        
        Returns:
            Количество книг в индексе по ISBN
        """
        return len(self._isbn_index)
    
    def __iter__(self):
        """
        Итератор по ISBN.
        
        Returns:
            Итератор ISBN
        """
        return iter(self._isbn_index)
    
    def __contains__(self, key: str | int) -> bool:
        """
        Проверка наличия ключа в индексах.
        
        Args:
            key: ISBN, автор или год
            
        Returns:
            True, если ключ найден
        """
        if isinstance(key, str):
            return key in self._isbn_index or key in self._author_index
        elif isinstance(key, int):
            return key in self._year_index
        return False
    
    def __repr__(self) -> str:
        """
        Строковое представление индекса.
        
        Returns:
            Строка с информацией об индексе
        """
        return (
            f"IndexDict(isbn={len(self._isbn_index)}, "
            f"authors={len(self._author_index)}, "
            f"years={len(self._year_index)})"
        )
    
    def get_by_isbn(self, isbn: str) -> Book | None:
        """
        Получение книги по ISBN.
        
        Args:
            isbn: ISBN книги
            
        Returns:
            Книга или None, если не найдена
        """
        return self._isbn_index.get(isbn)
    
    def get_by_author(self, author: str) -> list[Book]:
        """
        Получение списка книг по автору.
        
        Args:
            author: Имя автора
            
        Returns:
            Список книг автора
        """
        return self._author_index.get(author, []).copy()
    
    def get_by_year(self, year: int) -> list[Book]:
        """
        Получение списка книг по году.
        
        Args:
            year: Год издания
            
        Returns:
            Список книг за указанный год
        """
        return self._year_index.get(year, []).copy()
    
    def keys(self):
        """
        Возвращает итератор по ISBN.
        
        Returns:
            Итератор ISBN
        """
        return iter(self._isbn_index.keys())
    
    def values(self):
        """
        Возвращает итератор по книгам.
        
        Returns:
            Итератор книг
        """
        return iter(self._isbn_index.values())
    
    def items(self):
        """
        Возвращает итератор по парам (ISBN, книга).
        
        Returns:
            Итератор пар (ISBN, книга)
        """
        return iter(self._isbn_index.items())
