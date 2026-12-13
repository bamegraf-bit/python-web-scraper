# 🛒 Extractor de Catálogo de Productos y Precios (Web Scraper en Python)

Script automatizado en **Python** diseñado para extraer información estructurada de catálogos de comercio electrónico (nombre del producto, precio limpio en formato numérico, disponibilidad, calificación y enlace directo), eliminar duplicados y exportar los datos listos para análisis en **CSV** y **Excel (`.xlsx`)**.

## 🚀 Características principales
- **Navegación multipágina:** Recorre automáticamente múltiples páginas de resultados con control de pausas entre peticiones.
- **Limpieza de datos:** Normaliza textos, elimina símbolos de moneda mediante expresiones regulares (`re`) y convierte precios a valores numéricos listos para fórmulas en Excel.
- **Deduplicación y ordenamiento:** Filtra registros repetidos y ordena el catálogo por precio utilizando `pandas`.
- **Doble exportación:** Genera simultáneamente `catalogo_productos.csv` (codificación `utf-8-sig` compatible con Excel en español) y `catalogo_productos.xlsx`.

## 🛠️ Tecnologías utilizadas
- **Python 3.10+**
- `requests` (peticiones HTTP con cabeceras personalizadas)
- `BeautifulSoup4` (parseo y selección de elementos HTML/CSS)
- `pandas` & `openpyxl` (limpieza tabular y generación de hojas de cálculo)

## ⚙️ Instalación y uso

1. Clona este repositorio o descarga los archivos:

    git clone [https://github.com/bamegraf-bit/python-web-scraper.git](https://github.com/bamegraf-bit/python-web-scraper.git)
    cd python-web-scraper

2. Instala las dependencias:

    pip install -r requirements.txt

3. Ejecuta el extractor:

    python scraper.py

## 📊 Estructura de los datos exportados

| Columna | Descripción | Ejemplo |
| :--- | :--- | :--- |
| `Producto` | Nombre completo del artículo | *A Light in the Attic* |
| `Precio_USD` | Precio limpio en formato decimal | `51.77` |
| `Disponibilidad` | Estado de inventario | `Disponible` |
| `Calificacion_Estrellas` | Valoración numérica (1 a 5) | `3` |
| `URL_Producto` | Enlace directo a la ficha del artículo | `[https://books.toscrape.com/](https://books.toscrape.com/)...` |

---
*Desarrollado por **Juan Pablo** — Lic. en Administración mención Informática | Automatización y Desarrollo Web.*
