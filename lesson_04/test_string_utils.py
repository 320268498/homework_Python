import pytest
from string_utils import StringUtils

utils = StringUtils()


# ---------- Функция 1: capitalize (два теста — как в примере техлида) ----------

class TestCapitalize:
    # позитивный
    def test_capitalize_regular_string(self):
        assert utils.capitalize("Тест") == "Тест"

    # негативный
    def test_capitalize_empty_string(self):
        assert utils.capitalize("") == ""


# ---------- Функция 2: trim ----------

class TestTrim:
    # позитивные
    def test_trim_leading_spaces(self):
        assert utils.trim("   skypro") == "skypro"

    def test_trim_no_leading_spaces(self):
        assert utils.trim("skypro") == "skypro"

    def test_trim_string_with_inner_spaces(self):
        assert utils.trim("04 апреля 2023") == "04 апреля 2023"

    # негативные
    def test_trim_empty_string(self):
        assert utils.trim("") == ""

    def test_trim_space_string(self):
        assert utils.trim(" ") == ""

    def test_trim_none_raises(self):
        with pytest.raises(AttributeError):
            utils.trim(None)


# ---------- Функция 3: contains (принимает два аргумента, в т.ч. список как symbol) ----------

class TestContains:
    # позитивные
    def test_contains_symbol_present(self):
        assert utils.contains("SkyPro", "S") is True

    def test_contains_numbers_as_string(self):
        assert utils.contains("123", "2") is True

    def test_contains_string_with_spaces(self):
        assert utils.contains("04 апреля 2023", "апреля") is True

    # негативные
    def test_contains_symbol_absent(self):
        assert utils.contains("SkyPro", "U") is False

    def test_contains_empty_string(self):
        assert utils.contains("", "a") is False

    def test_contains_none_raises(self):
        with pytest.raises(AttributeError):
            utils.contains(None, "a")

    def test_contains_empty_list_as_string(self):
        # метод принимает str; пустой список — некорректный тип.
        # Фактическое поведение кода: не бросает исключение,
        # а возвращает False (у [] есть собственный .index,
        # ValueError глушится try/except в contains).
        assert utils.contains([], "a") is False

# ---------- Функция 4: delete_symbol ----------

class TestDeleteSymbol:
    # позитивные
    def test_delete_single_symbol(self):
        assert utils.delete_symbol("SkyPro", "k") == "SyPro"

    def test_delete_substring(self):
        assert utils.delete_symbol("SkyPro", "Pro") == "Sky"

    def test_delete_numbers_as_string(self):
        assert utils.delete_symbol("12345", "3") == "1245"

    # негативные
    def test_delete_symbol_not_present(self):
        # символа нет — строка возвращается без изменений
        assert utils.delete_symbol("SkyPro", "z") == "SkyPro"

    def test_delete_empty_string(self):
        assert utils.delete_symbol("", "a") == ""

    def test_delete_space_symbol(self):
        assert utils.delete_symbol("a b c", " ") == "abc"

    def test_delete_none_raises(self):
        with pytest.raises(AttributeError):
            utils.delete_symbol(None, "a")