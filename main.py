from app.usuarios.gestor import (
    registrar_usuario,
    listar_usuarios,
    buscar_usuario
)

from app.config.settings import (
    APP_NAME,
    APP_VERSION,
    ADMIN_USER
)


def menu():
    print("\n====== SISTEMA USUARIOS ======")
    print(f"{APP_NAME} - v{APP_VERSION}")
    print(f"Admin: {ADMIN_USER}")
    print("\n1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Salir")


def main():

    while True:
        menu()
        opcion = input("\nSeleccione una opción: ")

        try:

            if opcion == "1":
                nombre = input("Nombre: ")
                edad = input("Edad: ")

                usuario = registrar_usuario(nombre, edad)
                print("\nUsuario registrado:")
                print(usuario)

            elif opcion == "2":
                usuarios = listar_usuarios()

                if not usuarios:
                    print("\nNo hay usuarios registrados")
                else:
                    print("\nLista de usuarios:")
                    for u in usuarios:
                        print(u)

            elif opcion == "3":
                nombre = input("Nombre a buscar: ")
                resultados = buscar_usuario(nombre)

                if resultados:
                    print("\nResultados:")
                    for r in resultados:
                        print(r)
                else:
                    print("\nUsuario no encontrado")

            elif opcion == "4":
                print("\nSaliendo del sistema...")
                break

            else:
                print("\nOpción inválida")

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()