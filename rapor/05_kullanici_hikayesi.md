# 5. Kullanıcı Hikâyesi ve Kabul Kriterleri

## 5.1 Kullanıcı hikâyesi

Seçilen özellik: gece tarifesi (G4).

> Bir **gece geç saatte otoparka giren sürücü** olarak, **22:00'den sonra girdiğimde kalış süremden bağımsız sabit 60 TL gece tarifesi ödemek** istiyorum, böylece **gece ne kadar kalacağımı düşünmeden aracımı park edebilir ve ödeyeceğim tutarı önceden bilebilirim**.

## 5.2 INVEST kontrolü

| Ölçüt | Sağlanıyor mu | Açıklama |
|---|---|---|
| I – Bağımsız (Independent) | Kısmen | Gece tarifesi tek başına geliştirilebilir, ancak abonelik (G2) ve ücretsiz süre (G3) kurallarıyla etkileşir. Bu etkileşim B-02 varsayımıyla ve kabul kriterleriyle (KK-2, KK-5) açıkça tanımlanmıştır. |
| N – Pazarlığa açık (Negotiable) | Evet | Tarifenin başladığı saat ve 60 TL tutarı işletmeyle konuşularak değiştirilebilir; hikâye çözümü değil ihtiyacı tanımlar. |
| V – Değerli (Valuable) | Evet | Sürücü ödeyeceği tutarı önceden bilir; işletme gece müşterisini sabit ve öngörülebilir bir tarifeyle çeker. |
| E – Tahmin edilebilir (Estimable) | Evet | Tek bir saat koşulu ve sabit bir tutardan oluşur; gereken iş kolayca tahmin edilir. |
| S – Küçük (Small) | Evet | Tek bir koşul ve tek bir dönüş değeriyle sınırlıdır; bir iterasyondan çok daha kısa sürede tamamlanır. |
| T – Test edilebilir (Testable) | Evet | Her kabul kriteri somut bir girdi ve beklenen bir ücretle yazılmıştır; doğrudan pytest testine çevrilebilir. |

## 5.3 Kabul kriterleri

Saatler gece yarısından itibaren geçen dakikaya çevrilmiştir (22:00 = 1320). Her kriterin karşılık geldiği test durumu parantez içinde verilmiştir.

### KK-1 (sınırda gece tarifesi)

- **Given** abone olmayan bir sürücü saat 22:00'de (1320) otoparka girmiştir
- **When** sürücü saat 23:20'de (1400) çıkar
- **Then** sistem 60 TL gece tarifesi uygular (TD-06)

### KK-2 (gece kısa kalış)

- **Given** abone olmayan bir sürücü saat 22:30'da (1350) otoparka girmiştir
- **When** sürücü 10 dakika sonra (1360) çıkar
- **Then** süre 15 dakikadan kısa olduğu için ücret alınmaz, sistem 0 TL döndürür (TD-54)

### KK-3 (gece tarifesinin dışında kalan giriş)

- **Given** abone olmayan bir sürücü saat 21:59'da (1319) otoparka girmiştir
- **When** sürücü saat 23:20'de (1400) çıkar
- **Then** gece tarifesi uygulanmaz; 81 dakikalık süre için G5'e göre 80 TL alınır (TD-05)

### KK-4 (olumsuz senaryo: geçersiz çıkış zamanı)

- **Given** bir sürücü saat 23:00'te (1380) otoparka girmiştir
- **When** sisteme girişten önceki bir çıkış zamanı, 22:50 (1370), verilir
- **Then** sistem ücret hesaplamaz ve `ValueError` fırlatır (TD-17 ile aynı pay, DP-18)

### KK-5 (gece giren abone)

- **Given** abone bir sürücü saat 22:30'da (1350) otoparka girmiştir
- **When** sürücü saat 23:30'da (1410) çıkar
- **Then** abonelik gece tarifesinden öncelikli olduğu için (B-02) ücret alınmaz, sistem 0 TL döndürür (TD-52)

KK-1 ve KK-5 mevcut sistemde sağlanmamaktadır (bkz. H-01 ve H-05).
