from procesamiento_nlp import seleccionar_archivo, limpiar_frase, contar_vocales, vocales_por_palabra, contar_palabras, agrupar_por_longitud
from conteo_base import promedio_sin_extremos, es_primo, suma_digitos, interseccion, eliminar_duplicados, segundo_mayor, aplanar
from cambio_texto import invertir, filtrar_por_valor, sumar_valores

while True: #le pedimos a la ia que nos ayudara a checar si funcionaba nuestro codigo ya con los cambios 
    ruta = seleccionar_archivo(titulo="Elegir documento", tipos_archivo=[("Archivos de texto", "*.txt")])
    if ruta is None or not ruta.endswith(".txt"):
        print("Archivo no permitido: elige un archivo .txt valido.")
    else:
        with open(ruta, "r", encoding="utf-8") as file:
            texto = file.read()
        if texto.strip() == "":
            print("Archivo no permitido: el archivo esta vacio.")
        else:
            break

limpia = limpiar_frase(texto)
print(limpia, contar_vocales(texto), vocales_por_palabra(texto), contar_palabras(limpia), agrupar_por_longitud(limpia.split()))
print(promedio_sin_extremos([1, 2, 3, 4, 100]), es_primo(7), suma_digitos(1234), interseccion([1, 2, 2, 3, 4], [2, 4, 5]))
print(eliminar_duplicados([1, 2, 2, 3, 1]), segundo_mayor([10, 5, 20, 20]), aplanar([[1, 2], [3], [4, 5, 6]]), invertir({"a": 1, "b": 2, "c": 1}), filtrar_por_valor({"a": 3, "b": 8, "c": 5}, 5), sumar_valores({"a": 10, "b": 20, "c": 5}))