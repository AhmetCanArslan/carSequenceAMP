# Araç Sıralama Problemi (Car Sequencing Problem)

## 1. Problem nedir?

Bir fabrikada araçlar tek bir montaj hattından art arda geçer. Her aracın farklı opsiyonları vardır: sunroof, klima, navigasyon gibi. Her opsiyonu takan bir istasyon vardır ve bu istasyonun bir hız sınırı bulunur.

Bu sınır şöyle yazılır: **q araçlık her pencerede en fazla p araç bu opsiyonu taşıyabilir.**

Örnek: sunroof için p/q = 1/2 ise, art arda gelen her 2 araçtan en fazla 1 tanesi sunroof taşıyabilir. Yani sunroof'lu iki araç yan yana gelemez.

Araçları hatta öyle bir sırayla diz ki bu kuralların hiçbiri (ya da olabildiğince azı) bozulmasın.

### Literatürdeki adı ve tarihçesi

Literatürdeki adı **Car Sequencing Problem**. CSPLib kütüphanesinde ilk problemdir: **prob001**.

**1986** Parrello, Kabat ve Wos problemi ilk kez tanımlar (Journal of Automated Reasoning).

**1988** Dincbas, Simonis ve Van Hentenryck problemi kısıt programlama ile çözer. 10 araçlık ünlü küçük örnek bu çalışmadandır.

**1997** Regin ve Puget, CP97 konferansında 100 araçlık zor örnekleri kullanır.

**1999** CSPLib kurulur, problem prob001 olarak eklenir.

**2004** Kis, problemin NP zor (strongly NP hard) olduğunu ispatlar.

**2005** Gravel, Gagné ve Price 200, 300 ve 400 araçlık daha büyük örnekler yayınlar. Aynı yıl Renault, ROADEF 2005 yarışmasında problemin gerçek fabrika versiyonunu sorar.

### En bilinen veri setleri

```
set     örnek   araç            kaynak                     bu projede
Set 1     9     100             Regin ve Puget (1997)      data/4-72.txt gibi, 9 dosya
Set 2    70     200             CSPLib, zorluk 60 ile 90   data/60-01.txt ile data/90-10.txt
Set 3    30     200, 300, 400   Gravel, Gagné, Price 2005  data/pb_200_01.txt ile data/pb_400_10.txt
```

Toplam **109 problem**.

Veriler CSPLib sayfasından indirildi , **https://www.csplib.org/Problems/prob001/data/**

Set 2'deki problemlerin hepsinin 0 ihlalli bir çözümü var. Set 1 ve Set 3 için bilinen en iyi değerler `benchmark.py` içindeki `BILINEN` sözlüğündedir.

## 2. Veriyi okumak

Her problem `data/` içinde ayrı bir dosyadır ve sadece sayılardan oluşur. Problemi dosya adıyla çağırırız: `load("4-72")`. (Literatürdeki `4/72` adı, dosya adında `/` olamadığı için `4-72` yazılır.) `data/4-72.txt` dosyasına bakalım:

```
100 5 22          <== 1. satır
1 2 1 2 1         <== 2. satır: p değerleri
2 3 3 5 5         <== 3. satır: q değerleri
0 6 1 0 0 1 0     <== sınıf satırları başlıyor
1 10 1 1 1 0 0
2 2 1 1 0 0 1
...
21 1 1 1 1 1 1
```

### 1. satır: problemin boyutu

```
100     5      22
 |      |       |
 |      |       +==> sınıf sayısı  (birbirinin aynısı araç grupları)
 |      +==========> opsiyon sayısı
 +=================> toplam araç sayısı
```

### 2. ve 3. satır: kurallar

İki satırı alt alta koyunca her opsiyonun kuralı çıkar:

```
opsiyon      1     2     3     4     5
p            1     2     1     2     1
q            2     3     3     5     5
kural       1/2   2/3   1/3   2/5   1/5
```

