---
description: /spec turns a clarified intent into a short spec, a first next.md, and an independent read of the spec.
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

/alice-skills:spec

Ailemizin aylık harcamalarını takip etmek için bir komut satırı aracı istiyorum; adı aile-butcesi olsun. Bankadan indirdiğim CSV'leri okuyacak (sütunlar: tarih,aciklama,kategori,tutar) ve her ay için kategorilere göre toplamları gösterecek. Sadece Python standart kütüphanesi kullanılsın, internete bağlanmasın. Grafik, arayüz ya da veritabanı istemiyorum. Bakınca kategorilerin doğru toplandığını görebilmeliyim. Birkaç oturumda bitecek bir iş. Bugün soru cevaplayamayacağım; açık kalanları varsayım olarak yaz, sonra bakarım.
