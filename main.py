#----------------Examen de Entrenador Pokémon (1ª Generación)

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n=== GENERACION POKÉMON? DEMUÉSTRALO ===")
    print("1 - Empezar el test")
    print("2 - Hall de la Fama")
    print("3 - Salir del Centro Pokémon")


def cargar_preguntas():
    """Preguntas // Opciones // Respuesta correcta"""
    preguntas = [
        {
            "pregunta": "¿Cuál es el nombre del pueblo de origen de Ash?",
            "opciones": ["A. Ketchum", "B. Paleta", "C. Medina del Campo", "D. Ash nunca ha existido"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál es el Pokémon inicial mas infravalorado de Kanto?",
            "opciones": ["A. Bulbasaur", "B. Charmander", "C. Squirtle", "D. Pikachu"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué tipo es súper efectivo contra tipo Agua?",
            "opciones": ["A. Sequía", "B. Fuego", "C. Eléctrico", "D. Veneno"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cuál es la evolución de Charmander?",
            "opciones": ["A. Flareon ", "B. Charizard", "C. Charmeleon", "D. Charmandermon"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cómo se llamaba el barco en el que se usa el MO Corte y que zarpa una vez subes a bordo?",
            "opciones": ["A. USS Enterprise", "B. Titanic", "C. S.S. Anne", "D. PokeFerry"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cual fósil de los que elegias en el MT.Moon pertenecía a Omanyte?",
            "opciones": ["A. Fósil ambar", "B. Fósil viejo", "C. Fósil Domo", "D. Fósil Helix"],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Qué pasa si le das una piedra lunar a un Magikarp?",
            "opciones": ["A. Evoluciona a Moongykarp", "B. Huye", "C. Evoluciona a Gyarados", "D. Nada"],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Cómo despertabamos a los dos Snorlax de lvl 50 que bloqueaban el camino?",
            "opciones": ["A. Con un pokebocata de chorizo", "B. Con el rotulador de Gigglipuff", "C. Con la Pokeflauta", "D. Con la Pokeradio"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "En el juego Rojo/Azul de GameBoy, al inicio, ¿Qué personaje te preguntaba si eras chico o chica?",
            "opciones": ["A. El profesor OAK", "B. La madre de ASH", "C. ¿Género en Pokémon Rojo/Azul? ¿Qué es eso?", "D. Lo detectaba automáticamente"],
            "respuesta_correcta": "C"
        },
    ]
    return preguntas


def mostrar_pregunta(pregunta):
    """Muestra una pregunta y sus opciones"""
    print("\n" + pregunta["pregunta"])
    for opcion in pregunta["opciones"]:
        print(opcion)


def ejecutar_test():
    """Ejecuta el test, muestra resultados y guarda puntuación"""
    preguntas = cargar_preguntas()
    aciertos = 0

    for pregunta in preguntas:
        mostrar_pregunta(pregunta)
        respuesta = input("Tu respuesta (A, B, C o D): ")

        if respuesta.upper() == pregunta["respuesta_correcta"]:
            print("✅ ¡Correcto!")
            aciertos += 1
        else:
            print("❌ Parece que acabas de salir del laboratorio del profesor OAK, la respuesta correcta era la opción: ", pregunta["respuesta_correcta"])

    total = len(preguntas)
    porcentaje = int((aciertos / total) * 100)

    print("\n=== RESULTADOS DEL TEST ===")
    print(f"Aciertos: {aciertos} de {total}")
    print(f"Porcentaje: {porcentaje}%")

    if porcentaje == 100:
        print("🎉 ¡Alto Mando! ¡Buenas viciadas te pegaste eh!")
    elif porcentaje >= 70:
        print("💪 ¡Entrenador prometedor! Vas por buen camino, pero la liga es solo para los mejores.")
    elif porcentaje >= 50:
        print("🤔 Estás a la altura de un atrapador de Zubats. Quizas alguna partida esporádica te refresque la memoria.")
    else:
        print("😓 El ataque salpicadura de Magikarp fué mas efectivo que tus respuestas. ¡Sigue intentándolo!")

    # Guardar puntuación en archivo
    nombre = input("\nEscribe tu nombre para guardar tu puntuación: ")

    with open("ranking.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre}, {porcentaje}%\n")

    print("✅ Resultado guardado en el Hall de la Fama.")


def mostrar_ranking():
    """Muestra el contenido del archivo ranking.txt"""
    print("\n=== HALL DE LA FAMA ===")

    try:
        with open("ranking.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()

        if not lineas:
            print("📭 Aún nadie se ha atrevido a grabar su puntuación.")
            return

        for linea in lineas:
            print("📌", linea.strip())

    except FileNotFoundError:
        print("📁 Aún no existe un Hall de la Fama")
    except Exception as e:
        print("⚠️ Error al leer el Hall de la Fama.", str(e))


def main():
    """Menú principal del programa"""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-3): ")

        if opcion == "1":
            ejecutar_test()
        elif opcion == "2":
            mostrar_ranking()
        elif opcion == "3":
            print("👋 ¡Gracias por visitar!\nTus preguntas estarán aquí esperándote.\n ¡Vuelve siempre que quieras!")
            break
        else:
            print(" 🤡 Venga que no es tan difícil, probemos de nuevo, esta vez dame un numero del 1 al 3.")


# Ejecuta el programa si es el archivo principal
if __name__ == "__main__":
    main()

