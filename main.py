from Calle import Calle
from Alcantarilla import Alcantarilla
from Reporte import Reporte

# Listas donde se guarda todo lo que el usuario registra
calles = []
reportes = []


# ---------- Funciones de ayuda ----------
def buscar_calle(nombre):
    """Devuelve la calle con ese nombre, o None si no existe."""
    for calle in calles:
        if calle.nombre.lower() == nombre.lower():
            return calle
    return None


def buscar_alcantarilla(calle, codigo):
    """Devuelve la alcantarilla con ese codigo dentro de la calle, o None."""
    for alc in calle.alcantarillas:
        if alc.codigo.lower() == codigo.lower():
            return alc
    return None


def obtener_calle():
    """Pide el nombre de la calle. Si no existe, pide el barrio y la crea."""
    nombre = input("Nombre de la calle: ").strip()
    if nombre == "":
        print(">> El nombre no puede estar vacio.")
        return None
    calle = buscar_calle(nombre)
    if calle is None:
        barrio = input("Es una calle nueva. Barrio: ").strip()
        calle = Calle(nombre, barrio)
        calles.append(calle)
    return calle


def obtener_alcantarilla(calle):
    """Pide el codigo de la alcantarilla. Si no existe, la crea en la calle."""
    codigo = input("Codigo de la alcantarilla (ej: A-01): ").strip()
    if codigo == "":
        print(">> El codigo no puede estar vacio.")
        return None
    alc = buscar_alcantarilla(calle, codigo)
    if alc is None:
        alc = Alcantarilla(codigo, calle)
        calle.agregar_alcantarilla(alc)
    return alc


def finalizar_reportes(calle, descripcion):
    """Finaliza los reportes activos de esa calle con esa descripcion."""
    for reporte in reportes:
        if reporte.activo and reporte.calle is calle and reporte.descripcion == descripcion:
            reporte.finalizar()


# ---------- Opciones del menu ----------
def reportar_calle_inundada():
    calle = obtener_calle()
    if calle is None:
        return
    if calle.inundada:
        print(">> Esa calle ya estaba reportada como inundada.")
        return
    calle.marcar_inundada()
    reporte = Reporte(calle, "Calle inundada")
    reporte.registrar()
    reportes.append(reporte)


def reportar_alcantarilla_tapada():
    calle = obtener_calle()
    if calle is None:
        return
    alc = obtener_alcantarilla(calle)
    if alc is None:
        return
    if alc.tapada:
        print(">> Esa alcantarilla ya estaba reportada como tapada.")
        return
    alc.reportar_tapada()
    reporte = Reporte(calle, "Alcantarilla " + alc.codigo + " tapada")
    reporte.registrar()
    reportes.append(reporte)


def solucionar_calle():
    nombre = input("Nombre de la calle: ").strip()
    calle = buscar_calle(nombre)
    if calle is None:
        print(">> Esa calle no esta registrada.")
        return
    if not calle.inundada:
        print(">> Esa calle no estaba inundada.")
        return
    calle.marcar_despejada()
    finalizar_reportes(calle, "Calle inundada")


def solucionar_alcantarilla():
    nombre = input("Nombre de la calle: ").strip()
    calle = buscar_calle(nombre)
    if calle is None:
        print(">> Esa calle no esta registrada.")
        return
    codigo = input("Codigo de la alcantarilla: ").strip()
    alc = buscar_alcantarilla(calle, codigo)
    if alc is None:
        print(">> Esa alcantarilla no esta registrada en esta calle.")
        return
    if not alc.tapada:
        print(">> Esa alcantarilla no estaba tapada.")
        return
    alc.limpiar()
    finalizar_reportes(calle, "Alcantarilla " + alc.codigo + " tapada")


def ver_todo():
    if len(calles) == 0:
        print(">> Todavia no hay calles registradas.")
        return
    print("")
    print("--- ESTADO ---")
    for calle in calles:
        calle.mostrar_estado()
    print("")
    print("--- REPORTES ---")
    for reporte in reportes:
        if reporte.activo:
            estado = "ACTIVO"
        else:
            estado = "finalizado"
        print(reporte.fecha + " - " + reporte.calle.nombre + ": "
              + reporte.descripcion + " [" + estado + "]")


# ---------- Programa principal ----------
def menu():
    print("")
    print("===== REGISTRO DE INUNDACIONES =====")
    print("1. Reportar calle inundada")
    print("2. Reportar alcantarilla tapada")
    print("3. Solucionar calle inundada")
    print("4. Solucionar alcantarilla tapada")
    print("5. Ver estado y reportes")
    print("0. Salir")


opcion = ""
while opcion != "0":
    menu()
    opcion = input("Elige una opcion: ").strip()

    if opcion == "1":
        reportar_calle_inundada()
    elif opcion == "2":
        reportar_alcantarilla_tapada()
    elif opcion == "3":
        solucionar_calle()
    elif opcion == "4":
        solucionar_alcantarilla()
    elif opcion == "5":
        ver_todo()
    elif opcion == "0":
        print("Hasta luego.")
    else:
        print(">> Opcion no valida. Escribe un numero del 0 al 5.")
