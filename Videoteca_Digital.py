# Matriz de peliculas
videoteca = [
    ["Inception", 2010, 9, "Ciencia Ficcion"],
    ["Avatar", 2009, 8, "Accion"],
    ["Interstellar", 2014, 10, "Ciencia Ficcion"],
    ["Titanic", 1997, 8, "Drama"],
    ["Joker", 2019, 9, "Drama"],
    ["Encanto", 2021, 8, "Animacion"],
    ["The Batman", 2022, 9, "Accion"],
    ["Coco", 2017, 9, "Animacion"],
    ["Frozen", 2013, 8, "Animacion"],
    ["Avengers Endgame", 2019, 10, "Accion"]
]

# Mostrar peliculas
print("VIDEOTECA DIGITAL\n")

for pelicula in videoteca:
    print("Titulo:", pelicula[0])
    print("Año:", pelicula[1])
    print("Calificacion:", pelicula[2])
    print("Genero:", pelicula[3])
    print("------------------------")
    
# Funcion para contar peliculas
def contar_titulos(matriz, calificacion_minima, año_limite):
    contador = 0
    for pelicula in matriz:
        if pelicula[2] >= calificacion_minima and pelicula[1] >= año_limite:
            contador = contador + 1
    return contador
    
# Condiciones
calificacion_minima = 8
año_limite = 2015

print("\nCondiciones de busqueda:")
print("Calificacion minima:", calificacion_minima)
print("Año limite:", año_limite)    

# Resultado final
resultado = contar_titulos(videoteca, calificacion_minima, año_limite)
print("\nCantidad de titulos que cumplen los criterios:", resultado)
