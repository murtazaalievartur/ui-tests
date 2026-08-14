# UI-автотесты для saucedemo.com

Стек: Python, Selenium, Pytest.

## Покрытие — 16 тестов

| Файл | Тестов | Что проверяется |
|---|---|---|
| `test_login.py` | 6 | успешный вход, заблокированный пользователь, неверный пароль, пустые поля |
| `test_inventory_cart.py` | 6 | добавление/удаление товаров, корзина после навигации, сортировка по цене |
| `test_checkout.py` | 3 | полный чекаут, валидация обязательных полей, отмена оформления |

## Установка

Нужен установленный Google Chrome.

```bash
pip install -r requirements.txt
```

## Запуск

```bash
pytest -v
```

## Планы

- Page Object Model
- headless-режим для CI
- тесты для logout и других типов пользователей (problem_user, performance_glitch_user)
