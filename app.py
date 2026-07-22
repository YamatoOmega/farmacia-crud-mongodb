from __future__ import annotations

from datetime import datetime
from typing import Any

from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import PyMongoError, ServerSelectionTimeoutError


MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "farmacia_db"
COLLECTION_NAME = "medicamentos"


DATOS_INICIALES = [
    {
        "codigo": "MED001",
        "nombre": "Paracetamol 500 mg",
        "categoria": "Analgésico",
        "principio_activo": "Paracetamol",
        "formato": "Caja de 20 comprimidos",
        "precio": 2490,
        "stock": 85,
        "requiere_receta": False,
        "fecha_vencimiento": datetime(2027, 3, 15),
        "laboratorio": {
            "nombre": "Laboratorio Chile",
            "pais": "Chile",
            "contacto": "ventas@laboratoriochile.cl",
        },
        "lotes": [
            {
                "numero_lote": "PAR-2501",
                "cantidad": 40,
                "fecha_ingreso": datetime(2026, 5, 10),
                "proveedor": "Distribuidora Central",
            },
            {
                "numero_lote": "PAR-2502",
                "cantidad": 45,
                "fecha_ingreso": datetime(2026, 7, 1),
                "proveedor": "FarmaSur",
            },
        ],
    },
    {
        "codigo": "MED002",
        "nombre": "Ibuprofeno 400 mg",
        "categoria": "Antiinflamatorio",
        "principio_activo": "Ibuprofeno",
        "formato": "Caja de 20 comprimidos",
        "precio": 3990,
        "stock": 52,
        "requiere_receta": False,
        "fecha_vencimiento": datetime(2026, 11, 30),
        "laboratorio": {
            "nombre": "Mintlab",
            "pais": "Chile",
            "contacto": "contacto@mintlab.cl",
        },
        "lotes": [
            {
                "numero_lote": "IBU-610",
                "cantidad": 52,
                "fecha_ingreso": datetime(2026, 6, 18),
                "proveedor": "FarmaSur",
            }
        ],
    },
    {
        "codigo": "MED003",
        "nombre": "Amoxicilina 500 mg",
        "categoria": "Antibiótico",
        "principio_activo": "Amoxicilina",
        "formato": "Caja de 21 cápsulas",
        "precio": 6990,
        "stock": 28,
        "requiere_receta": True,
        "fecha_vencimiento": datetime(2027, 1, 20),
        "laboratorio": {
            "nombre": "Saval",
            "pais": "Chile",
            "contacto": "pedidos@saval.cl",
        },
        "lotes": [
            {
                "numero_lote": "AMX-701",
                "cantidad": 28,
                "fecha_ingreso": datetime(2026, 7, 5),
                "proveedor": "Droguería Andina",
            }
        ],
    },
    {
        "codigo": "MED004",
        "nombre": "Loratadina 10 mg",
        "categoria": "Antialérgico",
        "principio_activo": "Loratadina",
        "formato": "Caja de 30 comprimidos",
        "precio": 4590,
        "stock": 34,
        "requiere_receta": False,
        "fecha_vencimiento": datetime(2026, 9, 18),
        "laboratorio": {
            "nombre": "Bagó",
            "pais": "Argentina",
            "contacto": "distribucion@bago.com",
        },
        "lotes": [
            {
                "numero_lote": "LOR-112",
                "cantidad": 34,
                "fecha_ingreso": datetime(2026, 4, 22),
                "proveedor": "Distribuidora Central",
            }
        ],
    },
    {
        "codigo": "MED005",
        "nombre": "Omeprazol 20 mg",
        "categoria": "Gastrointestinal",
        "principio_activo": "Omeprazol",
        "formato": "Caja de 30 cápsulas",
        "precio": 5290,
        "stock": 19,
        "requiere_receta": False,
        "fecha_vencimiento": datetime(2026, 8, 15),
        "laboratorio": {
            "nombre": "Andrómaco",
            "pais": "Chile",
            "contacto": "ventas@andromaco.cl",
        },
        "lotes": [
            {
                "numero_lote": "OME-882",
                "cantidad": 19,
                "fecha_ingreso": datetime(2026, 3, 12),
                "proveedor": "Droguería Andina",
            }
        ],
    },
    {
        "codigo": "MED006",
        "nombre": "Salbutamol inhalador",
        "categoria": "Respiratorio",
        "principio_activo": "Salbutamol",
        "formato": "Inhalador de 200 dosis",
        "precio": 8990,
        "stock": 14,
        "requiere_receta": True,
        "fecha_vencimiento": datetime(2027, 6, 10),
        "laboratorio": {
            "nombre": "GSK",
            "pais": "Reino Unido",
            "contacto": "clientes@gsk.com",
        },
        "lotes": [
            {
                "numero_lote": "SAL-900",
                "cantidad": 14,
                "fecha_ingreso": datetime(2026, 7, 8),
                "proveedor": "FarmaGlobal",
            }
        ],
    },
    {
        "codigo": "MED007",
        "nombre": "Metformina 850 mg",
        "categoria": "Antidiabético",
        "principio_activo": "Metformina",
        "formato": "Caja de 30 comprimidos",
        "precio": 6490,
        "stock": 47,
        "requiere_receta": True,
        "fecha_vencimiento": datetime(2027, 4, 25),
        "laboratorio": {
            "nombre": "Sanofi",
            "pais": "Francia",
            "contacto": "contacto@sanofi.com",
        },
        "lotes": [
            {
                "numero_lote": "MET-220",
                "cantidad": 47,
                "fecha_ingreso": datetime(2026, 5, 30),
                "proveedor": "FarmaGlobal",
            }
        ],
    },
    {
        "codigo": "MED008",
        "nombre": "Diclofenaco gel 1%",
        "categoria": "Antiinflamatorio",
        "principio_activo": "Diclofenaco",
        "formato": "Tubo de 50 gramos",
        "precio": 5990,
        "stock": 7,
        "requiere_receta": False,
        "fecha_vencimiento": datetime(2026, 7, 31),
        "laboratorio": {
            "nombre": "Genérico Nacional",
            "pais": "Chile",
            "contacto": "ventas@genericonacional.cl",
        },
        "lotes": [
            {
                "numero_lote": "DIC-099",
                "cantidad": 7,
                "fecha_ingreso": datetime(2026, 1, 16),
                "proveedor": "Distribuidora Central",
            }
        ],
    },
]


