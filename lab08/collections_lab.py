"""collections_lab: частоты слов, множества тем, сводка по категориям."""
def word_counts(text):
    """Возвращает словарь «слово -> количество».
    Слова приводятся к нижнему регистру, с краёв удаляются .,!?;:,
    пустые результаты пропускаются. Пустой текст даёт {}.
    """
    counts = {}
    for token in text.split():
        word = token.strip(".,!?;:").lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts
def print_word_counts(counts):
    """Печатает пары «слово: количество» в алфавитном порядке слов."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")
def common_topics(first, second):
    """Отсортированный список общих тем двух списков."""
    return sorted(set(first) & set(second))
def all_topics(first, second):
    """Отсортированный список всех уникальных тем двух списков."""
    return sorted(set(first) | set(second))
def make_record():
    """Демонстрация работы №3: словарь-запись и кортеж."""
    record = {"title": "Закат на мосту", "hours": 3}
    record["hours"] = 5           
    record["completed"] = False  
    pair = (record["title"], record["hours"])
    title, hours = pair          
    return record, title, hours
def totals_by_category(records):
    """Возвращает словарь сумм amount по категориям.
    Исходные записи не изменяются.
    """
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals
def titles_in_category(records, category):
    """Возвращает названия записей заданной категории в исходном порядке.
    Неизвестная категория даёт []. Исходные записи не изменяются.
    """
    return [record["title"] for record in records
            if record["category"] == category]
