import math
import random


def load(name):
    rows = [[int(x) for x in line.split()] for line in open(f"data/{name}.txt")]
    p, q = rows[1], rows[2]
    cars = []
    for row in rows[3:]:                   # sınıf no, adet, opsiyonlar
        cars += [row[2:]] * row[1]         # aynı sınıftan 'adet' tane araç
    assert len(cars) == rows[0][0], "sınıf adetlerinin toplamı araç sayısını tutmuyor"
    return p, q, cars


def cost(sequence, cars, p, q):

    violations = 0
    for option in range(len(p)):
        window = q[option]
        for start in range(len(sequence) - window + 1):

            count = 0
            for position in range(start, start + window):
                car = sequence[position]
                count += cars[car][option]
            if count > p[option]:
                violations += 1
    return violations


def perturb(sequence, rng):
    i, k = rng.sample(range(len(sequence)), 2)
    sequence[i], sequence[k] = sequence[k], sequence[i]
    return i, k


def undo(sequence, i, k):
    sequence[i], sequence[k] = sequence[k], sequence[i]


def simulated_annealing(cars, p, q, T0=10.0, T_final=0.01, alpha=0.99, L=None, seed=0):
    rng = random.Random(seed)
    n = len(cars)
    if L is None:
        L = n                                   

    current = list(range(n))
    rng.shuffle(current)
    current_cost = cost(current, cars, p, q)

    best = current[:]
    best_cost = current_cost

    temperature = T0

    while temperature > T_final:

        for _ in range(L):
            i, k = perturb(current, rng)
            new_cost = cost(current, cars, p, q)
            delta = new_cost - current_cost     # ΔC = COST(new) - COST(old)

            # metropolis kriteri
            if delta <= 0:
                accept = True
            else:
                accept = rng.random() < math.exp(-delta / temperature)   # kötü çözümü kabul etme olasılığı

            if accept:
                current_cost = new_cost
                if current_cost < best_cost:
                    best = current[:]
                    best_cost = current_cost
            else:
                undo(current, i, k)

        #soğutma
        temperature = temperature * alpha

    return best, best_cost


if __name__ == "__main__":
    # Doğruluk testi: Dincbas'ın 10 araçlık örneği, bilinen çözüm 0 ihlal vermeli
    p, q = [1, 2, 1, 2, 1], [2, 3, 3, 5, 5]
    siniflar = {0: [1, 0, 1, 1, 0], 1: [0, 0, 0, 1, 0], 2: [0, 1, 0, 0, 1],
                3: [0, 1, 0, 1, 0], 4: [1, 0, 1, 0, 0], 5: [1, 1, 0, 0, 0]}
    cars = [siniflar[s] for s in [0, 1, 5, 2, 4, 3, 3, 4, 2, 5]]
    assert cost(list(range(10)), cars, p, q) == 0
    print("10 araç: bilinen çözümün cost'u 0")


    # Gerçek problem
    p, q, cars = load("85-04")
    best, best_cost = simulated_annealing(cars, p, q, T0=10.0, T_final=0.01, alpha=0.99, L=len(cars), seed=0)
    assert cost(best, cars, p, q) == best_cost      # dönen sıra gerçekten bu cost'u veriyor mu?
    print("SA en iyi cost =", best_cost)
    print("en iyi sıra:", best)