def conectar() -> tuple[MongoClient, Collection]:
    """Conecta con MongoDB local y devuelve el cliente y la colección."""
    cliente = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    cliente.admin.command("ping")
    coleccion = cliente[DB_NAME][COLLECTION_NAME]
    return cliente, coleccion


def cargar_datos_iniciales(coleccion: Collection) -> None:
    """Inserta ocho documentos con insert_many si la colección está vacía."""
    if coleccion.count_documents({}) == 0:
        resultado = coleccion.insert_many(DATOS_INICIALES)
        print(f"\nSe precargaron {len(resultado.inserted_ids)} medicamentos con insert_many().")
    else:
        print(f"\nLa colección ya contiene {coleccion.count_documents({})} documentos.")


def texto_no_vacio(mensaje: str) -> str:
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("El valor no puede quedar vacío.")


def leer_entero(mensaje: str, minimo: int | None = None) -> int:
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo is not None and valor < minimo:
                print(f"Debe ser un número mayor o igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Ingrese un número entero válido.")


def leer_pesos(mensaje: str, minimo: int | None = None) -> int:
    while True:
        try:
            entrada = input(mensaje).replace("$", "").replace(" ", "")
            valor = int(entrada.replace(".", "").replace(",", ""))
            if minimo is not None and valor < minimo:
                print(f"El precio debe ser mayor o igual a ${minimo:,.0f}.")
                continue
            return valor
        except ValueError:
            print("Ingrese un precio válido en pesos chilenos. Ejemplo: $2,790.")


def leer_booleano(mensaje: str) -> bool:
    while True:
        valor = input(mensaje).strip().lower()
        if valor in {"s", "si", "sí"}:
            return True
        if valor in {"n", "no"}:
            return False
        print("Responda S o N.")


