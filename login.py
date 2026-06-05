from conexion import obtener_conexion
def Iniciar_sesion():
    # Establece la conexión y el cursor
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("===== INICIO DE SESIÓN =====")

    while True:
        # Solicita los datos al usuario (las cadenas deben ir entre comillas)
        usuario = input("Usuario: ")
        contraseña = input("Contraseña: ")

        # Consulta SQL correcta con comillas y variables
        sql = "SELECT rol FROM usuarios WHERE usuario = %s AND contraseña = %s"

        # Guarda los valores (se recomienda tupla con coma final por seguridad)
        valores = (usuario, contraseña,)

        # Ejecuta la consulta
        cursor.execute(sql, valores)

        # Obtiene el resultado
        resultado = cursor.fetchone()

        # Verifica si el usuario existe
        if resultado:
            rol = resultado[0]
            print(f"\n✅ Bienvenido {usuario}")
            print(f"🔐 Rol: {rol}\n")

            # Cierra los elementos antes de devolver el rol
            cursor.close()
            conexion.close()

            return rol  # Sale de la función y devuelve el rol
        else:
            # Si no coincide, el bucle vuelve a empezar (no es necesario un break)
            print("\n❌ Usuario o contraseña incorrectos. Intente nuevamente.\n")
