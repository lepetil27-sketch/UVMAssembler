"""Модуль кодирования команд в машинный
код (Этап 2)."""

from src.assembler import Instruction


_COMMAND_CODES = {
    "LOAD_CONST": 9,
    "LOAD_MEM": 4,
    "STORE_MEM": 8,
    "SHR": 15,
}


def encode_instruction(inst: Instruction
                       ) -> bytes:
    """Кодирует одну команду в 5 байт.

    Args:
        inst: объект команды.

    Returns:
        5 байт машинного кода.
    """
    opcode = _COMMAND_CODES[inst.opcode]
    args = inst.operands

    if inst.opcode == "LOAD_CONST":
        return _pack_bits_40(
            opcode, 4, args[0], 12,
            args[1], 3
        )
    if inst.opcode == "LOAD_MEM":
        return _pack_bits_40(
            opcode, 4, args[0], 27,
            args[1], 3
        )
    if inst.opcode == "STORE_MEM":
        return _pack_bits_40(
            opcode, 4, args[0], 3,
            args[1], 3
        )
    return _pack_bits_40(
        opcode, 4, args[0], 3,
        args[1], 3, args[2], 27
    )


def _pack_bits_40(
    field_a: int, bits_a: int,
    field_b: int, bits_b: int,
    field_c: int, bits_c: int,
    field_d: int = 0, bits_d: int = 0,
) -> bytes:
    """Упаковывает поля в 40 бит (5 байт).

    Little-endian по байтам, бит 0 —
    младший бит первого байта.
    """
    value = 0
    shift = 0
    mask_a = (1 << bits_a) - 1
    mask_b = (1 << bits_b) - 1
    mask_c = (1 << bits_c) - 1
    mask_d = (1 << bits_d) - 1

    value |= (field_a & mask_a) << shift
    shift += bits_a
    value |= (field_b & mask_b) << shift
    shift += bits_b
    value |= (field_c & mask_c) << shift
    shift += bits_c
    if bits_d > 0:
        value |= (field_d & mask_d) << shift

    return value.to_bytes(5,
                          byteorder="little")


def encode_program(
    instructions: list[Instruction],
) -> bytes:
    """Кодирует всю программу.

    Args:
        instructions: список команд.

    Returns:
        Машинный код программы.
    """
    result = b""
    for inst in instructions:
        result += encode_instruction(inst)
    return result