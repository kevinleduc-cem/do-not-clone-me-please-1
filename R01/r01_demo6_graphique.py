import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [50, 25, 75, 25, 60]
plt.plot(x, y, color="green", label="Ma courbe")
plt.xlabel("Mes X")
plt.ylabel("Mes Y")
plt.title("Mon graphique")
plt.legend()
plt.show()
