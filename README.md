# Tópicos BI — Proyecto MongoDB

Ejemplos prácticos de conexión, operaciones CRUD, pipelines de agregación y visualización con Python, PyMongo, pandas y Jupyter Notebook.

## Estructura

- `data/sample_data.json`: Documentos de ejemplo para las colecciones `editores` y `libros`.
- `notebook/tutorial_mongodb.ipynb`: Notebook interactivo (conexión, inserción, consultas, agregaciones y gráficos con pandas).
- `notebook/inserts.py`: Script de inserción de ejemplo (`insert_one` / `insert_many`).
- `notebook/load_sample_data.py`: Script para cargar `data/sample_data.json` en MongoDB usando `insert_many`.
- `notebook/`: Otros scripts de referencia (`connect.py`, `reads.py`, `updates.py`, `deletes.py`, `advanced_queries.py`, `aggregation_examples.py`, `indexes_and_perf.py`).

## Inicio rápido

1. **Crear el entorno virtual**

```powershell
python -m venv venv
```

2. **Activar el entorno virtual**

- En Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

- En Linux / macOS:

```bash
source venv/bin/activate
```

3. **Instalar dependencias**

```powershell
pip install -r requirements.txt
```

4. **Crear el archivo `.env`**

Copia `.env.example` como `.env` y completa tus credenciales de MongoDB Atlas o local:

```powershell
Copy-Item .env.example .env
```

5. **Ejecutar los scripts o el notebook**

- Insertar documentos de ejemplo con `inserts.py`:

```powershell
python notebook/inserts.py
```

- Cargar `data/sample_data.json` (`editores` y `libros`, usa `--reset` para limpiar antes):

```powershell
python notebook/load_sample_data.py
```

- Abrir el notebook interactivo:

```powershell
jupyter notebook notebook/tutorial_mongodb.ipynb
```
