import pytest
from lab4 import Book, BookCollection, IndexDict


class TestBookCollection:
    """Тесты для класса BookCollection."""
    
    def test_collection_creation(self):
        """Тест создания коллекции."""
        collection = BookCollection()
        assert len(collection) == 0
    
    def test_collection_append(self):
        """Тест добавления книги."""
        collection = BookCollection()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        collection.append(book)
        assert len(collection) == 1
        assert book in collection
    
    def test_collection_getitem(self):
        """Тест доступа по индексу."""
        collection = BookCollection()
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-111")
        book2 = Book("Книга 2", "Автор", 2021, "Жанр", "978-222")
        collection.append(book1)
        collection.append(book2)
        assert collection[0] == book1
        assert collection[1] == book2
    
    def test_collection_slice(self):
        """Тест срезов."""
        collection = BookCollection()
        books = [Book(f"Книга {i}", "Автор", 2020, "Жанр", f"978-{i}") for i in range(5)]
        for book in books:
            collection.append(book)
        sliced = collection[1:3]
        assert len(sliced) == 2
        assert sliced[0] == books[1]
    
    def test_collection_iter(self):
        """Тест итерации."""
        collection = BookCollection()
        books = [Book(f"Книга {i}", "Автор", 2020, "Жанр", f"978-{i}") for i in range(3)]
        for book in books:
            collection.append(book)
        assert list(collection) == books
    
    def test_collection_remove(self):
        """Тест удаления книги."""
        collection = BookCollection()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        collection.append(book)
        collection.remove(book)
        assert len(collection) == 0
    
    def test_collection_remove_error(self):
        """Тест ошибки при удалении несуществующей книги."""
        collection = BookCollection()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        with pytest.raises(ValueError):
            collection.remove(book)


class TestIndexDict:
    """Тесты для класса IndexDict."""
    
    def test_index_creation(self):
        """Тест создания индекса."""
        index = IndexDict()
        assert len(index) == 0
    
    def test_index_by_isbn(self):
        """Тест индексации по ISBN."""
        collection = BookCollection()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        collection.append(book)
        index = IndexDict(collection)
        assert index.get_by_isbn("978-111") == book
    
    def test_index_by_author(self):
        """Тест индексации по автору."""
        collection = BookCollection()
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-111")
        book2 = Book("Книга 2", "Автор", 2021, "Жанр", "978-222")
        collection.append(book1)
        collection.append(book2)
        index = IndexDict(collection)
        books = index.get_by_author("Автор")
        assert len(books) == 2
        assert book1 in books
        assert book2 in books
    
    def test_index_by_year(self):
        """Тест индексации по году."""
        collection = BookCollection()
        book1 = Book("Книга 1", "Автор", 2020, "Жанр", "978-111")
        book2 = Book("Книга 2", "Автор", 2020, "Жанр", "978-222")
        collection.append(book1)
        collection.append(book2)
        index = IndexDict(collection)
        books = index.get_by_year(2020)
        assert len(books) == 2
    
    def test_index_update(self):
        """Тест обновления индекса."""
        collection = BookCollection()
        index = IndexDict(collection)
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        collection.append(book)
        index.update()
        assert index.get_by_isbn("978-111") == book
    
    def test_index_contains(self):
        """Тест проверки наличия ключа."""
        collection = BookCollection()
        book = Book("Тест", "Автор", 2020, "Жанр", "978-111")
        collection.append(book)
        index = IndexDict(collection)
        assert "978-111" in index
        assert "Автор" in index
        assert 2020 in index

