# Sistema CRUD de Farmacia con MongoDB y Python

Proyecto de consola desarrollado con **Python 3**, **PyMongo** y **MongoDB local**.

## Caso de estudio

El sistema administra el inventario de medicamentos de una farmacia.

Cada medicamento contiene:

- Campos raíz: código, nombre, categoría, principio activo, formato, precio, stock y receta.
- Un subdocumento `laboratorio`.
- Un array de subdocumentos `lotes`.
- Campos de fecha `fecha_vencimiento` y `lotes.fecha_ingreso`.

Al iniciar por primera vez, el sistema carga automáticamente **8 documentos** mediante `insert_many()`.

## Funcionalidades

1. Crear medicamento con `insert_one()`.
2. Listar todos los medicamentos usando proyección.
3. Consultar mediante `$gte`, `$lte`, `$ne` y `$in`.
4. Buscar por nombre usando `$regex`.
5. Buscar por rango de fechas.
6. Buscar dentro de `laboratorio` o `lotes`.
7. Actualizar campos raíz con `$set`.
8. Actualizar datos anidados usando `$set`, `$push`, operador posicional `$` y `$pull`.
9. Eliminar mediante una condición específica y confirmación.
10. Ejecutar un pipeline con `$match`, `$group`, `$sort` y `$project`.

## Requisitos

- Python 3.10 o superior.
- MongoDB Community Server iniciado localmente en `mongodb://localhost:27017/`.
- Git.

## Instalación en Windows

Abra PowerShell dentro de la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Si PowerShell bloquea la activación del entorno virtual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

También puede ejecutarse sin entorno virtual:

```powershell
python -m pip install -r requirements.txt
python app.py
```

## Base de datos

- Base: `farmacia_db`
- Colección: `medicamentos`
- Puerto MongoDB: `27017`

No es necesario crear la base manualmente: MongoDB la crea cuando el programa inserta los documentos iniciales.

## Pruebas recomendadas para la demo

- Opción 2: comprobar los 8 medicamentos precargados.
- Opción 3:
  - Buscar stock mayor o igual a `30`.
  - Buscar precio menor o igual a `5000`.
- Opción 4: buscar `para`.
- Opción 5: usar `2026-07-01` hasta `2026-12-31`.
- Opción 6:
  - País: `Chile`.
  - Proveedor: `FarmaSur`.
- Opción 7: modificar el precio de `MED001`.
- Opción 8: cambiar el contacto o agregar un lote a `MED001`.
- Opción 9: crear primero un medicamento de prueba y luego eliminarlo.
- Opción 10: mostrar el reporte agrupado por categoría.

## Publicación en GitHub

```powershell
git init
git add .
git commit -m "feat: implementar CRUD de farmacia con MongoDB y Python"
git branch -M main
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

El repositorio debe estar público para la demo.
