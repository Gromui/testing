import pytest

from pages.forms import AddRemovePage, LoginPage


@pytest.fixture
def form(driver, base_url, wait):
    return LoginPage(driver, wait).open(base_url)


@pytest.fixture
def items(driver, base_url):
    return AddRemovePage(driver).open(base_url)


def test_login(form):
    form.submit("tomsmith", "SuperSecretPassword!")
    assert form.message == "You logged into a secure area!"


def test_wrong_password(form):
    assert form.submit("tomsmith", "bad").message == "Your password is invalid!"


def test_empty(form):
    assert form.submit().message == "Your username is invalid!"


def test_logout(form):
    form.submit("tomsmith", "SuperSecretPassword!").logout()
    assert form.message == "You logged out of the secure area!"


def test_add_three(items):
    assert items.add(3).count == 3


def test_remove_last(items):
    assert items.add(3).remove_last().count == 2
