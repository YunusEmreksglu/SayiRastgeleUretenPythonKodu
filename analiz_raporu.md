# Analiz Raporu: Doğrusal Eşitlikli Üreteç (LCG)

## 1. Algoritma Tanımı
Doğrusal Eşitlikli Üreteç (Linear Congruential Generator - LCG), en eski ve en bilinen sözde rastgele sayı üretme (PRNG) algoritmalarından biridir. Algoritma şu formül üzerine kuruludur:

**X_{n+1} = (a * X_n + c) mod m**

Burada:
- **X**: Sayı dizisi
- **m**: Modül (m > 0)
- **a**: Çarpan (0 < a < m)
- **c**: Artış (0 <= c < m)
- **X_0 (seed)**: Başlangıç değeri (tohum)

## 2. Analiz ve Güvenlik Değerlendirmesi

### 2.1 Periyot Uzunluğu
LCG'nin kalitesi büyük ölçüde seçilen parametrelere bağlıdır. Hull-Dobell Teoremi'ne göre, LCG'nin tam periyoda (m uzunluğunda) sahip olması için:
1. `c` ve `m` aralarında asal olmalıdır.
2. `a - 1`, `m`'in her asal bölenine bölünebilmelidir.
3. Eğer `m`, 4'ün katı ise, `a - 1` de 4'ün katı olmalıdır.

### 2.2 Güvenlik (Bilgi Sistemleri Güvenliği Açısından)
**Önemli:** LCG, kriptografik uygulamalar için **güvenli değildir.**
- **Öngörülebilirlik:** Eğer bir saldırgan ardışık birkaç sayıyı elde ederse, lineer cebir yöntemleriyle parametreleri ve bir sonraki sayıyı kolayca tahmin edebilir.
- **Kullanım Alanı:** Simülasyonlar, oyunlar ve kriptografik olmayan basit uygulamalar için uygundur. Güvenlik gerektiren yerlerde CSPRNG (Cryptographically Secure Pseudo-Random Number Generator) algoritmaları (örn. Fortuna, Blum Blum Shub) kullanılmalıdır.

## 3. Uygulama Sonuçları
Kod çıktısında görüldüğü üzere, aynı 'seed' (tohum) değeri ile her zaman aynı dizi elde edilir. Bu özellik, hata ayıklama (debugging) ve sonuçların tekrarlanabilirliği için avantaj sağlar.
