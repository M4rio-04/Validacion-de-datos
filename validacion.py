def validar_datos(nombre, edad, correo):
    print("Validando datos")  # Mensaje de depuración
    
    errores = []  # Lista para acumular errores
    
    # Validar nombre: solo letras y espacios
    if not isinstance(nombre, str):
        errores.append("El nombre debe ser una cadena de texto.")
    elif nombre.strip() == "":
        errores.append("El nombre no puede estar vacío.")
    elif not all(char.isalpha() or char.isspace() for char in nombre):
        errores.append("El nombre solo puede contener letras y espacios, sin números ni símbolos.")
    
    # Validar edad: entero positivo
    if not isinstance(edad, int):
        errores.append("La edad debe ser un número entero.")
    elif edad <= 0:
        errores.append("La edad debe ser mayor que cero.")
    
    # Validar correo: debe contener @ y terminar en .com
    if "@" not in correo or not correo.endswith(".com"):
        errores.append("El correo debe contener '@' y terminar en '.com'.")
    
    # Mostrar resultados
    if errores:
        print("Se encontraron errores en los datos ingresados:")
        for error in errores:
            print("-", error)
    else:
        print("Datos registrados correctamente.")
    
    print("Registro finalizado.")  # Mensaje que siempre aparece

def registro_interactivo():
    print("Bienvenido al sistema de registro de usuarios.")
    print("\n--- Registro de Usuario ---")
    try:
        nombre = input("Ingresa tu nombre: ")
        
        # Validación de edad: aseguramos que sea número entero
        edad_input = input("Ingresa tu edad: ")
        if not edad_input.isdigit():
            raise ValueError("La edad debe contener solo números enteros positivos.")
        edad = int(edad_input)
        
        correo = input("Ingresa tu correo: ")
        
        validar_datos(nombre, edad, correo)
    except ValueError as ve:
        print("Error de valor:", ve)
    finally:
        print("Proceso de registro concluido.")

# Ejecutar el registro interactivo
registro_interactivo()