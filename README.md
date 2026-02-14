# Instagram İçerik Planlama Aracı

Bu proje, mevcut Instagram hesabı için içerik takvimi planlamaya yarayan basit bir CLI uygulamasıdır.

## Özellikler

- İçerik ekleme (reel, story, post, carousel)
- Durum takibi (`taslak`, `hazır`, `paylaşıldı`)
- Listeleme ve duruma göre filtreleme
- Haftalık öneri planı üretme
- Verileri JSON dosyasında saklama

## Kurulum

Python 3.9+ yeterlidir.

## Kullanım

### 1) İçerik ekleme

```bash
python3 instagram_content_planner.py ekle \
  --date 2026-02-16 \
  --type reel \
  --theme "Müşteri dönüşüm hikayesi" \
  --hook "3 haftada ne değişti?" \
  --cta "Kaydet ve sonra uygula" \
  --status taslak
```

### 2) Planı listeleme

```bash
python3 instagram_content_planner.py liste
```

Sadece belirli durumdakileri göstermek için:

```bash
python3 instagram_content_planner.py liste --status taslak
```

### 3) Haftalık öneri üretme

```bash
python3 instagram_content_planner.py oner --start-date 2026-02-16
```

## Veri dosyası

Varsayılan olarak `content_plan.json` kullanılır. Farklı dosya için `--db` parametresi verilebilir.
