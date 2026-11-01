import random

# Opsiyon kısıtları: (isim, p, q)
# Hat üzerindeki herhangi art arda q araçtan en fazla p tanesi bu opsiyonu taşıyabilir.
# Örnek: ("Sunroof", 1, 2) -> her 2 araçtan en fazla 1'inde sunroof olabilir.
OPTIONS = [
    ("Sunroof", 1, 2),
    ("Koltuk soğutma", 1, 3),
    ("Elektrikli bagaj", 1, 3),
    ("Güvenlik paketi", 2, 5),
    ("Ses sistemi", 3, 5),
    ("Deri koltuk", 2, 3),
    ("Navigasyon", 2, 3),
    ("Direksiyon ısıtma", 3, 4),
    ("Metalik renk", 3, 4),
    ("Koltuk ısıtma", 4, 5),
    ("LED farlar", 4, 5),
    ("Alaşım jant", 4, 5),
    ("Kaput amortisörü", 4, 5),
    ("Panoramik tavan", 1, 4),
    ("Çekme kancası", 1, 4),
    ("Head-up display", 1, 6),
    ("Park asistanı", 2, 7),
    ("Hava süspansiyon", 3, 10),
    ("Adaptif hız sabitleme", 3, 8),
    ("Isıtmalı ön cam", 3, 7),
    ("Kablosuz şarj", 5, 6),
]

# Zorluk seviyeleri. Bir araç, bir opsiyonu (ZORLUK * p / q) olasılığıyla taşır.
# Değer büyüdükçe araçlar daha çok opsiyon taşır, kısıtlar sıkışır ve problem zorlaşır.
ZORLUK = {"kolay": 0.5, "orta": 0.7, "zor": 0.85, "cok_zor": 0.95}


def make_cars(n=100, level="orta", seed=0):
    """n adet rastgele araç üretir.

    Her araç, opsiyon sayısı kadar uzunlukta bir 0/1 listesidir:
    cars[i][j] == 1 ise i. araçta j. opsiyon vardır.
    Aynı seed her seferinde aynı araçları üretir, böylece deneyler tekrarlanabilir.
    """
    rng = random.Random(seed)
    return [[1 if rng.random() < ZORLUK[level] * p / q else 0 for _, p, q in OPTIONS]
            for _ in range(n)]


def violations(sequence, cars):
    """Bir sıralamanın kalitesini ölçer (amaç: bu değeri minimize etmek).

    sequence: araç indekslerinin permütasyonu, yani üretim sırası.
    Her opsiyon için q uzunluğundaki pencere hat boyunca birer adım kaydırılır.
    Penceredeki araçların p'den fazlası o opsiyonu taşıyorsa 1 ihlal sayılır.
    Sonuç 0 ise sıralama tüm kısıtlara uyuyor demektir.
    """
    total = 0
    n = len(sequence)
    for j, (_, p, q) in enumerate(OPTIONS):
        for start in range(n - q + 1):
            if sum(cars[sequence[i]][j] for i in range(start, start + q)) > p:
                total += 1
    return total


if __name__ == "__main__":
    for level in ZORLUK:
        cars = make_cars(100, level)
        seq = list(range(len(cars)))
        random.shuffle(seq)
        print(f"{level:6} | {len(cars)} araç | rastgele sıralamanın ihlali: {violations(seq, cars)}")
