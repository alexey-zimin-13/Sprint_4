import pytest
from main import BooksCollector

@pytest.fixture
def test_object():
    return BooksCollector()

class TestBooksCollector:
    
    def test_add_new_book_positive(self, test_object):
        test_object.add_new_book("Новая книга")
        assert "Новая книга" in test_object.books_genre

    def test_add_new_book_check_no_genre(self, test_object):
        test_object.add_new_book("Новая книга")
        assert test_object.books_genre["Новая книга"] == ""

    def test_add_new_book_too_long_name(self, test_object):
        name = "a" * 41
        test_object.add_new_book(name)
        assert name not in test_object.books_genre

    @pytest.mark.parametrize("name, result", [("a" * 40, True), ("a", True), ("", False)])
    def test_add_book_length(self, test_object, name, result):
        test_object.add_new_book(name)
        assert (name in test_object.books_genre) == result

    def test_get_books_genre(self, test_object):
        test_object.add_new_book("Книга 1")
        test_object.add_new_book("Книга 2")
        result = test_object.get_books_genre()
        assert result == {'Книга 1': '', 'Книга 2': ''}
    
    def test_set_book_genre_success(self, test_object):
        test_object.add_new_book("Книга")
        test_object.set_book_genre("Книга", "Фантастика")
        assert test_object.get_book_genre("Книга") == "Фантастика"

    def test_set_book_genre_invalid_genre(self, test_object):
        test_object.add_new_book("Книга")
        test_object.set_book_genre("Книга", "Жанр")
        assert test_object.get_book_genre("Книга") == ""

    def test_get_books_with_specific_genre(self, test_object):
        test_object.add_new_book("Книга 1")
        test_object.set_book_genre("Книга 1", "Фантастика")
        test_object.add_new_book("Книга 2")
        test_object.set_book_genre("Книга 2", "Ужасы")
        test_object.add_new_book("Книга 3")
        test_object.set_book_genre("Книга 3", "Фантастика")
        result = test_object.get_books_with_specific_genre("Фантастика")
        assert result == ["Книга 1", "Книга 3"]
    
    def test_get_books_for_children(self, test_object):
        test_object.add_new_book("Книга 1")
        test_object.set_book_genre("Книга 1", "Мультфильмы")
        test_object.add_new_book("Книга 2")
        test_object.set_book_genre("Книга 2", "Детективы")
        result = test_object.get_books_for_children()
        assert result == ["Книга 1"]

    def test_add_to_favorites(self, test_object):
        test_object.add_new_book("Любимая книга")
        test_object.add_book_in_favorites("Любимая книга")
        assert "Любимая книга" in test_object.favorites
    
    def test_delete_from_favorites(self, test_object):
        test_object.add_new_book("Временная книга")
        test_object.add_book_in_favorites("Временная книга")
        test_object.delete_book_from_favorites("Временная книга")
        assert "Временная книга" not in test_object.favorites
    
    def test_add_nonexistent_to_favorites(self, test_object):
        test_object.add_book_in_favorites("Неизвестная книга")
        assert "Неизвестная книга" not in test_object.favorites
    

