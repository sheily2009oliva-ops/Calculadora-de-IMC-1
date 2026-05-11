def calcular_imc(peso, altura):
    """Calcula el Índice de Masa Corporal y devuelve el valor redondeado."""
    return round(peso / (altura ** 2), 2)

def obtener_estado(imc):
    """Devuelve el estado nutricional según el resultado del IMC."""
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 25:
        return "Peso normal (Saludable)"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

print("--- CALCULADORA DE IMC ---")
try:
    p = float(input("Ingresa tu peso en kg (ej. 70): "))
    a = float(input("Ingresa tu altura en metros (ej. 1.75): "))

    resultado = calcular_imc(p, a)
    estado = obtener_estado(resultado)

    print("-" * 25)
    print(f"Tu IMC es: {resultado}")
    print(f"Estado: {estado}")
    print("-" * 25)

except ValueError:
    print("Error: Por favor ingresa solo números (usa el punto para decimales).")