def leer_fecha(mensaje: str) -> datetime:
    while True:
        valor = input(f"{mensaje} (AAAA-MM-DD): ").strip()
        try:
            return datetime.strptime(valor, "%Y-%m-%d")
        except ValueError:
            print("Fecha inválida. Ejemplo correcto: 2027-12-31.")


def fecha_texto(valor: Any) -> str:
    if isinstance(valor, datetime):
        return valor.strftime("%Y-%m-%d")
    return str(valor)


def imprimir_documento(doc: dict[str, Any]) -> None:
    print("\n" + "-" * 66)
    print(f"ID MongoDB        : {doc.get('_id', 'Sin ID')}")
    print(f"Código            : {doc.get('codigo', '')}")
    print(f"Nombre            : {doc.get('nombre', '')}")
    print(f"Categoría         : {doc.get('categoria', '')}")
    print(f"Principio activo  : {doc.get('principio_activo', '')}")
    print(f"Formato           : {doc.get('formato', '')}")
    print(f"Precio            : ${doc.get('precio', 0):,.0f}")
    print(f"Stock             : {doc.get('stock', 0)}")
    print(f"Requiere receta   : {'Sí' if doc.get('requiere_receta') else 'No'}")
    print(f"Fecha vencimiento : {fecha_texto(doc.get('fecha_vencimiento'))}")

    laboratorio = doc.get("laboratorio", {})
    print("Laboratorio:")
    print(f"  Nombre          : {laboratorio.get('nombre', '')}")
    print(f"  País            : {laboratorio.get('pais', '')}")
    print(f"  Contacto        : {laboratorio.get('contacto', '')}")

    print("Lotes:")
    lotes = doc.get("lotes", [])
    if not lotes:
        print("  Sin lotes registrados.")
    for lote in lotes:
        print(
            "  - "
            f"{lote.get('numero_lote', '')} | "
            f"cantidad: {lote.get('cantidad', 0)} | "
            f"ingreso: {fecha_texto(lote.get('fecha_ingreso'))} | "
            f"proveedor: {lote.get('proveedor', '')}"
        )


def imprimir_resultados(documentos: list[dict[str, Any]]) -> None:
    if not documentos:
        print("\nNo se encontraron documentos.")
        return
    print(f"\nResultados encontrados: {len(documentos)}")
    for doc in documentos:
        imprimir_documento(doc)


def crear_medicamento(coleccion: Collection) -> None:
    print("\n=== CREAR MEDICAMENTO ===")
    codigo = texto_no_vacio("Código único: ").upper()

    if coleccion.find_one({"codigo": codigo}):
        print("Ya existe un medicamento con ese código.")
        return

    medicamento = {
        "codigo": codigo,
        "nombre": texto_no_vacio("Nombre: "),
        "categoria": texto_no_vacio("Categoría: "),
        "principio_activo": texto_no_vacio("Principio activo: "),
        "formato": texto_no_vacio("Formato/presentación: "),
        "precio": leer_pesos("Precio: $", 0),
        "stock": leer_entero("Stock total: ", 0),
        "requiere_receta": leer_booleano("¿Requiere receta? (S/N): "),
        "fecha_vencimiento": leer_fecha("Fecha de vencimiento"),
        "laboratorio": {
            "nombre": texto_no_vacio("Nombre del laboratorio: "),
            "pais": texto_no_vacio("País del laboratorio: "),
            "contacto": texto_no_vacio("Contacto del laboratorio: "),
        },
        "lotes": [],
    }

    cantidad_lotes = leer_entero("Cantidad de lotes a registrar: ", 1)
    for numero in range(1, cantidad_lotes + 1):
        print(f"\nLote {numero}:")
        medicamento["lotes"].append(
            {
                "numero_lote": texto_no_vacio("Número de lote: ").upper(),
                "cantidad": leer_entero("Cantidad del lote: ", 0),
                "fecha_ingreso": leer_fecha("Fecha de ingreso"),
                "proveedor": texto_no_vacio("Proveedor: "),
            }
        )

    resultado = coleccion.insert_one(medicamento)
    print(f"\nMedicamento creado correctamente con insert_one(). ID: {resultado.inserted_id}")


