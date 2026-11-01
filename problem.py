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
    cars = []
    for _ in range(n):
        car = []
        for isim, p, q in OPTIONS:
            olasilik = ZORLUK[level] * p / q
            if rng.random() < olasilik:
                car.append(1)   # bu araçta opsiyon var
            else:
                car.append(0)   # yok
        cars.append(car)
    return cars


def violations(sequence, cars):
    """Bir sıralamanın kalitesini ölçer (amaç: bu değeri minimize etmek).

    sequence: araç indekslerinin permütasyonu, yani üretim sırası.
    Her opsiyon için q uzunluğundaki pencere hat boyunca birer adım kaydırılır.
    Penceredeki araçların p'den fazlası o opsiyonu taşıyorsa 1 ihlal sayılır.
    Sonuç 0 ise sıralama tüm kısıtlara uyuyor demektir.
    """
    ihlal = 0
    n = len(sequence)
    for j, (isim, p, q) in enumerate(OPTIONS):
        for baslangic in range(n - q + 1):
            # penceredeki araçlardan kaçı j. opsiyonu taşıyor?
            sayac = 0
            for i in range(baslangic, baslangic + q):
                arac = sequence[i]
                sayac += cars[arac][j]
            if sayac > p:
                ihlal += 1
    return ihlal


if __name__ == "__main__":

    DENEME = 30
    rng = random.Random(123)
    print(f"{'seviye':8} | araç | {'ortalama':>8} | {'en iyi':>6} | {'en kötü':>7}")
    for level in ZORLUK:
        cars = make_cars(100, level)
        sonuclar = []
        for _ in range(DENEME):
            seq = list(range(len(cars)))
            rng.shuffle(seq)
            sonuclar.append(violations(seq, cars))
        ort = sum(sonuclar) / DENEME
        print(f"{level:8} | {len(cars):4} | {ort:8.1f} | {min(sonuclar):6} | {max(sonuclar):7}")
