def costos_por_venta(costo_dropi, envio, publicidad, fulfillment):
    return costo_dropi + envio + publicidad + fulfillment


def total_comisiones(comision_tn, comision_mp):
    return comision_tn + comision_mp


def precio_por_margen_sobre_costo(costos, costo_dropi, comisiones, margen):
    ganancia = costo_dropi * margen
    return (costos + ganancia) / (1 - comisiones)


def precio_por_margen_sobre_precio(costos, comisiones, margen):
    return costos / (1 - comisiones - margen)


def ganancia_real(precio, costos, comisiones):
    return precio - precio * comisiones - costos


def margen_real(ganancia, precio):
    return ganancia / precio * 100


def calcular(costo_dropi, envio, publicidad, fulfillment, comision_tn, comision_mp, margen, tipo_margen):
    costos = costos_por_venta(costo_dropi, envio, publicidad, fulfillment)
    comisiones = total_comisiones(comision_tn, comision_mp)

    if tipo_margen == "costo":
        precio = precio_por_margen_sobre_costo(costos, costo_dropi, comisiones, margen)
    else:
        precio = precio_por_margen_sobre_precio(costos, comisiones, margen)

    ganancia = ganancia_real(precio, costos, comisiones)

    return {
        "precio": round(precio, 2),
        "costos": round(costos, 2),
        "comisiones": round(precio * comisiones, 2),
        "ganancia": round(ganancia, 2),
        "margen_real": round(margen_real(ganancia, precio), 2),
    }
