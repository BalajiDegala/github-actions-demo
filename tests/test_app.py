import pytest

from app import celsius_to_fahrenheit, fahrenheit_to_celsius, handle


@pytest.mark.parametrize("celsius, fahrenheit", [(0, 32), (100, 212), (-40, -40)])
def test_conversions(celsius, fahrenheit):
    assert celsius_to_fahrenheit(celsius) == fahrenheit
    assert fahrenheit_to_celsius(fahrenheit) == celsius


@pytest.mark.parametrize(
    "url, status, data",
    [
        ("/health", 200, {"status": "ok"}),
        ("/convert?c=100", 200, {"fahrenheit": 212}),
        ("/convert?f=212", 200, {"celsius": 100}),
    ],
)
def test_valid_requests(url, status, data):
    assert handle(url) == (status, data)


@pytest.mark.parametrize(
    "url, status", [("/convert", 400), ("/convert?c=hot", 400), ("/nope", 404)]
)
def test_bad_requests(url, status):
    assert handle(url)[0] == status
