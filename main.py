# Importa la función iniciar_sesion desde el archivo login.py
from login import Iniciar_sesion

# Importa los menús desde el archivo biblioteca.py
from biblioteca import menu_administrador, menu_usuario

# Ejecuta el login y guarda el rol del usuario
rol = Iniciar_sesion()

# Verifica si el rol es administrador
if rol == "administrador":

    # Muestra el menú con todas las opciones
    menu_administrador()

# Verifica si el rol es usuario normal
elif rol == "usuario":

    # Muestra el menú limitado del usuario normal
    menu_usuario()

# Si el rol no coincide con ninguno de los anteriores
else:

    # Muestra mensaje de error
    print("❌ Rol no reconocido.")