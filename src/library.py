from .book import Book
from .collections import BookCollection, IndexDict


class Library:
    """
    Класс библиотеки.
    
    Содержит:
    - коллекцию всех книг (BookCollection)
    - коллекцию индексов (IndexDict)
    - методы для поиска книг
    """
    
    def __init__(self):
        """Инициализация библиотеки."""
        self._books = BookCollection()
        self._indexes = IndexDict(self._books)
    
    def add_book(self, book: Book) -> None:
        """
        Добавление книги в библиотеку.
        
        Args:
            book: Книга для добавления
        """
        self._books.append(book)
        self._indexes.update()
    
    def remove_book(self, book: Book) -> None:
        """
        Удаление книги из библиотеки.
        
        Args:
            book: Книга для удаления
            
        Raises:
            ValueError: Если книга не найдена
        """
        self._books.remove(book)
        self._indexes.update()
    
    def remove_book_by_isbn(self, isbn: str) -> Book | None:
        """
        Удаление книги по ISBN.
        
        Args:
            isbn: ISBN книги
            
        Returns:
            Удаленная книга или None, если не найдена
        """
        book = self._indexes.get_by_isbn(isbn)
        if book:
            self.remove_book(book)
            return book
        return None
    
    def find_by_author(self, author: str) -> list[Book]:
        """
        Поиск книг по автору.
        
        Args:
            author: Имя автора
            
        Returns:
            Список книг автора
        """
        return self._indexes.get_by_author(author)
    
    def find_by_genre(self, genre: str) -> list[Book]:
        """
        Поиск книг по жанру.
        
        Args:
            genre: Жанр книги
            
        Returns:
            Список книг указанного жанра
        """
        result = []
        for book in self._books:
            if book.genre == genre:
                result.append(book)
        return result
    
    def find_by_year(self, year: int) -> list[Book]:
        """
        Поиск книг по году издания.
        
        Args:
            year: Год издания
            
        Returns:
            Список книг за указанный год
        """
        return self._indexes.get_by_year(year)
    
    def find_by_isbn(self, isbn: str) -> Book | None:
        """
        Поиск книги по ISBN.
        
        Args:
            isbn: ISBN книги
            
        Returns:
            Книга или None, если не найдена
        """
        return self._indexes.get_by_isbn(isbn)
    
    def get_all_books(self) -> BookCollection:
        """
        Получение коллекции всех книг.
        
        Returns:
            Коллекция всех книг
        """
        return self._books
    
    def __len__(self) -> int:
        """
        Возвращает количество книг в библиотеке.
        
        Returns:
            Количество книг
        """
        return len(self._books)
    
    def __contains__(self, item: Book | str) -> bool:
        """
        Проверка наличия книги в библиотеке.
        
        Поддерживает проверку по:
        - объекту Book
        - ISBN (str)
        
        Args:
            item: Книга или ISBN
            
        Returns:
            True, если книга найдена
        """
        if isinstance(item, Book):
            return item in self._books
        elif isinstance(item, str):
            return self._indexes.get_by_isbn(item) is not None
        return False
    
    def __repr__(self) -> str:
        """
        Строковое представление библиотеки.
        
        Returns:
            Строка с информацией о библиотеке
        """
        return f"Library({len(self._books)} books)"
    
    def update_indexes(self) -> None:
        """Обновление индексов библиотеки."""
        self._indexes.update()
