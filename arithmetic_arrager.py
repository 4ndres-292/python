def arithmetic_arranger(problemas, mostrar_resultados=False):
    if len(problemas) > 5:
        return "Error: Too many problems."

    lista_linea_superior = []
    lista_linea_inferior = []
    lista_linea_guiones = []
    lista_linea_resultados = []

    for problema_actual in problemas:
        partes_problema = problema_actual.split()
        if len(partes_problema) != 3:
            return "Error: Formato incorrecto."

        primer_numero, operador_aritmetico, segundo_numero = partes_problema

        if operador_aritmetico not in ["+", "-"]:
            return "Error: Operator must be '+' or '-'."
        if not primer_numero.isdigit() or not segundo_numero.isdigit():
            return "Error: Numbers must only contain digits."
        if len(primer_numero) > 4 or len(segundo_numero) > 4:
            return "Error: Numbers cannot be more than four digits."

        ancho_problema = max(len(primer_numero), len(segundo_numero)) + 2
        lista_linea_superior.append(primer_numero.rjust(ancho_problema))
        lista_linea_inferior.append(operador_aritmetico + segundo_numero.rjust(ancho_problema - 1))
        lista_linea_guiones.append("-" * ancho_problema)

        if mostrar_resultados:
            if operador_aritmetico == "+":
                resultado_operacion = str(int(primer_numero) + int(segundo_numero))
            else:
                resultado_operacion = str(int(primer_numero) - int(segundo_numero))
            lista_linea_resultados.append(resultado_operacion.rjust(ancho_problema))

    linea_superior = "    ".join(lista_linea_superior)
    linea_inferior = "    ".join(lista_linea_inferior)
    linea_guiones = "    ".join(lista_linea_guiones)

    if mostrar_resultados:
        linea_resultados = "    ".join(lista_linea_resultados)
        return linea_superior + "\n" + linea_inferior + "\n" + linea_guiones + "\n" + linea_resultados
    else:
        return linea_superior + "\n" + linea_inferior + "\n" + linea_guiones


print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]))
print()
print(arithmetic_arranger(["32 + 8", "1 - 3801", "9999 + 9999", "523 - 49"], True))
