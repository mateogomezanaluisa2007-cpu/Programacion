print("CONTROL DE MANTENIMIENTO DE MONTACARGAS")
mantenimiento = int(input("¿Ha realizado mantenimiento? 1=SI / 0=NO: "))
print("Equipo: Montacargas Helli")
print("Año: 2018")
print("Capacidad: 6 toneladas")
print("Combustible: Diesel")
print("Uso diario: 2 horas")
if mantenimiento == 1:
    actual = float(input("Ingrese el horometro actual: "))
    ultimo = float(input("Ingrese el ultimo horometro: "))
    intervalo = float(input("Ingrese el intervalo de mantenimiento: "))
    horas_usadas = actual - ultimo
    horas_restantes = intervalo - horas_usadas
    dias_restantes = horas_restantes / 2
    print("Horas utilizadas:", horas_usadas)
    print("Horas restantes:", horas_restantes)
    print("Dias restantes:", dias_restantes)
    if horas_restantes <= 0:
        print("MANTENIMIENTO VENCIDO")
        print("Contactar al tecnico inmediatamente")
    else:
        if dias_restantes <= 5:
            print("MANTENIMIENTO PROXIMO")
            print("Programar visita proxima")
        else:
            print("FUNCIONAMIENTO NORMAL")
            print("Continuar monitoreo del equipo")
else:
    if mantenimiento == 0:
        print("No existe historial de mantenimiento")
        print("Solicitar inspeccion tecnica inicial")
    else:
        print("Registro no valido")