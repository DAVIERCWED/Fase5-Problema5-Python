# Fase 5 - Evaluación Final POA
# Problema 5: Clasificación de la jornada laboral
# Estudiante: David Santiago Espitia Medina

# Función que calcula las horas y clasifica la jornada
def clasificar_jornada(recurso):
    total = sum(recurso[1:])
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion


def main():
    recursos = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    print("REGISTRO DE HORAS SEMANALES")

    # Ingresar los datos de cuatro trabajadores
    for i in range(4):
        print(f"\nTrabajador {i + 1}")
        nombre = input("Ingrese el nombre: ").strip()
        while not nombre:
            nombre = input("Ingrese un nombre válido: ").strip()
        recurso = [nombre]

        for dia in dias:
            while True:
                try:
                    horas = float(input(f"Horas del {dia}: ").replace(",", "."))
                    if 0 <= horas <= 24:
                        recurso.append(horas)
                        break
                    print("Error: ingrese un valor entre 0 y 24.")
                except ValueError:
                    print("Error: ingrese un número válido.")

        recursos.append(recurso)

    # Mostrar el informe final
    print("\nINFORME DE HORAS SEMANALES")
    print("-" * 62)
    print(f"{'Nombre':<25}{'Total horas':<15}{'Clasificación'}")
    print("-" * 62)

    for recurso in recursos:
        total, clasificacion = clasificar_jornada(recurso)
        print(f"{recurso[0]:<25}{total:<15.2f}{clasificacion}")

    print("-" * 62)


if __name__ == "__main__":
    main()
