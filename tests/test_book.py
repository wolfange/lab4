import pytest
from lab4 import Book, FictionBook, NonFictionBook


class TestBook:
    """Тесты для базового класса Book."""
    
    def test_book_creation(self):
        """Тест создания книги."""
        book = Book(
            title="Тест",
            author="Автор",
            year=2020,
            genre="Жанр",
            isbn="978-123456789"
        )
        assert book.title == "Тест"
        assert book.author == "Автор"
        assert book.year == 2020
        assert book.genre == "Жанр"
        assert book.isbn == "978-123456789"
    
    def test_book_repr(self):
        """Тест строкового представления книги."""
        book = Book("Тест", "Автор", 2020, "Жанр", "978-123456789")
        repr_str = repr(book)
        assert "Тест" in repr_str
        assert "Автор" in repr_str
        assert "2020" in repr_str
    
    def test_book_equality(self):
        """Тест равенства книг по ISBN."""
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-123456789")
        book2 = Book("Книга 2", "Другой", 2021, "Другой", "978-123456789")
        assert book1 == book2
    
    def test_book_hash(self):
        """Тест хеширования книги."""
        book = Book("Тест", "Автор", 2020, "Жанр", "978-123456789")
        assert isinstance(hash(book), int)


class TestFictionBook:
    """Тесты для класса FictionBook."""
    
    def test_fiction_book_creation(self):
        """Тест создания художественной книги."""
        book = FictionBook(
            title="Роман",
            author="Писатель",
            year=2020,
            genre="Фантастика",
            isbn="978-111111111",
            rating=8.5
        )
        assert book.rating == 8.5
        assert isinstance(book, Book)
    
    def test_fiction_book_rating_limit(self):
        """Тест ограничения рейтинга."""
        book1 = FictionBook("Тест", "Автор", 2020, "Жанр", "978-111", rating=15.0)
        assert book1.rating == 10.0
        
        book2 = FictionBook("Тест", "Автор", 2020, "Жанр", "978-222", rating=-5.0)
        assert book2.rating == 0.0
    
    def test_fiction_book_call(self):
        """Тест магического метода __call__."""
        book = FictionBook("Тест", "Автор", 2020, "Жанр", "978-111", rating=9.0)
        description = book()
        assert "Тест" in description
        assert "Rating: 9.0/10" in description


class TestNonFictionBook:
    """Тесты для класса NonFictionBook."""
    
    def test_nonfiction_book_creation(self):
        """Тест создания научной книги."""
        book = NonFictionBook(
            title="Наука",
            author="Ученый",
            year=2020,
            genre="Научная литература",
            isbn="978-222222222",
            topic="Математика"
        )
        assert book.topic == "Математика"
        assert isinstance(book, Book)
    
    def test_nonfiction_book_call(self):
        """Тест магического метода __call__."""
        book = NonFictionBook("Тест", "Автор", 2020, "Жанр", "978-111", topic="Тема")
        description = book()
        assert "Тест" in description
        assert "Topic: Тема" in description

