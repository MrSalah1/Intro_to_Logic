from itertools import product

people = ["Omar", "Salma", "Youssef", "Laila", "Nour"]

def solve():
    models = []
    for knights in product([True, False], repeat=5):
        K = dict(zip(people, knights))
        for eater in people:
            A = {p: p == eater for p in people}
            if K[eater]:
                continue
            statements = {
                "Omar":    A["Salma"] or A["Omar"],
                "Salma":   not A["Nour"],
                "Youssef": K["Omar"],
                "Laila":   A["Laila"] or K["Salma"],
                "Nour":    not (K["Youssef"] and K["Laila"]),
            }

            if all(K[p] == statements[p] for p in people):
                models.append((eater, K))
    return models

for eater, K in solve():
    print("Ate the cake:", eater)
    print("Omar truthful?", K["Omar"])
    print("Laila a Knight?", K["Laila"])
    print("Knaves:", [p for p in people if not K[p]])