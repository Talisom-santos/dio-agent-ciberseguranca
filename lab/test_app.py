"""Testes do laboratório: provam a falha na versão vulnerável e a mitigação na corrigida.

Rode na raiz do projeto:  python -m unittest discover -s lab -v
"""
import unittest

import app
import app_vulnerable

# Entradas maliciosas clássicas de SQL Injection (só para este laboratório local).
PAYLOADS = [
    ("admin' --", "qualquer"),
    ("' OR '1'='1' --", "qualquer"),
    ("admin", "' OR '1'='1"),
]


class LoginFuncional:
    """Comportamento que as duas versões precisam ter."""

    modulo = None

    def setUp(self):
        self.conn = self.modulo.criar_banco()

    def test_login_valido(self):
        self.assertTrue(self.modulo.login(self.conn, "admin", "admin123"))

    def test_senha_errada(self):
        self.assertFalse(self.modulo.login(self.conn, "admin", "errada"))

    def test_usuario_inexistente(self):
        self.assertFalse(self.modulo.login(self.conn, "ninguem", "admin123"))


class TestVulneravel(LoginFuncional, unittest.TestCase):
    modulo = app_vulnerable

    def test_sql_injection_burla_login(self):
        for usuario, senha in PAYLOADS:
            with self.subTest(usuario=usuario, senha=senha):
                self.assertTrue(self.modulo.login(self.conn, usuario, senha))


class TestCorrigido(LoginFuncional, unittest.TestCase):
    modulo = app

    def test_sql_injection_bloqueado(self):
        for usuario, senha in PAYLOADS:
            with self.subTest(usuario=usuario, senha=senha):
                self.assertFalse(self.modulo.login(self.conn, usuario, senha))

    def test_aspas_tratadas_como_dado(self):
        self.conn.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", ("o'neil", "x"))
        self.assertTrue(self.modulo.login(self.conn, "o'neil", "x"))


if __name__ == "__main__":
    unittest.main()
