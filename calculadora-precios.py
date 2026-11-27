costo_dropi = 15900
envio = 16000
publicidad = 10000
comision_tn = 0.02
comision_mp = 0.07
margen_sobre_costo = 0.50
margen_sobre_precio = 0.20


def costos_por_venta(costo_dropi, envio, publicidad):
    return costo_dropi + envio + publicidad


def total_comisiones(comision_tn, comision_mp):
    return comision_tn + comision_mp


def ganancia_deseada(costo_dropi, margen):
    return costo_dropi * margen


def precio_por_margen_sobre_costo(costos, ganancia, comisiones):
    return (costos + ganancia) / (1 - comisiones)


def precio_por_margen_sobre_precio(costos, comisiones, margen):
    return costos / (1 - comisiones - margen)


def ganancia_real(precio, costos, comisiones):
    return precio - precio * comisiones - costos


def margen_real(ganancia, precio):
    return ganancia / precio * 100


costos = costos_por_venta(costo_dropi, envio, publicidad)
comisiones = total_comisiones(comision_tn, comision_mp)

print("Costos por venta:", costos)
print(f"Comisiones: {comisiones * 100:.0f}%")

print("\n--- Opción 1: ganar un % del costo de Dropi ---")
ganancia = ganancia_deseada(costo_dropi, margen_sobre_costo)
precio_1 = precio_por_margen_sobre_costo(costos, ganancia, comisiones)
ganancia_1 = ganancia_real(precio_1, costos, comisiones)
print("Precio de venta:", round(precio_1, 2))
print("Ganancia real:", round(ganancia_1, 2))
print(f"Margen real: {margen_real(ganancia_1, precio_1):.2f}%")

print("\n--- Opción 2: quedarme con un % del precio de venta ---")
precio_2 = precio_por_margen_sobre_precio(costos, comisiones, margen_sobre_precio)
ganancia_2 = ganancia_real(precio_2, costos, comisiones)
print("Precio de venta:", round(precio_2, 2))
print("Ganancia real:", round(ganancia_2, 2))
print(f"Margen real: {margen_real(ganancia_2, precio_2):.2f}%")