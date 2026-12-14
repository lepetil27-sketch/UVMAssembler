"""Главный модуль ассемблера УВМ."""

import sys

from src.config import parse_args
from src.assembler import (
    parse_csv,
    format_instruction,
)
from src.encoder import encode_program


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

    machine_code = encode_program(instructions)

    with open(args.output, "wb") as f:
        f.write(machine_code)

    print(f"Размер: {len(machine_code)} "
          f"байт")

    if args.test:
        _print_machine_code(machine_code)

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


def _print_machine_code(code: bytes
                        ) -> None:
    """Выводит машинный код в байтовом
    формате."""
    print("=== Машинный код ===")
    hex_str = ", ".join(
        f"0x{b:02X}" for b in code
    )
    print(hex_str)
    print("====================")


if __name__ == "__main__":
    sys.exit(main())