# Agregar un libro a la biblioteca.
# Mostrar la lista de libros en la biblioteca.
# Prestar un libro a un miembro.
# Devolver un libro prestado.
# Mostrar la lista de libros prestados.
# Salir del programa.

libros = {"Habitos Atomicos": "William Cruz", "Las 48 leyes del poder": "Robin hood"}
miembros = {'William': {'Apellido': 'Cruz', 'Id': '1212'}}
librosPrestados = {}

def mostrar_menu():
    print("")

    print("1. Para registrar libros")
    print("2. Para hacerse miembro de la biblioteca")
    print("3. Para listar todos los libros de la biblioteca y miembros")
    print("4. Para tomar prestado un libro")
    print("5. Para devolver un libro")
    print("6. Para mostrar los libros que han sido prestado")
    print("7. salir")
    print("")

def mostrar_opciones(opcion):

    print("")

    if opcion == 1:
        print("Usted accedio al registro de libros\n")
    elif opcion == 2:
        print("Usted acaba de acceder para hacerse miembro en la biblioteca\n")
    elif opcion == 3:
        print("Usted acaba de acceder a la lista de los libros y los miembros\n")
    elif opcion == 4:
        print("Usted acaba de acceder al area para tomar prestado un libro\n")
    elif opcion == 5:
        print("Usted acaba de acceder al area para devolver un libro prestado\n")
    elif opcion == 6:
        print("Usted acaba de acceder para mostrar la lista de los libros prestado\n")
    elif opcion == 7:
        print("Usted acaba de salir del sistema...\n")
    else:
        print("Opcion incorrecta...\n")
    return opcion 

def agregar_libro():
    cantidad = int(input("Cuantos libros desea registrar: "))

    for add in range(1, cantidad + 1):

        titulo = input(f"Cual es el nombre del libro #{add}: ")
        autor = input(f"Cual es el nombre del autor #{add}: ")
        libros[titulo] = autor

def listar_libros():
    
    if not libros:
        print("No hay libros registrados")

    for titulo, autor in libros.items():
        print(f"El libro '{titulo}' y su autor '{autor}' \n")

    for nombre, apellido in miembros.items():
        print(f"Los miembros suscrito a la biblioteca son: {nombre} {apellido}")

    print(miembros)

def registrar_miembro():

    nombre = input("Digite su nombre: ")
    apellido = input("Digite su apellido: ")
    id = input("Digite su id: ")
    miembros[nombre] = {"Apellido": apellido, "Id": id}


def prestar_libro():

    if not libros:
        print("No hay libros para prestar...")

    buscar = input("Cual libro desea adquirir prestado: ")

    if buscar not in libros:
        print("El libro no existe o no esta disponible")
        return
    
    nombre = input("Digite el nombre de su membresia: ")

    if nombre not in miembros:
        print(f"Senior {nombre}, usted no es miembro de la biblioteca...")
        pregunta = input("¿Desea registrarse? Digite 'si' para adquirir membresía y 'no' si no quiere registrarse: ").lower()

        if pregunta == "si":
            registrar_miembro()
            print("Usted se registró correctamente.")
        else:
            print("No se puede adquirir prestado un libro si no es miembro de la biblioteca...")
            return

    autor = libros.pop(buscar)

    librosPrestados[buscar] = {"Autor": autor, "miembros": nombre}

    print(f"El libro {buscar}, del autor {autor}, ha sido prestado al miembro {nombre}")

def devolver_libro():

    nombre = input("Digite el libro a devolver: ")

    if nombre not in librosPrestados:
        print("El libro no ha sido prestado")
        return
    
    

while True:
    mostrar_menu()

    opcion = int(input("Eliga una opcion del menu: "))
    opcion = mostrar_opciones(opcion)

    if opcion == 1:

        agregar_libro()
    
    elif opcion == 2:

        registrar_miembro()

    elif opcion == 3:
        
        listar_libros()
    
    elif opcion == 4:

        prestar_libro()
    
    elif opcion == 5:

       print(librosPrestados)

    # elif opcion == 8:
    #     break
    else:
        print("Opcion fuera del rango...")

    

     # print(f"Senior {nombre}, usted no es miembro de la biblioteca...")
                # pregunta = input("Usted desea registrarse: digite 'si' para adquirir membresia y 'no' si no quiere registrarse: ").lower()

                # if pregunta == "si":
                #     registrar_miembro()
                #     print(f"Usted se registro correctamente")
                # elif pregunta == "no":
                #     print("No se puede adquirir prestado un libro si no es miembro de la biblioteca...")
                #     return