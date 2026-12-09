import csv
import glob
import statistics
import time
from multiprocessing import Pool

from reader import read_file
from sa import simulated_annealing as sa

SEEDS = 5   # shortcut: makale için 30 seed gerekir, delta evaluation gelince artır

# Bilinen en iyi değerler (literatür). Set 2'nin hepsinin çözümü var -> 0.
# Set 1: CSPLib sonuçlar sayfası. Gagné: Gravel, Gagné & Price (2005), Tablo 7.
BILINEN = {"4/72": 0, "6/76": 6, "10/93": 3, "16/81": 0, "19/71": 2,
           "21/90": 2, "36/92": 2, "41/66": 0, "26/82": 0}
gagne = {200: [0, 2, 4, 7, 6, 6, 0, 8, 10, 19],
         300: [0, 12, 13, 7, 29, 2, 0, 8, 7, 21],
         400: [1, 16, 9, 19, 0, 0, 4, 4, 5, 0]}
for n, degerler in gagne.items():
    for i, v in enumerate(degerler, 1):
        BILINEN[f"pb_{n}_{i:02d}.txt"] = v


def calistir(is_):
    isim, seed, p, q, cars = is_
    t = time.time()
    _, c = sa(cars, p, q, seed=seed)
    return isim, seed, c, time.time() - t


if __name__ == "__main__":
    probs = read_file("data/data.txt")
    for f in sorted(glob.glob("data/gagne/ProblemDataSet200to400/*.txt")):
        probs.update(read_file(f))

    isler = [(ad, s, p, q, cars) for ad, (p, q, cars) in probs.items() for s in range(SEEDS)]
    with Pool() as pool:
        sonuclar = pool.map(calistir, isler)

    with open("results_runs.csv", "w", newline="") as f:     # her çalıştırma ayrı satır
        w = csv.writer(f)
        w.writerow(["problem", "seed", "cost", "sure_sn"])
        w.writerows(sonuclar)

    with open("results_summary.csv", "w", newline="") as f:  # problem başına özet
        w = csv.writer(f)
        w.writerow(["problem", "arac", "bilinen", "en_iyi", "ortalama", "std", "sifir_orani", "ort_sure_sn"])
        for ad, (p, q, cars) in probs.items():
            cs = [c for a, _, c, _ in sonuclar if a == ad]
            ts = [t for a, _, _, t in sonuclar if a == ad]
            bilinen = BILINEN.get(ad, 0)
            w.writerow([ad, len(cars), bilinen, min(cs), round(statistics.mean(cs), 2),
                        round(statistics.stdev(cs), 2), f"{cs.count(0)}/{len(cs)}",
                        round(statistics.mean(ts), 1)])
            print(f"{ad:15} bilinen={bilinen:3}  en_iyi={min(cs):3}  ort={statistics.mean(cs):6.1f}")
