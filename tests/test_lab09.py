import pytest
from selene import be, have


@pytest.mark.parametrize(
    "user,password,message",
    [
        ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
        ("tomsmith", "bad", "Your password is invalid!"),
        ("", "", "Your username is invalid!"),
    ],
)
def test_login(ui, user, password, message):
    ui.open("/login")
    ui.element("#username").set_value(user)
    ui.element("#password").set_value(password)
    ui.element("#login button").click()
    ui.element("#flash").should(be.visible).should(have.text(message))


@pytest.mark.parametrize("number", [1, 2])
def test_loaded(ui, number):
    ui.open(f"/dynamic_loading/{number}")
    ui.element("#start button").click()
    ui.element("#finish").should(be.visible).should(have.text("Hello World!"))


def test_items(ui):
    ui.open("/add_remove_elements/")
    for _ in range(3):
        ui.element(".example > button").click()
    buttons = ui.all("#elements button")
    buttons.should(have.size(3))
    buttons[-1].click()
    buttons.should(have.size(2))