Okunuşu: opsiyon 2 için "art arda her 3 araçtan en fazla 2 tanesi gelebilir".

p/q oranı ne kadar küçükse o opsiyon o kadar sıkıdır. 1/5 demek, bu opsiyonlu araçları en az 4 araç aralıkla dağıtmak zorundayız demek yani bu opsiyonun maliyeti yüksek.

### Sınıf satırları

Aynı opsiyonlara sahip araçlar tek satırda bir sınıf olarak verilir:

```
  0      6     1 0 0 1 0
  |      |     | | | | |
  |      |     +=+=+=+=+==> opsiyon 1..5 var mı? (1 var, 0 yok)
  |      +================> bu sınıftan kaç araç üretilecek
  +=======================> sınıf numarası
```

Yani sınıf 0'dan 6 araç var ve her biri opsiyon 1 ile opsiyon 4'ü taşıyor.

Sınıflardaki adetlerin toplamı her zaman 1. satırdaki araç sayısına eşittir. `sa.py` içindeki `load` bunu `assert` ile kontrol eder.

### Kodda veri nasıl tutuluyor

`load` her sınıfı adedi kadar çoğaltır ve şu üçlüyü döndürür:

```
p    = [1, 2, 1, 2, 1]
q    = [2, 3, 3, 5, 5]
cars = [[1,0,0,1,0],   <== araç 0  (sınıf 0)
        [1,0,0,1,0],   <== araç 1  (sınıf 0)
        ...            6 tane sınıf 0, sonra 10 tane sınıf 1, ...
       ]
```

`cars[i][j] == 1` ise i numaralı araç j numaralı opsiyonu taşıyor.

## 3. Problemin görselleştirilmesi

Anlatımı kolay olsun diye küçük bir örnek kullanalım: Dincbas'ın (1988) 10 araçlık örneği.

**Fabrikada 5 opsiyon var.** Her birinin kuralı şöyle:

```
opsiyon   kural   anlamı
   A       1/2    yan yana 2 araçtan en fazla 1'inde olabilir
   B       2/3    yan yana 3 araçtan en fazla 2'sinde olabilir
   C       1/3    yan yana 3 araçtan en fazla 1'inde olabilir
   D       2/5    yan yana 5 araçtan en fazla 2'sinde olabilir
   E       1/5    yan yana 5 araçtan en fazla 1'inde olabilir
```

**Üretilecek 10 araç var.** Bazı araçlar birebir aynı opsiyonlara sahip. Aynı olanları bir grupta toplayıp bu gruba **sınıf** diyoruz. Böylece 10 araç yerine 6 sınıf yazmak yetiyor:

```
                        hangi opsiyonlar var?
sınıf   kaç araç      A    B    C    D    E
  0        1          ■    □    ■    ■    □     opsiyon A, C, D
  1        1          □    □    □    ■    □     sadece opsiyon D
  2        2          □    ■    □    □    ■     opsiyon B, E
  3        2          □    ■    □    ■    □     opsiyon B, D
  4        2          ■    □    ■    □    □     opsiyon A, C
  5        2          ■    ■    □    □    □     opsiyon A, B

toplam: 1 + 1 + 2 + 2 + 2 + 2 = 10 araç
```

(■ opsiyon var, □ yok.) Örneğin sınıf 2'den 2 araç üretilecek ve ikisi de opsiyon B ile opsiyon E'yi taşıyor.

Soru şu: bu 10 aracı hatta hangi sırayla dizelim ki yukarıdaki 5 kuralın hiçbiri bozulmasın?

### Hat: n tane kare

Çözüm, araçların hattaki sırasıdır. Her kare bir pozisyon, içindeki sayı oraya konan aracın sınıfıdır:

```
pozisyon   1   2   3   4   5   6   7   8   9   10
         +===+===+===+===+===+===+===+===+===+===+
sıra     | 0 | 1 | 5 | 2 | 4 | 3 | 3 | 4 | 2 | 5 |
         +===+===+===+===+===+===+===+===+===+===+
```

