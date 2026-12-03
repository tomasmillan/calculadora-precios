from typing import Literal

import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from calculos import calcular

load_dotenv()
client = anthropic.Anthropic(timeout=30, max_retries=1)

app = FastAPI(title="Calculadora de precios")



class DatosProducto(BaseModel):
    producto: str = Field(..., min_length=2, max_length=100)
    costo_dropi: float = Field(..., gt=0)
    envio: float = Field(0, ge=0)
    publicidad: float = Field(0, ge=0)
    fulfillment: float = Field(0, ge=0)
    comision_tn: float = Field(2, ge=0, lt=100)
    comision_mp: float = Field(7, ge=0, lt=100)
    margen: float = Field(..., gt=0, lt=100)
    tipo_margen: Literal["costo", "precio"] = "precio"


class DatosOpinion(BaseModel):
    producto: str = Field(..., min_length=2, max_length=100)
    precio: float = Field(..., gt=0)
    margen_real: float


@app.get("/")
def pagina():
    return FileResponse("index.html")


@app.get("/style.css")
def estilos():
    return FileResponse("style.css")


@app.get("/script.js")
def script():
    return FileResponse("script.js")


@app.post("/calcular")
def calcular_precio(datos: DatosProducto):
    comision_tn = datos.comision_tn / 100
    comision_mp = datos.comision_mp / 100
    margen = datos.margen / 100

    if datos.tipo_margen == "precio" and comision_tn + comision_mp + margen >= 1:
        raise HTTPException(status_code=400, detail="El margen más las comisiones tienen que sumar menos de 100%")

    resultado = calcular(
        costo_dropi=datos.costo_dropi,
        envio=datos.envio,
        publicidad=datos.publicidad,
        fulfillment=datos.fulfillment,
        comision_tn=comision_tn,
        comision_mp=comision_mp,
        margen=margen,
        tipo_margen=datos.tipo_margen,
    )
    resultado["producto"] = datos.producto
    return resultado


@app.post("/opinion")
def opinar_precio(datos: DatosOpinion):
    prompt =     f"""Sos un experto en e-commerce y dropshipping en Argentina.
Producto: "{datos.producto}"
Precio de venta: ${datos.precio:,.0f} pesos argentinos
Margen sobre el precio: {datos.margen_real:.1f}%

Respondé SOLO con 3 viñetas cortas (máximo 15 palabras cada una), una por línea, empezando con "- ":
- Si el precio es competitivo o no
- En qué rango de precio suele venderse algo así
- Una recomendación concreta

Sin introducción, sin títulos y sin texto extra. Es una estimación general, sin precios en tiempo real."""

    try:
        response = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        texto = "".join(b.text for b in response.content if b.type == "text").strip()
        if not texto:
            raise HTTPException(status_code=502, detail="La IA no llegó a responder, probá de nuevo")
        return {"opinion": texto}

    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=f"Error de la API de Claude: {e}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{type(e).__name__}: {e}")