def listar_medicamentos(coleccion: Collection) -> None:
    documentos = list(
        coleccion.find(
            {},
            {
                "codigo": 1,
                "nombre": 1,
                "categoria": 1,
                "precio": 1,
                "stock": 1,
                "fecha_vencimiento": 1,
                "laboratorio": 1,
                "lotes": 1,
                "principio_activo": 1,
                "formato": 1,
                "requiere_receta": 1,
            },
        ).sort("codigo", 1)
    )
    imprimir_resultados(documentos)


def buscar_campo_simple(coleccion: Collection) -> None:
    print(
        "\n=== BÚSQUEDA POR CAMPO SIMPLE ===\n"
        "1. Stock mayor o igual a un valor ($gte)\n"
        "2. Precio menor o igual a un valor ($lte)\n"
        "3. Stock distinto de un valor ($ne)\n"
        "4. Categoría incluida en una lista ($in)"
    )
    opcion = input("Seleccione: ").strip()

    if opcion == "1":
        valor = leer_entero("Stock mínimo: ", 0)
        filtro = {"stock": {"$gte": valor}}
    elif opcion == "2":
        valor = leer_pesos("Precio máximo: $", 0)
        filtro = {"precio": {"$lte": valor}}
    elif opcion == "3":
        valor = leer_entero("Stock que desea excluir: ", 0)
        filtro = {"stock": {"$ne": valor}}
    elif opcion == "4":
        categorias = [
            item.strip()
            for item in input("Categorías separadas por coma: ").split(",")
            if item.strip()
        ]
        if not categorias:
            print("Debe ingresar al menos una categoría.")
            return
        filtro = {"categoria": {"$in": categorias}}
    else:
        print("Opción inválida.")
        return

    proyeccion = {
        "codigo": 1,
        "nombre": 1,
        "categoria": 1,
        "precio": 1,
        "stock": 1,
        "fecha_vencimiento": 1,
        "laboratorio": 1,
        "lotes": 1,
        "principio_activo": 1,
        "formato": 1,
        "requiere_receta": 1,
    }
    imprimir_resultados(list(coleccion.find(filtro, proyeccion).sort("nombre", 1)))


def buscar_regex(coleccion: Collection) -> None:
    texto = texto_no_vacio("\nTexto contenido en el nombre del medicamento: ")
    filtro = {"nombre": {"$regex": texto, "$options": "i"}}
    imprimir_resultados(list(coleccion.find(filtro).sort("nombre", 1)))


def buscar_rango_fechas(coleccion: Collection) -> None:
    print("\n=== BÚSQUEDA POR RANGO DE VENCIMIENTO ===")
    fecha_inicio = leer_fecha("Fecha inicial")
    fecha_fin = leer_fecha("Fecha final")
    if fecha_fin < fecha_inicio:
        print("La fecha final no puede ser anterior a la fecha inicial.")
        return

    filtro = {
        "fecha_vencimiento": {
            "$gte": fecha_inicio,
            "$lte": fecha_fin,
        }
    }
    imprimir_resultados(list(coleccion.find(filtro).sort("fecha_vencimiento", 1)))


def buscar_anidado(coleccion: Collection) -> None:
    print(
        "\n=== BÚSQUEDA EN SUBDOCUMENTO O ARRAY ===\n"
        "1. País del laboratorio (subdocumento)\n"
        "2. Proveedor de un lote (array de subdocumentos)"
    )
    opcion = input("Seleccione: ").strip()
    texto = texto_no_vacio("Texto a buscar: ")

    if opcion == "1":
        filtro = {"laboratorio.pais": {"$regex": texto, "$options": "i"}}
    elif opcion == "2":
        filtro = {"lotes.proveedor": {"$regex": texto, "$options": "i"}}
    else:
        print("Opción inválida.")
        return

    imprimir_resultados(list(coleccion.find(filtro).sort("nombre", 1)))


