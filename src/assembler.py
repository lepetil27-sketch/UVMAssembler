"""Модуль парсинга CSV в промежуточное
представление (Этап 1)."""

import csv
from dataclasses import dataclass


@dataclass
class Instruction:
    """Команда УВМ в промежуточном
    представлении."""
    opcode: str
    operands: list[int]


_OPCODES = {
    "LOAD_CONST": 2,
    "LOAD_MEM": 2,
    "STORE_MEM": 2,
    "SHR": 3,
}


def parse_csv(path: str) -> list[Instruction]:
    """Парсит CSV-файл в список команд.

    Args:
        path: путь к CSV-файлу.

    Returns:
        Список объектов Instruction.

    Raises:
        ValueError: при неверном формате.
    """
    instructions = []
    with open(path, "r",
              encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        if header != ["opcode", "arg1",
                      "arg2", "arg3"]:
            raise ValueError(
                "Неверный заголовок CSV"
            )
        for row in reader:
            if not row or not row[0]:
                continue
            opcode = row[0]
            if opcode not in _OPCODES:
                raise ValueError(
                    f"Неизвестная команда: "
                    f"{opcode}"
                )
            num_args = _OPCODES[opcode]
            args = [
                int(x)
                for x in row[1:num_args + 1]
            ]
            if len(args) != num_args:
                raise ValueError(
                    f"Неверное число "
                    f"аргументов для {opcode}"
                )
            instructions.append(
                Instruction(opcode, args)
            )
    return instructions


def format_instruction(inst: Instruction
                       ) -> str:
    """Форматирует команду для вывода.

    Args:
        inst: объект команды.

    Returns:
        Строковое представление.
    """
    args_str = ", ".join(
        str(x) for x in inst.operands
    )
    return f"{inst.opcode}({args_str})"