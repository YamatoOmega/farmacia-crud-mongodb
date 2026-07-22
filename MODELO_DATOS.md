# Modelo de datos

## Base y colección

- Base de datos: `farmacia_db`
- Colección: `medicamentos`

## Ejemplo de documento

```javascript
{
  codigo: "MED001",
  nombre: "Paracetamol 500 mg",
  categoria: "Analgésico",
  principio_activo: "Paracetamol",
  formato: "Caja de 20 comprimidos",
  precio: 2490,
  stock: 85,
  requiere_receta: false,
  fecha_vencimiento: ISODate("2027-03-15T00:00:00Z"),
  laboratorio: {
    nombre: "Laboratorio Chile",
    pais: "Chile",
    contacto: "ventas@laboratoriochile.cl"
  },
  lotes: [
    {
      numero_lote: "PAR-2501",
      cantidad: 40,
      fecha_ingreso: ISODate("2026-05-10T00:00:00Z"),
      proveedor: "Distribuidora Central"
    }
  ]
}
```

## Requisitos cubiertos

- Subdocumento: `laboratorio`.
- Array de subdocumentos: `lotes`.
- Fecha significativa: `fecha_vencimiento`.
- Fecha adicional: `lotes.fecha_ingreso`.
