"""Persistencia en SQLite de los movimientos de dinero."""
import json
import os
import sqlite3
from contextlib import closing

ESQUEMA = """
CREATE TABLE IF NOT EXISTS movimientos (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria TEXT    NOT NULL,
    monto     INTEGER NOT NULL CHECK (monto > 0),
    creado_en TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
)
"""


class BaseDatos:
    def __init__(self, ruta):
        self.ruta = ruta
        self._ejecutar(ESQUEMA)

    def _ejecutar(self, sql, parametros=()):
        with closing(sqlite3.connect(self.ruta)) as conn, conn:
            return conn.execute(sql, parametros).fetchall()

    def registrar(self, categoria, monto):
        self._ejecutar(
            "INSERT INTO movimientos (categoria, monto) VALUES (?, ?)",
            (categoria, monto),
        )

    def saldo(self):
        return self._ejecutar("SELECT COALESCE(SUM(monto), 0) FROM movimientos")[0][0]

    def total_por_categoria(self):
        return dict(self._ejecutar(
            "SELECT categoria, SUM(monto) FROM movimientos GROUP BY categoria"
        ))

    def migrar_json(self, ruta_json):
        """Importa una sola vez el saldo guardado por la versión anterior."""
        if self._ejecutar("SELECT 1 FROM movimientos LIMIT 1"):
            return
        if not os.path.exists(ruta_json):
            return
        try:
            with open(ruta_json, encoding="utf-8") as archivo:
                saldo = json.load(archivo).get("DineroInicial", 0)
        except json.JSONDecodeError:
            return
        if saldo > 0:
            self.registrar("Saldo anterior", saldo)
