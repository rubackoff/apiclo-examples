# Pi ve Oh My Pi (OMP) özel API yapılandırması

ApiClo'da Claude 5.6, DeepSeek ve GLM modelleri için iki yapılandırma örneği. Pi ve OMP farklı dosya biçimleri ve API anahtarı sözdizimi kullanır.

## 1. Yapılandırma dosyası

| İstemci | Varsayılan dosya | Örnek |
|---|---|---|
| Pi | ~/.pi/agent/models.json | [JSON yapılandırması](../pi.models.json) |
| Oh My Pi (OMP) | ~/.omp/agent/models.yml | [YAML yapılandırması](../omp.models.yml) |

Mevcut providers bölümüne yalnızca apiclo sağlayıcısını ekleyin. API adresi https://apiclo.com/v1, protokol openai-completions. Pi'nin apiKey alanı $APICLO_API_KEY değerini, OMP'nin alanı APICLO_API_KEY ortam değişkeninin adını kullanır.

İstemciyi başlatacağınız terminalde ortam değişkenini tanımlayın. Aşağıdaki anahtar bir yer tutucudur. Gerçek anahtarı depoya kaydetmeyin.

```bash
export APICLO_API_KEY="YOUR_APICLO_KEY"
```

Pi'de /model menüsünü açıp apiclo/claude-sonnet-5-6 modelini seçebilirsiniz. OMP model listesini aşağıdaki komutla kontrol edin ve /model ile seçim yapın.

```bash
omp models find apiclo
```

Eski oturumun önceki modeli koruyabileceğini dikkate alın. Yeni oturumda önce kısa bir metin görevi deneyin.

## 2. Token ve önbellek ücretleri

23 Aralık 2026 tarihli açık katalog fiyatları (USD/milyon token).

| Model kimliği | Girdi | Çıktı | Önbellek okuma | 5 dk yazma | 1 sa yazma |
|---|---:|---:|---:|---:|---:|
| claude-sonnet-5-6 | 0,80 | 2,50 | 0,08 | 1,00 | 1,60 |
| claude-opus-5-6 | 1,20 | 3,00 | 0,15 | 1,50 | 2,40 |
| deepseek-v4.1-flash-1214 | 0,09 | 0,34 | 0,02 | — | — |
| glm-5.4 | 0,12 | 0,38 | 0,065 | — | — |

Fiyatlar değişebilir, hesabınıza özel ücretler farklı olabilir. Çizgi, açık katalogda ayrı bir yazma ücretinin yayımlanmadığını gösterir. Hesaplayıcı [canlı fiyat verisini](https://apiclo.com/pricing.json) okur, API anahtarı gerektirmez ve model isteği göndermez.

```bash
python cost.py claude-sonnet-5-6 --input 4000 --read 16000 --output 2000
```

Yukarıdaki örneğin tarihli katalog fiyatlarıyla tahmini maliyeti 0,00948 ABD dolarıdır. İstemcinin maliyet tahmini gerçek faturayla farklı olabilir; hesap kullanım kaydındaki tutarı esas alın.

## 3. Doğrulama kapsamı

Pi yapılandırması resmi JSON şemasıyla doğrulandı, OMP YAML dosyası ayrıştırıldı ve sağlayıcı belgeleriyle karşılaştırıldı. Dört tam model kimliği ve açık ücretler yayındaki katalogla karşılaştırıldı. Bu doğrulama kimlik doğrulamalı model çağrısı içermedi. Araç, görsel girdi ve önbellek isabeti gerçek isteklerde ayrı olarak sınanmalıdır.

- [Pi model belgeleri](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md)
- [OMP model belgeleri](https://github.com/can1357/oh-my-pi/blob/main/docs/models.md)
- [ApiClo Türkçe OMP rehberi](https://apiclo.com/knowledge/oh-my-pi-api?lang=tr)
- [ApiClo Claude API ve Claude Code maliyet hesaplayıcı](https://apiclo.com/knowledge/claude-api-pricing?lang=tr#claude-cost-calculator)
- [Yedi kodlama modelinin kabul edilen görev başına maliyet karşılaştırması](https://apiclo.com/knowledge/agent-task-cost?lang=tr)
- [Maliyet hesaplama komutları ve ölçüm kayıt alanları](accepted-task-cost.md)

Bu depo bağımsız API ağ geçidi ApiClo projesi tarafından yönetilir.
