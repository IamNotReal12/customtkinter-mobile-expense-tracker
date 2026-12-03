import sqlite3

import pytest

from database import BaseDatos


@pytest.fixture
def db(tmp_path):
    return BaseDatos(str(tmp_path / "prueba.db"))


def test_saldo_inicial_es_cero(db):
    assert db.saldo() == 0


def test_registrar_suma_por_categoria(db):
    db.registrar("Música", 10)
    db.registrar("Música", 5)
    db.registrar("Llamadas", 20)
    assert db.saldo() == 35
    assert db.total_por_categoria() == {"Música": 15, "Llamadas": 20}


@pytest.mark.parametrize("monto", [0, -5])
def test_rechaza_montos_no_positivos(db, monto):
    with pytest.raises(sqlite3.IntegrityError):
        db.registrar("Otros", monto)


def test_migra_el_json_una_sola_vez(db, tmp_path):
    ruta = tmp_path / "Dtb.json"
    ruta.write_text('{"DineroInicial": 100}', encoding="utf-8")
    db.migrar_json(str(ruta))
    db.migrar_json(str(ruta))
    assert db.saldo() == 100