def buscar_por_codigo(coleccion: Collection, codigo: str) -> dict[str, Any] | None:
    return coleccion.find_one({"codigo": codigo.upper()})


def actualizar_raiz(coleccion: Collection) -> None:
    codigo = texto_no_vacio("\nCódigo del medicamento: ").upper()
    anterior = buscar_por_codigo(coleccion, codigo)
    if not anterior:
        print("Medicamento no encontrado.")
        return

    print("\nDocumento antes de actualizar:")
    imprimir_documento(anterior)
    print(
        "\nCampo raíz a modificar:\n"
        "1. Precio\n"
        "2. Stock\n"
        "3. Categoría\n"
        "4. Requiere receta"
    )
    opcion = input("Seleccione: ").strip()

    if opcion == "1":
        cambio = {"precio": leer_pesos("Nuevo precio: $", 0)}
    elif opcion == "2":
        cambio = {"stock": leer_entero("Nuevo stock: ", 0)}
    elif opcion == "3":
        cambio = {"categoria": texto_no_vacio("Nueva categoría: ")}
    elif opcion == "4":
        cambio = {"requiere_receta": leer_booleano("¿Requiere receta? (S/N): ")}
    else:
        print("Opción inválida.")
        return

    resultado = coleccion.update_one({"codigo": codigo}, {"$set": cambio})
    print(f"\nDocumentos modificados: {resultado.modified_count}")
    actualizado = buscar_por_codigo(coleccion, codigo)
    if actualizado:
        print("\nDocumento después de actualizar:")
        imprimir_documento(actualizado)


def actualizar_anidado(coleccion: Collection) -> None:
    codigo = texto_no_vacio("\nCódigo del medicamento: ").upper()
    anterior = buscar_por_codigo(coleccion, codigo)
    if not anterior:
        print("Medicamento no encontrado.")
        return

    print("\nDocumento antes de actualizar:")
    imprimir_documento(anterior)
    print(
        "\nActualización anidada:\n"
        "1. Cambiar contacto del laboratorio ($set)\n"
        "2. Agregar un nuevo lote ($push)\n"
        "3. Cambiar cantidad de un lote ($set con operador posicional)\n"
        "4. Eliminar un lote ($pull)"
    )
    opcion = input("Seleccione: ").strip()

    if opcion == "1":
        nuevo_contacto = texto_no_vacio("Nuevo contacto: ")
        resultado = coleccion.update_one(
            {"codigo": codigo},
            {"$set": {"laboratorio.contacto": nuevo_contacto}},
        )
    elif opcion == "2":
        nuevo_lote = {
            "numero_lote": texto_no_vacio("Número de lote: ").upper(),
            "cantidad": leer_entero("Cantidad: ", 0),
            "fecha_ingreso": leer_fecha("Fecha de ingreso"),
            "proveedor": texto_no_vacio("Proveedor: "),
        }
        resultado = coleccion.update_one(
            {"codigo": codigo},
            {"$push": {"lotes": nuevo_lote}},
        )
    elif opcion == "3":
        numero_lote = texto_no_vacio("Número del lote: ").upper()
        cantidad = leer_entero("Nueva cantidad: ", 0)
        resultado = coleccion.update_one(
            {"codigo": codigo, "lotes.numero_lote": numero_lote},
            {"$set": {"lotes.$.cantidad": cantidad}},
        )
    elif opcion == "4":
        numero_lote = texto_no_vacio("Número del lote a eliminar: ").upper()
        resultado = coleccion.update_one(
            {"codigo": codigo},
            {"$pull": {"lotes": {"numero_lote": numero_lote}}},
        )
    else:
        print("Opción inválida.")
        return

    print(f"\nDocumentos modificados: {resultado.modified_count}")
    actualizado = buscar_por_codigo(coleccion, codigo)
    if actualizado:
        print("\nDocumento después de actualizar:")
        imprimir_documento(actualizado)


