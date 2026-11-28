with open("pokemons.txt", "w", encoding="UTF-8") as f:
    f.write("Pikachu\n")
    f.write("Pitchu\n")

with open("pokemons.txt", "r", encoding="UTF-8") as f:
    for ligne in f:
        print(ligne, end="")
