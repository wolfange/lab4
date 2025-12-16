class Book:
    """
    Базовый класс книги.
    
    Обязательные поля:
    - title: название книги
    - author: автор
    - year: год издания
    - genre: жанр
    - isbn: ISBN номер
    """
    
    def __init__(
        self,
        title: str,
        author: str,
        year: int,
        genre: str,
        isbn: str,
    ):
        """
        Инициализация книги.
        
        Args:
            title: Название книги
            author: Автор
            year: Год издания
            genre: Жанр
            isbn: ISBN номер
        """
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn
    
    def __repr__(self) -> str:
        """
        Строковое представление книги.
        
        Returns:
            Строка с информацией о книге
        """
        return (
            f"Book(title='{self.title}', author='{self.author}', "
            f"year={self.year}, genre='{self.genre}', isbn='{self.isbn}')"
        )
    
    def __eq__(self, other) -> bool:
        """Проверка равенства книг по ISBN."""
        if not isinstance(other, Book):
            return False
        return self.isbn == other.isbn
    
    def __hash__(self) -> int:
        """Хеш книги (по ISBN)."""
        return hash(self.isbn)


class FictionBook(Book):
    """
    Производный класс для художественной литературы.
    
    Расширяет базовый класс Book дополнительным полем rating.
    """
    
    def __init__(
        self,
        title: str,
        author: str,
        year: int,
        genre: str,
        isbn: str,
        rating: float = 0.0,
    ):
        """
        Инициализация художественной книги.
        
        Args:
            title: Название книги
            author: Автор
            year: Год издания
            genre: Жанр
            isbn: ISBN номер
            rating: Рейтинг книги (0.0-10.0)
        """
        super().__init__(title, author, year, genre, isbn)
        self.rating = max(0.0, min(10.0, rating))
    
    def __repr__(self) -> str:
        """Строковое представление художественной книги."""
        return (
            f"FictionBook(title='{self.title}', author='{self.author}', "
            f"year={self.year}, genre='{self.genre}', isbn='{self.isbn}', "
            f"rating={self.rating})"
        )
    
    def __call__(self) -> str:
        """
        Магический метод __call__ для художественной книги.
        Возвращает краткое описание книги.
        
        Returns:
            Краткое описание книги
        """
        return (
            f"'{self.title}' by {self.author} ({self.year}) - "
            f"{self.genre} [Rating: {self.rating}/10]"
        )


class NonFictionBook(Book):
    """
    Производный класс для научной/документальной литературы.
    
    Расширяет базовый класс Book дополнительным полем topic.
    """
    
    def __init__(
        self,
        title: str,
        author: str,
        year: int,
        genre: str,
        isbn: str,
        topic: str = "",
    ):
        """
        Инициализация научной книги.
        
        Args:
            title: Название книги
            author: Автор
            year: Год издания
            genre: Жанр
            isbn: ISBN номер
            topic: Тема книги
        """
        super().__init__(title, author, year, genre, isbn)
        self.topic = topic
    
    def __repr__(self) -> str:
        """Строковое представление научной книги."""
        return (
            f"NonFictionBook(title='{self.title}', author='{self.author}', "
            f"year={self.year}, genre='{self.genre}', isbn='{self.isbn}', "
            f"topic='{self.topic}')"
        )
    
    def __call__(self) -> str:
        """
        Магический метод __call__ для научной книги.
        Возвращает краткое описание книги.
        
        Returns:
            Краткое описание книги
        """
        topic_info = f" [Topic: {self.topic}]" if self.topic else ""
        return (
            f"'{self.title}' by {self.author} ({self.year}) - "
            f"{self.genre}{topic_info}"
        )
