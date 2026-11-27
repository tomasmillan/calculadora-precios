# Calculadora de precios para dropshipping

Herramienta web para calcular a cuánto vender un producto de dropshipping y cuánto se gana de verdad por cada venta, teniendo en cuenta costos, envío, publicidad y comisiones. Incluye una opinión de IA sobre si el precio es competitivo en el mercado argentino.

## Sobre el proyecto

Es el segundo proyecto del curso de Python e IA que estoy haciendo. Lo armé para resolver un problema real de mi tienda de dropshipping: las comisiones de Tiendanube y Mercado Pago se cobran sobre el precio final, así que sumarlas como un costo más da un precio equivocado y una ganancia menor a la esperada.

## Qué hace

- Calcula el precio de venta con dos criterios de margen:
  - un porcentaje sobre el costo del producto
  - un porcentaje sobre el precio de venta
- Muestra los costos, las comisiones en pesos, la ganancia real y el margen real
- Guarda una tabla con los productos calculados para compararlos
- Le pide a Claude una opinión breve sobre si el precio es competitivo

## La fórmula

Las comisiones son un porcentaje del precio de venta, por eso se despeja el precio así:

```
Margen sobre el costo:   precio = (costos + ganancia deseada) / (1 − comisiones)
Margen sobre el precio:  precio = costos / (1 − comisiones − margen)
```

## Tecnologías

- **Backend:** Python, FastAPI, Pydantic, Claude API (Anthropic)
- **Frontend:** HTML, CSS, JavaScript

## Estructura

- `calculos.py`: las fórmulas, sin dependencias externas
- `api.py`: la API (`POST /calcular` y `POST /opinion`) y la página web
- `index.html`, `style.css`, `script.js`: la interfaz

## Correrlo en local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "ANTHROPIC_API_KEY=tu_api_key" > .env
uvicorn api:app --reload
```

Después abrí http://127.0.0.1:8000

## Autor

**Tomás Millán**: publicista y desarrollador frontend, fundador de [TML Studio](https://tmlstudio.online).

[LinkedIn](https://www.linkedin.com/in/tomasmillanlanhozo/) · [GitHub](https://github.com/tomasmillan)