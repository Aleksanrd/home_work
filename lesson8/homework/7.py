"""
Написать функцию (без регулярных выражений), которая принимает текстовую строку 
и возвращает словарь, который содержит информацию о количестве 
символов, слов, строк и предложений в тексте. 
Затем создайте вторую функцию, которая принимает этот словарь, 
и выводит его содержимое в удобном и красивом формате. 

"""
def analyze_text(text: str) -> dict:
    # количество символов (включая пробелы и знаки)
    char_count = len(text)

    # количество слов — разбиваем по пробельным символам
    words = text.split()
    word_count = len(words)

    # количество строк — разбиваем по переносам строки
    lines = text.splitlines()
    line_count = len(lines)

    # количество предложений — считаем знаки . ! ? как завершение
    sentence_count = 0
    for char in text:
        if char in ".!?":
            sentence_count += 1

    return {
        "characters": char_count,
        "words": word_count,
        "lines": line_count,
        "sentences": sentence_count
    }


def print_report(stats: dict) -> None:
    print("=" * 35)
    print("   АНАЛИЗ ТЕКСТА")
    print("=" * 35)
    print(f"  Символов:     {stats['characters']}")
    print(f"  Слов:         {stats['words']}")
    print(f"  Строк:        {stats['lines']}")
    print(f"  Предложений:  {stats['sentences']}")
    print("=" * 35)


text = """Привет, мир! Это тестовый текст.
Он состоит из двух строк. Здесь есть вопросы? Да!"""
stats = analyze_text(text)
print_report(stats)