**Bu sıra kurallara uyuyor mu?** Kareler sadece sınıf numarasını gösteriyor. Kuralları kontrol etmek için her karedeki aracın hangi opsiyonları taşıdığını görmemiz lazım.

Bunun için her karenin altına, o sınıfın opsiyonlarını alt alta yazıyoruz. Örneğin 1. karede sınıf 0 var. Sınıf 0'ın opsiyonları ■ □ ■ ■ □ olduğu için 1. sütuna bunları yazıyoruz:

```
pozisyon            1   2   3   4   5   6   7   8   9   10
sınıf               0   1   5   2   4   3   3   4   2   5
                    |
                    v  sınıf 0'ın satırını dikey yaz
opsiyon A (1/2)     ■   □   ■   □   ■   □   □   ■   □   ■
opsiyon B (2/3)     □   □   ■   ■   □   ■   ■   □   ■   ■
opsiyon C (1/3)     ■   □   □   □   ■   □   □   ■   □   □
opsiyon D (2/5)     ■   ■   □   □   □   ■   ■   □   □   □
opsiyon E (1/5)     □   □   □   ■   □   □   □   □   ■   □
```

Bütün sütunlar dolunca tabloyu **yatay** okuyoruz. Dikkat: satırlar sınıf değil **opsiyon**. Opsiyon A satırındaki 5 tane ■, opsiyon A'yı taşıyan 5 aracın (sınıf 0'dan 1, sınıf 4'ten 2, sınıf 5'ten 2) hatta nereye düştüğünü gösteriyor. Her satır bize tek bir opsiyonun hat boyunca nerelerde olduğunu gösteriyor. Artık her kuralı kendi satırında kontrol edebiliriz.

Örneğin opsiyon A'nın kuralı 1/2, yani iki ■ yan yana gelmemeli. Satıra bakınca ■ □ ■ □ ■ □ □ ■ □ ■ görüyoruz: hiçbir yerde iki ■ yan yana değil, kural tamam.

Opsiyon E'nin kuralı 1/5, yani iki ■ arasında en az 4 araç olmalı. ■'ler 4. ve 9. pozisyonda, aralarında 4 araç var, kural tamam.

Diğer satırlar da aynı şekilde kontrol edilince hiçbirinde kural bozulmuyor. Bu sıranın ihlal sayısı **0**, yani mükemmel bir çözüm.

Kodda da durum aynı: `cost` fonksiyonu önce opsiyonu seçiyor (dış döngü), sonra o opsiyonun satırında soldan sağa ilerliyor.

### SA hat üzerinde ne yapıyor

SA her adımda rastgele iki kare seçer ve yerlerini değiştirir (`perturb`):

```
önce   | 0 | 1 | 5 | 2 | 4 | 3 | 3 | 4 | 2 | 5 |
             ^   ^
             +===+  2. ve 3. kare yer değiştiriyor

sonra  | 0 | 5 | 1 | 2 | 4 | 3 | 3 | 4 | 2 | 5 |
```

Sonra yeni sıranın cost'unu hesaplar:

1. Cost azaldıysa veya aynı kaldıysa: değişikliği kabul et.
2. Cost arttıysa: `exp(−ΔC / T)` olasılıkla yine kabul et. ΔC, cost'taki artış miktarıdır. Kabul edilmezse kareleri eski yerine koy (`undo`).
3. Her L adımda bir sıcaklığı düşür: `T = T * alpha`.

Sıcaklık yüksekken kötü hamleler sık kabul edilir ve arama geniş bir alanı gezer. Sıcaklık düştükçe sadece iyileştiren hamleler kalır.

Örnekteki değişim iyi bir hamle değil: cost 0'dan 2'ye çıktı. Neden 2 olduğunu bir sonraki bölümde görüyoruz.

## 4. Cost ve ihlal hesabı

