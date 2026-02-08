# Task: Login Validation & Report (Python)

## Goal (EN)
Write a program that reads a single login string, normalizes it, validates it against the rules below **in the given order**, and prints a report.

## Цель (RU)
Написать программу, которая читает одну строку логина, нормализует её, проверяет по правилам ниже **в указанном порядке**, и печатает отчёт.

---

## Input (EN)
One line: `login` (may contain leading/trailing spaces).

## Ввод (RU)
Одна строка: `login` (может содержать пробелы в начале/конце).

---

## Normalization (EN)
Before validations:
1. Remove leading and trailing spaces.
2. Convert letters to lowercase.

## Нормализация (RU)
Перед проверками:
1. Убрать пробелы по краям строки.
2. Привести все буквы к нижнему регистру.

---

## Validation Rules (EN)
Check rules **strictly in this order**. If a rule fails, stop and report **only the first** error:

1. **Length** must be from **3 to 12** characters (inclusive).
2. **Start**: the login must start with a **letter** `a–z`.
3. **Allowed characters**: only `a–z`, `0–9`, and underscore `_` are allowed.
4. **No double underscores**: the login must not contain `"__"`.
5. **No trailing underscore**: the login must not end with `_`.

## Правила проверки (RU)
Проверяй правила **строго по порядку**. Если правило не прошло — остановись и выведи **только первую** ошибку:

1. **Длина** должна быть от **3 до 12** символов (включительно).
2. **Начало**: логин должен начинаться с **буквы** `a–z`.
3. **Разрешённые символы**: только `a–z`, `0–9` и подчёркивание `_`.
4. **Нет двойных подчёркиваний**: логин не должен содержать `"__"`.
5. **Нет подчёркивания в конце**: логин не должен оканчиваться на `_`.

---

## Output Format (EN)
Always print at least 2 lines:

1. `normalized: <login>`
2. `status: OK` **or** `status: ERROR`

If `status: ERROR`, print a third line:
- `reason: <reason>`

Where `<reason>` must be exactly one of:
- `length`
- `start`
- `chars`
- `double_underscore`
- `end_underscore`

## Формат вывода (RU)
Всегда печатай минимум 2 строки:

1. `normalized: <login>`
2. `status: OK` **или** `status: ERROR`

Если `status: ERROR`, печатай третью строку:
- `reason: <reason>`

Где `<reason>` должен быть **ровно** одним из:
- `length`
- `start`
- `chars`
- `double_underscore`
- `end_underscore`

---

## Examples (EN/RU)

### Example 1
**Input:**
```
  John__99  
```

**Output:**
```
normalized: john__99
status: ERROR
reason: double_underscore
```

### Example 2
**Input:**
```
Ab_1
```

**Output:**
```
normalized: ab_1
status: OK
```

---

## Notes (EN)
- Only the **first** failing rule should be reported.
- If the normalized login is empty, it will fail the **length** rule.

## Примечания (RU)
- Выводи только **первую** ошибку по порядку проверок.
- Если после нормализации логин пустой — он не пройдёт проверку **длины**.
