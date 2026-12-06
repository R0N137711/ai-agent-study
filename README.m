# ИИ-агент для оптимизации учебной рутины

Прототип агента для составления конспектов по лекциям с использованием GigaChat API.

## Установка
1. Клонируйте репозиторий.
2. Создайте виртуальное окружение: `python -m venv venv`
3. Активируйте его: `venv\Scripts\activate` (Windows)
4. Установите зависимости: `pip install requests python-dotenv tiktoken`
5. Переименуйте `.env.example` в `.env` и вставьте свои ключи от GigaChat.

## Запуск
Поместите текст лекции в `input.txt` и запустите:
`python summarize.py`

Результат появится в `output.txt`.
