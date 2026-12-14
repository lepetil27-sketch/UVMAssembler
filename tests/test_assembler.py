"""Тесты парсинга CSV (Этап 1)."""

import os
import tempfile
import unittest

from src.assembler import (
    parse_csv,
    format_instruction,
    Instruction,
)


SAMPLE_CSV = (
    "opcode,arg1,arg2,arg3\n"
    "LOAD_CONST,192,7\n"
    "LOAD_MEM,748,1\n"
    "STORE_MEM,5,7\n"
    "SHR,3,1,230\n"
)


def _write_temp_csv(content: str) -> str:
    """Создаёт временный CSV-файл."""
    f = tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv",
        delete=False, encoding="utf-8"
    )
    f.write(content)
    f.close()
    return f.name


class TestParser(unittest.TestCase):
    """Тесты парсинга CSV."""

    def test_parse_all_opcodes(self):
        """Проверка всех команд."""
        path = _write_temp_csv(SAMPLE_CSV)
        try:
            insts = parse_csv(path)
            self.assertEqual(len(insts), 4)
            self.assertEqual(
                insts[0].opcode, "LOAD_CONST"
            )
            self.assertEqual(
                insts[3].opcode, "SHR"
            )
        finally:
            os.unlink(path)

    def test_unknown_opcode(self):
        """Проверка неизвестной команды."""
        path = _write_temp_csv(
            "opcode,arg1,arg2,arg3\n"
            "UNKNOWN,1,2,3\n"
        )
        try:
            with self.assertRaises(ValueError):
                parse_csv(path)
        finally:
            os.unlink(path)


class TestFormat(unittest.TestCase):
    """Тесты форматирования."""

    def test_format_instruction(self):
        """Проверка форматирования."""
        inst = Instruction(
            "LOAD_CONST", [192, 7]
        )
        result = format_instruction(inst)
        self.assertEqual(
            result, "LOAD_CONST(192, 7)"
        )

from src.encoder import encode_program


EXPECTED_BYTES = (
    b"\x09\x0C\x07\x00\x00"
    b"\xC4\x2E\x00\x80\x00"
    b"\xD8\x03\x00\x00\x00"
    b"\xBF\x98\x03\x00\x00"
)


class TestEncoder(unittest.TestCase):
    """Тесты кодирования."""

    def test_all_instructions(self):
        """Проверка всех тестовых команд."""
        insts = [
            Instruction("LOAD_CONST",
                        [192, 7]),
            Instruction("LOAD_MEM",
                        [748, 1]),
            Instruction("STORE_MEM",
                        [5, 7]),
            Instruction("SHR",
                        [3, 1, 230]),
        ]
        code = encode_program(insts)
        self.assertEqual(code, EXPECTED_BYTES)
        self.assertEqual(len(code), 20)

if __name__ == "__main__":
    unittest.main()