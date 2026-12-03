- analysis.py — validate_todos (строгая проверка структуры: type(value) is int
  для id и userId, type(value) is bool для completed, уникальность id,
  дополнительные ключи допустимы), completion_counts, top_users,
  select_tasks (вариант 15: завершённые задачи пользователя с подстрокой
  в названии, поиск без учёта регистра).
- main.py — чтение и проверка todos.json, сводка, ввод user_id и подстроки,
  сохранение leaders.json и selected.json. Запись происходит только после
  успешного анализа: при ошибке входа прежние результаты не перезаписываются.
- test_analysis.py — проверки из задания и варианта.
- fetch_profile.py — упражнение по HTTP.
- todos.json — входной файл; leaders.json и selected.json — результаты.

Обработка ошибок

JSONDecodeError — подкласс ValueError, поэтому отдельный обработчик для него
стоит раньше общего обработчика ValueError: иначе частная ошибка «съедается»
общей и сообщение становится менее точным. Отсутствие файла даёт
FileNotFoundError, битая кодировка — UnicodeDecodeError, ошибки записи — OSError.

HTTP-упражнение

- Адрес https://api.github.com/users/<логин> — ресурс профиля пользователя
  GitHub; quote(..., safe="") экранирует логин в пути URL.
- Метод GET (умолчание для Request) используется для чтения ресурса,
  он ничего не меняет на сервере.
- Таймаут 10 секунд ограничивает ожидание ответа, чтобы программа не зависала.
- Обработчики идут от частного к общему: HTTPError (404 — не найден,
  403/429 — ограничения доступа или частоты), затем сетевые ошибки
  (URLError, TimeoutError, socket.timeout), затем ошибки данных
  (ValueError, UnicodeError), затем OSError.

При отсутствии интернета используйте profile_sample.json: это учебные
локальные данные, прочитанные через json.load; отсутствие сети не снижает
оценку. С реальным интернетом запустите `python fetch_profile.py`
и введите логин octocat.

 Запуск

    python test_analysis.py
    python main.py
