"""Главный модуль ассемблера УВМ."""

import sys

from src.config import parse_args
from src.assembler import (
    parse_csv,
    format_instruction,
)


def main() -> int:
    """Точка входа."""
    args = parse_args()

    try:
        instructions = parse_csv(args.input)
    except (FileNotFoundError, ValueError
            ) as exc:
        print(f"Ошибка: {exc}",
              file=sys.stderr)
        return 1

    if args.test:
        _print_intermediate(instructions)

    print(f"Команд: {len(instructions)}")
    return 0


def _print_intermediate(instructions
                        ) -> None:
    """Выводит промежуточное представление."""
    print("=== Промежуточное "
          "представление ===")
    for i, inst in enumerate(instructions):
        print(f"  {i}: "
              f"{format_instruction(inst)}")
    print("===============================")


if __name__ == "__main__":
    sys.exit(main())