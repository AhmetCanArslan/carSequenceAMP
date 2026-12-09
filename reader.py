def parse(nums):
    n_cars, n_opt, n_cls = nums[0], nums[1], nums[2]
    p = nums[3 : 3 + n_opt]
    q = nums[3 + n_opt : 3 + 2 * n_opt]
    cars = []
    k = 3 + 2 * n_opt                      # sınıf satırlarının başladığı yer
    for _ in range(n_cls):
        adet = nums[k + 1]
        bayraklar = nums[k + 2 : k + 2 + n_opt]
        cars += [bayraklar] * adet         # aynı sınıftan 'adet' tane araç
        k += 2 + n_opt
    assert len(cars) == n_cars, "sınıf adetlerinin toplamı araç sayısını tutmuyor"
    return p, q, cars


def read_file(path):

    bloklar = {}
    isim = path.split("/")[-1]
    for satir in open(path):
        if satir.lstrip("# ").startswith("Problem"):   # '#Problem 26/82' de var
            isim = satir.lstrip("# ").split()[1]   # '# Problem 60-01' -> '60-01'
            bloklar[isim] = []
            continue
        try:
            sayilar = [int(x) for x in satir.split()]
        except ValueError:
            continue                           # açıklama/yorum satırı, atla
        if sayilar:
            bloklar.setdefault(isim, []).extend(sayilar)
    return {ad: parse(nums) for ad, nums in bloklar.items() if nums}


if __name__ == "__main__":
    import glob

    probs = read_file("data/data.txt")
    for f in sorted(glob.glob("data/gagne/ProblemDataSet200to400/*.txt")):
        probs.update(read_file(f))
    print("okunan problem sayısı:", len(probs))      # 109 bekleniyor
    p, q, cars = probs["4/72"]
    print("4/72 ->", len(cars), "araç, p =", p, "q =", q, "ilk araç:", cars[0])
