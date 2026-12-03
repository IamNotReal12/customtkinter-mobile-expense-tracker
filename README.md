# 📱 Gestor de ingresos con interfaz móvil

Aplicación de escritorio en Python y CustomTkinter que simula un celular para registrar ingresos de dinero por categoría.

## Características

- Interfaz tipo móvil con reloj en tiempo real.
- Seis categorías de ingreso.
- Cada ingreso se guarda en SQLite con categoría y fecha.
- Registro de eventos con `logging`.
- Importa el saldo de la versión anterior (`dt/Dtb.json`).

## Instalación

```bash
git clone https://github.com/IamNotReal12/customtkinter-mobile-expense-tracker.git
cd customtkinter-mobile-expense-tracker
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
python GestorIngresos.py
```

## Base de datos

Se crea automáticamente en `dt/gestor.db`. Para ver cuánto hay por categoría:

```sql
SELECT categoria, SUM(monto) AS total
FROM movimientos
GROUP BY categoria
ORDER BY total DESC;
```

## Pruebas

```bash
pip install pytest
python -m pytest
```

## Licencia

[MIT](LICENSE)
