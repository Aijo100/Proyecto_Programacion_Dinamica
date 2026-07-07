import math

def cambio_programacion_dinamica(monedas, monto):
    dp = [math.inf] * (monto + 1)
    dp[0] = 0

    for i in range(1, monto + 1):
        for moneda in monedas:
            if moneda <= i:
                dp[i] = min(dp[i], dp[i - moneda] + 1)

    return dp[monto]


def main():
    monedas = [1, 2, 5]

    monto = int(input("Ingrese el monto: "))

    respuesta = cambio_programacion_dinamica(monedas, monto)

    if respuesta == math.inf:
        print("No existe solución.")
    else:
        print(f"Cantidad mínima de monedas: {respuesta}")


if __name__ == "__main__":
    main()