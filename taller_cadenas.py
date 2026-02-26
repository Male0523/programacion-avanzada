while True:
    print("\n1. Registrar categoría")
    print("2. Limpiar reseña")
    print("3. Validar código")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Escribe el nombre de la categoría: ")

        if len(nombre) >= 5 and len(nombre) <= 12:
            nombre = nombre.upper()
            print("Categoría registrada:", nombre)
        else:
            print("El nombre no es válido.")

    elif opcion == "2":
        opinion = input("Escribe tu reseña: ")

        opinion = opinion.strip()
        opinion = opinion.lower()
        veces = opinion.count("recomiendo")

        print("Reseña limpia:", opinion)
        print("La palabra 'recomiendo' aparece", veces, "veces.")

    elif opcion == "3":
        codigo = input("Escribe el código: ")

        if not codigo.startswith("LIB-"):
            if "-" in codigo:
                codigo = codigo.split("-", 1)[1]
            codigo = "LIB-" + codigo

        parte = codigo[4:]

        if len(parte) == 10 or len(parte) == 13:
            print("Código válido:", codigo)
        else:
            print("Código no válido.")

    elif opcion == "4":
        print("Programa terminado.")
        break

    else:
        print("Opción incorrecta.")