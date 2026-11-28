import numpy as np

notes = np.array([14, 18, 12, 16, 9])
print("Notes originales :", notes)   # (sur 20)
print("Notes sur 100    :", notes * 5)
print("Moyenne          :", notes.mean())
print("Note max         :", notes.max())
print("Note min         :", notes.min())
