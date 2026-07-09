def leer_opcion():
    try:
        opc = int(input("ingresar opcion"))
        if opc >= 1 and opc <= 6:
            return opc
        print("debeseleccionar una opcionvalida")
        return 0 
    except ValueError:
        print("debe seleccionar una opcion valida")
        return 0

def buscar_codigo(codigoa, cartelera):
    for k in cartelera:
        if k.lower() == codigo.lower():
            return True 
        return False
def buscar_codigo(codigo, cartelera):
    for k in cartlera:
        if k.lower() == codigo.lower():
            return True
        return False
def cupos_genero(genero, peliculas, cartelera):
    total_cupos = 0
    for cod in peliculas:
        genero_pelicula = peliculas[cod][1]
        if genero_pelicula.lower() == genero.lower():
            total_cupos = total_cupos + cartelera[cod][1]
            print("el total de cupos desiponibles es:", total_cipos)
def busqueda_precio(p_min, p_max, peliculas, cartelera):
    encotrada = []
    for cod in cartelera:
        precio = cartelera[cod][0]
        cupos = cartelera[cod][1]
        if precio >= p_min and precio <= p_max and cupos > 0:
            titulo = peliculas [cod][0]
            encontradas.append(titulo + "__" + cod)
    if len (encontradas) == 0:
        print("no hay peliculas en ese rango de precios.")
    else:
        encontradas.sort()
        print("las peliculas encontradas son:", encontradas)
def actualizar_precio(codigo, nuvo_precio, cartelera ):
    for k in cartelera:
        if l.lower()== codigo.lower():
            cartelera[k][0] = nuevo_precio
            return True
    return False
def agrega_peicula(codigo, titulo , genero, duracion, clasificacion, idioma, es_3d, precio, cupo, pelicula, cartelera):
    peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d]
    cartelera[codigo] = [precio, cupos]
def eliminar_pelicula(codigo, pelicula, cartelera):
    clave_encontrada = ""
    for k in cartelera:
        if k.lower() == codigo.lower():
            clave_encontrada = k
            break
    if clave_encontrada != "":
        pelicila.pop(clave_encontrada)
        cartelera.pop(clave_encontrada)
        return False
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
while True:
    print ("\n========== MENÚ PRINCIPAL ==========")
    print ("1. Cupos por género")
    print ("2. Búsqueda de películas por rango de precio")
    print ("3. Actualizar precio de película")
    print ("4. Agregar película")
    print ("5. Eliminar película")
    print ("6. Salir")
    print ("=====================================")

    opc = leer_opcion()
    if opc == 1:
        gen = input("ingrese genero a consultar:")
        cupos_genero(gen, peliculas, cartelera)

    elif opc == 2:
        while True:
            try:
                p_min = int(input("ingrese precio minimo:"))
                p_max = int(input("ingrese precio maximo"))
                break
            except ValueError:
                print("debe ingresar valores entero")
    elif opc == 3:
        while True:
            cod = input("ingrese codigo de pelicula:")
            try:
                numero_p = int(input("ingrese nuevo precio"))
                if nuevo_p > 0:
                    if actualizar_precio(cod, nuevo_p, cartelera):
                        print("precio actualizado")
                    else:
                        print("el codigo no existe")
                else:
                    print("debe ingresar un valor entero positivo")
            except ValueError:
                print("debe ingresar un valr entero positivo")
            resp = input("desea actualizar otro precio (s/n):")
            if resp.lower() == "n":
                break
    elif opc == 4:
        cof = input("ingrese codigo de pelicula:")
        tit = input("ingrece titulo:")
        gen = input("ingrece genero")
        dur = input("ingrece duracion")
        cla = input("ingrese clasificacion")
        idi = input("ingrese idioma")
        v_3d = input("es 3d (s/n)")
        pre = input("ingrese precio")
        cup = input("ingrece cupo")

        if not valida_codigo(cod, cartelera):
            print("el codigo no es valido o ya existe")
        elif not valida_titulo(tit):
            print("el titulo no puede estar vacio")
        elif not validar_genero:
            print("el genero no puede estar vacio")
        elif not validar_duracion:
            print("la duracion deve ser un entero mayor a cero")
        elif not validar_clasificacion:
            print("la clasificacion")
        elif not validar_idioma:
            print("el idioma")
        elif not validar_3D:
            print("si o no")
        elif not validar_precio:
            print("el precio deve ser un entero mayor a cero")
        elif not validar_cupo:
            print("el cupo deve ser un entero mayor a cero")

        else: bool_3d = False
        if v_3d.lower() == "s":
            bool_3d = True
        
        agregar_pelicula(cod, tit, gen, dur_int, cla, idi, bool_3d, pre_int, cup_int, pelicula, cartelera)
        print("pelucula agregada")
    

        eliminar_pelicula 
       
    elif opc == 5:
     cod_eliminar = input("ingrese codigo de la pelicula")
    if eliminar_pelicula(cod_eliminar, pelicula,):
        print("ELIM")

    elif opc == 6:
        print("finalizar programa ")
        break
