import random
import sys
import time
from typing import Dict, Tuple


STOP_WORD = 'СТОП'


def load_words(filename: str = 'words.txt') -> Dict[str, str]:
    """
    Загружает словарь слов из файла.

    Args:
        filename (str): Имя файла для загрузки (по умолчанию 'words.txt').

    Returns:
        Dict[str, str]: Словарь, где ключ — слово, значение — перевод.
    """
    words: Dict[str, str] = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 2:
                    word = parts[0].strip()
                    translation = parts[1].strip()
                    words[word] = translation
    except FileNotFoundError:
        print(f'Ошибка: файл {filename} не найден.')
        sys.exit(1)
    return words


def save_words(
    words: Dict[str, str],
    filename: str = 'words.txt'
) -> None:
    """
    Сохраняет все пары «слово, перевод» из словаря в текстовый файл.

    Args:
        words (Dict[str, str]): Словарь для сохранения.
        filename (str): Имя файла для записи (по умолчанию 'words.txt').
    """
    with open(filename, 'w', encoding='utf-8') as file:
        for word, translation in words.items():
            file.write(f'{word}, {translation}\n')
    print(f'Было сохранено {len(words)} слов в файл {filename}.')


def show_all_words(words: Dict[str, str]) -> None:
    """
    Выводит на экран все пары «слово — перевод» из словаря.

    Args:
        words (Dict[str, str]): Словарь для вывода.
    """
    output = '; '.join(
        f'{word} - {translation}'
        for word, translation in words.items()
    )
    print(output)


def add_words(words: Dict[str, str]) -> None:
    """
    Добавляет новые пары «слово — перевод» в существующий словарь.

    Args:
        words (Dict[str, str]): Словарь, в который добавляются слова.
    """
    print('Чтобы закончить, введите СТОП')
    while True:
        word = input('Введите слово: ').strip()
        if word.upper() == STOP_WORD:
            break
        translation = input('Введите перевод: ').strip()
        if translation.upper() == STOP_WORD:
            break
        words[word] = translation


def print_statistics(score: int, total_time: float) -> None:
    """
    Выводит итоговую статистику по завершении игры.

    Args:
        score (int): Количество правильных ответов.
        total_time (float): Общее время игры в секундах.
    """
    print(f'Ваш итоговый счет: {score}')
    if score > 0:
        average_time = round(total_time / score, 2)
        print(
            f'Время игры: {total_time:.2f} секунд '
            f'(среднее время: {average_time} сек.)'
        )
    else:
        print(
            f'Время игры: {total_time:.2f} секунд '
            f'(среднее время: —)'
        )


def ask_and_check(
    word: str,
    correct: str
) -> Tuple[bool, bool, float]:
    """
    Спрашивает у пользователя перевод заданного слова и проверяет ответ.

    Args:
        word (str): Слово для перевода.
        correct (str): Правильный перевод.

    Returns:
        Tuple[bool, bool, float]: Флаг выхода, флаг правильности,
            время ответа.
    """
    print(f'Ваше слово: {word}')
    start_time = time.time()
    answer = input('Ваш перевод: ')
    end_time = time.time()

    if answer.strip().upper() == STOP_WORD:
        return True, False, 0.0

    answer_time = end_time - start_time
    is_correct = (
        answer.strip().lower() == correct.strip().lower()
    )
    return False, is_correct, answer_time


def start_game(words: Dict[str, str]) -> None:
    """
    Запускает игровой режим тренировки слов.

    Args:
        words (Dict[str, str]): Словарь слов для игры.
    """
    if not words:
        print('Словарь пуст. Нечего тренировать.')
        return

    print('Чтобы закончить, введите СТОП')
    score = 0
    total_time = 0.0
    word_list = list(words.keys())

    while True:
        word = random.choice(word_list)
        correct = words[word]
        is_stop, is_correct, answer_time = ask_and_check(word, correct)

        if is_stop:
            break

        total_time += answer_time
        if is_correct:
            score += 1
            print(f'Верно! Время на ответ: {answer_time:.2f} секунд')
        else:
            print(
                f'Неправильно, правильный ответ: {correct} '
                f'(Время на ответ: {answer_time:.2f} секунд)'
            )

    print('Спасибо за игру!')
    print_statistics(score, total_time)


def train_until_mistake(words: Dict[str, str]) -> None:
    """
    Запускает игровой режим «до первой ошибки».

    Args:
        words (Dict[str, str]): Словарь слов для игры.
    """
    if not words:
        print('Словарь пуст. Нечего тренировать.')
        return

    print(
        'Режим: Игра до первой ошибки! '
        'Чтобы выйти вручную, введите СТОП'
    )
    score = 0
    total_time = 0.0
    word_list = list(words.keys())

    while True:
        word = random.choice(word_list)
        correct = words[word]
        is_stop, is_correct, answer_time = ask_and_check(word, correct)

        if is_stop:
            print('Выход из режима по запросу пользователя.')
            break

        total_time += answer_time
        if is_correct:
            score += 1
            print(
                f'Верно! Всего очков: {score} '
                f'(ответ за {answer_time:.2f} секунд)'
            )
        else:
            print(f'Ошибка! Неверно. Правильный ответ: {correct}')
            break

    print_statistics(score, total_time)


def main() -> None:
    """Главная функция приложения."""
    words = load_words()
    print(f'Было загружено {len(words)} слов из файла words.txt')

    while True:
        menu = '''Меню:
    1. Начать игру
    2. Добавить слова
    3. Тренировка до первой ошибки
    4. Вывод всех слов
    5. Выход
'''
        print(menu)
        menu_choice = input('Пункт меню: ').strip()

        if menu_choice == '1':
            start_game(words)
        elif menu_choice == '2':
            add_words(words)
        elif menu_choice == '3':
            train_until_mistake(words)
        elif menu_choice == '4':
            show_all_words(words)
        elif menu_choice == '5':
            save_words(words)
            sys.exit(0)
        else:
            print('Неизвестный пункт меню')


if __name__ == '__main__':
    main()
