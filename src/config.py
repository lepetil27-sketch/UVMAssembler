"""Модуль обработки параметров командной строки."""

import argparse


_ARGS_CONFIG = [
    ("input", {"type": str,
     "help": "путь к исходному CSV-файлу"}),
    ("output", {"type": str,
     "help": "путь к двоичному файлу"}),
    ("--test", {"action": "store_true",
     "help": "режим тестирования"}),
]


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ "
                    "(вариант 19)"
    )
    for name, kwargs in _ARGS_CONFIG:
        parser.add_argument(name, **kwargs)
    return parser.parse_args()