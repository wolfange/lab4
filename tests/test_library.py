import pytest
from lab4 import Book, FictionBook, Library


class TestLibrary:
    """Тесты для класса Library."""
    
    def test_library_creation(self):
        """Тест создания библиотеки."""
        library = Library()
        assert len(library) == 0
    
    def test_library_add_book(self):
        """Тест добавления книги."""
        library = Library()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        library.add_book(book)
        assert len(library) == 1
        assert book in library
    
    def test_library_remove_book(self):
        """Тест удаления книги."""
        library = Library()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        library.add_book(book)
        library.remove_book(book)
        assert len(library) == 0
    
    def test_library_find_by_author(self):
        """Тест поиска по автору."""
        library = Library()
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-111")
        book2 = Book("Книга 2", "Автор", 2021, "Жанр", "978-222")
        library.add_book(book1)
        library.add_book(book2)
        results = library.find_by_author("Автор")
        assert len(results) == 2
    
    def test_library_find_by_genre(self):
        """Тест поиска по жанру."""
        library = Library()
        book1 = Book("Книга 1", "Автор", 2020, "Роман", "978-111")
        book2 = Book("Книга 2", "Автор", 2021, "Роман", "978-222")
        library.add_book(book1)
        library.add_book(book2)
        results = library.find_by_genre("Роман")
        assert len(results) == 2
    
    def test_library_find_by_year(self):
        """Тест поиска по году."""
        library = Library()
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-111")
        book2 = Book("Книга 2", "Автор", 2020, "Жанр", "978-222")
        library.add_book(book1)
        library.add_book(book2)
        results = library.find_by_year(2020)
        assert len(results) == 2
    
    def test_library_find_by_isbn(self):
        """Тест поиска по ISBN."""
        library = Library()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        library.add_book(book)
        found = library.find_by_isbn("978-111")
        assert found == book
    
    def test_library_contains(self):
        """Тест проверки наличия книги."""
        library = Library()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        library.add_book(book)
        assert book in library
        assert "978-111" in library
        assert "978-999" not in library

