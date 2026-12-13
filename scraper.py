import re
import time
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}

MAPA_RATING = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def limpiar_precio(texto_precio: str) -> float:
    """Elimina símbolos de moneda y convierte el precio a número flotante."""
    numero = re.sub(r"[^\d.]", "", texto_precio)
    return float(numero) if numero else 0.0


def extraer_pagina(num_pagina: int) -> list[dict]:
    """Extrae los productos de una página específica del catálogo."""
    url = BASE_URL.format(num_pagina)
    respuesta = requests.get(url, headers=HEADERS, timeout=15)
    respuesta.encoding = "utf-8"

    if respuesta.status_code != 200:
        print(f"[!] No se pudo acceder a la página {num_pagina} (Status: {respuesta.status_code})")
        return []

    sopa = BeautifulSoup(respuesta.text, "html.parser")
    tarjetas = sopa.select("article.product_pod")
    productos = []

    for tarjeta in tarjetas:
        titulo_tag = tarjeta.select_one("h3 a")
        titulo = titulo_tag["title"].strip() if titulo_tag else "Sin título"
        enlace_relativo = titulo_tag["href"] if titulo_tag else ""
        enlace_completo = urljoin(url, enlace_relativo)

        precio_raw = tarjeta.select_one("p.price_color").get_text(strip=True)
        precio_limpio = limpiar_precio(precio_raw)

        stock_raw = tarjeta.select_one("p.instock.availability").get_text(strip=True)
        en_stock = "Disponible" if "In stock" in stock_raw else "Agotado"

        rating_clases = tarjeta.select_one("p.star-rating")["class"]
        rating_texto = next((c for c in rating_clases if c in MAPA_RATING), "Zero")
        rating_num = MAPA_RATING.get(rating_texto, 0)

        productos.append({
            "Producto": titulo,
            "Precio_USD": precio_limpio,
            "Disponibilidad": en_stock,
            "Calificacion_Estrellas": rating_num,
            "URL_Producto": enlace_completo,
        })

    return productos


def ejecutar_scraper(total_paginas: int = 3) -> None:
    """Ejecuta la extracción en lote y guarda los resultados limpios en CSV y Excel."""
    todos_los_productos = []

    print(f"Iniciando extracción de {total_paginas} páginas...")
    for pagina in range(1, total_paginas + 1):
        print(f" -> Procesando página {pagina}...")
        items = extraer_pagina(pagina)
        todos_los_productos.extend(items)
        time.sleep(0.5)  # Pausa respetuosa entre peticiones

    if not todos_los_productos:
        print("No se extrajeron datos.")
        return

    df = pd.DataFrame(todos_los_productos)
    df.drop_duplicates(subset=["Producto", "URL_Producto"], inplace=True)
    df.sort_values(by="Precio_USD", ascending=True, inplace=True)

    archivo_csv = "catalogo_productos.csv"
    archivo_xlsx = "catalogo_productos.xlsx"

    df.to_csv(archivo_csv, index=False, encoding="utf-8-sig")
    df.to_excel(archivo_xlsx, index=False, engine="openpyxl")

    print(f"\nExtracción completada: {len(df)} productos únicos guardados.")
    print(f"Archivos generados: '{archivo_csv}' y '{archivo_xlsx}'.")


if __name__ == "__main__":
    ejecutar_scraper(total_paginas=3)