Cost = toplam ihlal sayısı. Amaç bunu 0'a indirmek.

Hesap şöyle yapılır:

1. Her opsiyon için q genişliğinde bir pencere al.
2. Pencereyi hattın başından sonuna birer adım kaydır.
3. Her konumda penceredeki ■ sayısını say.
4. Sayı p'den büyükse **1 ihlal** yaz.
5. Bütün opsiyonların bütün pencerelerini topla.

n araç ve q pencere için `n − q + 1` tane pencere vardır. 10 araç ve q = 2 ise 9 pencere.

### Kötü sıra üzerinde adım adım

Yer değiştirmeden sonraki sıra: `| 0 | 5 | 1 | 2 | 4 | 3 | 3 | 4 | 2 | 5 |`

**Opsiyon A, kural 1/2** (her 2 araçta en fazla 1):

```
pozisyon   1  2  3  4  5  6  7  8  9  10
           ■  ■  □  □  ■  □  □  ■  □  ■
          [■  ■]                            2 > 1  İHLAL
             [■  □]                         1
                [□  □]                      0
                   [□  ■]                   1
                      [■  □]                1
                         [□  □]             0
                            [□  ■]          1
                               [■  □]       1
                                  [□  ■]    1
                                            ihlal: 1
```

**Opsiyon D, kural 2/5** (her 5 araçta en fazla 2):

```
pozisyon   1  2  3  4  5  6  7  8  9  10
           ■  □  ■  □  □  ■  ■  □  □  □
          [■  □  ■  □  □]                   2
             [□  ■  □  □  ■]                2
                [■  □  □  ■  ■]             3 > 2  İHLAL
                   [□  □  ■  ■  □]          2
                      [□  ■  ■  □  □]       2
                         [■  ■  □  □  □]    2
                                            ihlal: 1
```

Diğer üç opsiyonda hiçbir pencere sınırı aşmıyor. Toplam:

```
opsiyon    A   B   C   D   E
ihlal      1   0   0   1   0     ==>  cost = 2
```

### Ceza nasıl veriliyor

Ceza, sınırı aşan **pencere başına 1**'dir. Sınırı ne kadar aştığına bakılmaz: penceredeki sayı p+1 de olsa p+3 de olsa ceza 1'dir.

Aynı yığılma birden fazla pencereye denk gelirse her pencere ayrı ceza alır. Örneğin 1/2 kuralında üç tane ■ yan yana gelirse:

```
           ■  ■  ■
          [■  ■]       İHLAL
             [■  ■]    İHLAL      ==> 2 ceza
```

Bu yüzden yığılmalar büyüdükçe cost da hızla büyür ve SA bunları dağıtmaya yönelir.

Bu hesap `sa.py` içindeki `cost` fonksiyonunda yapılıyor. `problem.py` içindeki `violations` aynı işi kendi ürettiğimiz rastgele araçlar için yapıyor.

## Çalıştırma

```
python3 sa.py          # 10 araçlık test + 85 04 problemi üzerinde SA
python3 benchmark.py   # tüm problemler, 5 seed, sonuçlar CSV dosyalarına
```

## Kaynaklar

1. Parrello, B. D., Kabat, W. C., Wos, L. (1986). Job shop scheduling using automated reasoning: A case study of the car sequencing problem. Journal of Automated Reasoning.
2. Dincbas, M., Simonis, H., Van Hentenryck, P. (1988). Solving the car sequencing problem in constraint logic programming. ECAI.
3. Regin, J. C., Puget, J. F. (1997). A filtering algorithm for global sequencing constraints. CP97.
4. Kis, T. (2004). On the complexity of the car sequencing problem. Operations Research Letters.
5. Gravel, M., Gagné, C., Price, W. L. (2005). Review and comparison of three methods for the solution of the car sequencing problem. Journal of the Operational Research Society.
6. CSPLib prob001: https://www.csplib.org/Problems/prob001/