def eliminar_medicamento(coleccion: Collection) -> None:
    codigo = texto_no_vacio("\nCódigo del medicamento que desea eliminar: ").upper()
    documento = buscar_por_codigo(coleccion, codigo)
    if not documento:
        print("Medicamento no encontrado.")
        return

    print("\nDocumento que será eliminado:")
    imprimir_documento(documento)
    confirmar = input("\nEscriba ELIMINAR para confirmar: ").strip()

    if confirmar != "ELIMINAR":
        print("Operación cancelada.")
        return

    resultado = coleccion.delete_one({"codigo": codigo})
    print(f"Documentos eliminados: {resultado.deleted_count}")


def reporte_agregacion(coleccion: Collection) -> None:
    """Reporte por categoría con $match, $group, $sort y $project."""
    pipeline = [
        {"$match": {"stock": {"$gt": 0}}},
        {
            "$group": {
                "_id": "$categoria",
                "cantidad_productos": {"$sum": 1},
                "stock_total": {"$sum": "$stock"},
                "precio_promedio": {"$avg": "$precio"},
                "valor_inventario": {
                    "$sum": {"$multiply": ["$precio", "$stock"]}
                },
            }
        },
        {"$sort": {"valor_inventario": -1}},
        {
            "$project": {
                "_id": 0,
                "categoria": "$_id",
                "cantidad_productos": 1,
                "stock_total": 1,
                "precio_promedio": 1,
                "valor_inventario": 1,
            }
        },
    ]

    resultados = list(coleccion.aggregate(pipeline))
    print("\n=== REPORTE DE INVENTARIO POR CATEGORÍA ===")
    if not resultados:
        print("No hay datos para mostrar.")
        return

    for fila in resultados:
        print(
            f"\nCategoría          : {fila['categoria']}\n"
            f"Productos distintos: {fila['cantidad_productos']}\n"
            f"Stock total        : {fila['stock_total']}\n"
            f"Precio promedio    : ${fila['precio_promedio']:,.0f}\n"
            f"Valor inventario   : ${fila['valor_inventario']:,.0f}"
        )


def mostrar_menu() -> None:
    print(
        "\n" + "=" * 66 + "\n"
        " SISTEMA CRUD - FARMACIA (MongoDB + Python)\n"
        + "=" * 66
        + "\n"
        "1. Crear un medicamento\n"
        "2. Listar todos los medicamentos\n"
        "3. Buscar por campo simple con operador de comparación\n"
        "4. Buscar medicamento por expresión regular\n"
        "5. Buscar por rango de fechas de vencimiento\n"
        "6. Buscar dentro de subdocumento o array\n"
        "7. Actualizar campo del documento raíz\n"
        "8. Actualizar subdocumento o array de subdocumentos\n"
        "9. Eliminar un medicamento con condición específica\n"
        "10. Reporte con pipeline de agregación\n"
        "0. Salir\n"
    )


def main() -> None:
    cliente: MongoClient | None = None
    try:
        cliente, coleccion = conectar()
        print("Conexión exitosa con MongoDB local.")
        cargar_datos_iniciales(coleccion)

        acciones = {
            "1": crear_medicamento,
            "2": listar_medicamentos,
            "3": buscar_campo_simple,
            "4": buscar_regex,
            "5": buscar_rango_fechas,
            "6": buscar_anidado,
            "7": actualizar_raiz,
            "8": actualizar_anidado,
            "9": eliminar_medicamento,
            "10": reporte_agregacion,
        }

        while True:
            mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "0":
                print("Sistema finalizado.")
                break

            accion = acciones.get(opcion)
            if not accion:
                print("Opción inválida.")
                continue

            try:
                accion(coleccion)
            except PyMongoError as error:
                print(f"Error de MongoDB: {error}")
            except Exception as error:
                print(f"Error inesperado: {error}")

            input("\nPresione Enter para volver al menú...")

    except ServerSelectionTimeoutError:
        print(
            "\nNo fue posible conectar con MongoDB local.\n"
            "Verifique que el servicio MongoDB esté iniciado en el puerto 27017."
        )
    except PyMongoError as error:
        print(f"\nError al conectar con MongoDB: {error}")
    finally:
        if cliente is not None:
            cliente.close()


if __name__ == "__main__":
    main()
