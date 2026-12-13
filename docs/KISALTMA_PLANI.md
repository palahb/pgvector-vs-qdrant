# Makaleyi kısaltma planı (13 Aralık 2026)

## Neden

Elsevier `preprint,12pt` düzeninde makale 57 sayfa. Ölçülen: gövde yaklaşık 17.000 kelime (tablolar hariç), 21 tablo, 4 şekil, 7 bölüm ve 29 alt bölüm.
Information Systems yazar kılavuzu bir uzunluk sınırı vermiyor (arandı, yok), ama iki şey söylüyor: tabloları az kullanın ve başka yerde anlatılan sonuçları tabloda tekrarlamayın; ek materyal (supplementary) kabul edilir.
Kılavuzun bu makaleye dokunan kuralları ve durumu:

| Kural | Makale | Durum |
|---|---|---|
| Özet en fazla 250 kelime | 296 idi | düzeltildi (246) |
| 1 ile 7 anahtar kelime | 8 idi | düzeltildi (7; "retrieval-augmented generation" çıkarıldı) |
| Highlights: 3–5 madde, her biri en fazla 85 karakter, **ayrı düzenlenebilir dosya**, adında "highlights" | metinde 5 madde (71–79 karakter), ayrı dosya yoktu | `paper/highlights.txt` yazıldı; portal .docx isterse çevrilecek |
| Tek kör hakemlik (single anonymized) | — | yazar adları ve GitHub bağlantısı kalabilir |
| LaTeX: kaynak .tex ve PDF birlikte | — | tamam, Overleaf'ten PDF alınacak |
| Kapsam: sistem makaleleri deneyle ciddi olmalı, veri yönetimi | — | kapsama uyuyor (veritabanı sistemleri, deneysel sistem makalesi) |
| Araştırma verisi: "Option C", veri deposuna yükleme ve bağlantı **zorunlu**, olmazsa nedeni yazılır | "talep üzerine sağlarız" | **yetersiz**; ham sonuçlar (~3 GB) bir depoya (ör. Zenodo) yüklenmeli, yazarların işi |
| Ek materyal teşvik ediliyor; gönderimle birlikte yüklenir, "olduğu gibi" yayımlanır (dizgi ve kontrol yok), sonradan yalnızca revizyonda eklenir/değiştirilir | — | ek materyal tamamı hazır olmalı, ana metinde atıfla anılmalı |
| Veri/yöntem açıklaması için Data in Brief veya MethodsX ile birlikte gönderim seçeneği | — | harness ve provenance ayrıntıları için seçenek |


## Dergideki tipik uzunluk (toplandı, 13 Aralık 2026)

Kaynak: Crossref'in herkese açık API'si, Information Systems (ISSN 0306-4379), 2014–2019, sayfa aralığı bilinen 531 makale (2019'dan sonrası makale numarası kullandığı için sayfa aralığı yok).
Sayılar **basılı dergi sayfası**; bizim 57 sayfa `preprint,12pt` düzeninde, daha seyrek. Karşılaştırma için dönüşüm tahmin: 1 basılı sayfa yaklaşık 1,8–2,1 preprint sayfası (gövde 17.000 kelime + 21 tablo ≈ 27–32 basılı sayfa; ölçülmedi, tahmin).

| Ölçü | Basılı sayfa |
|---|---|
| Tüm makaleler: medyan | 16 |
| %25 – %75 | 12 – 20 |
| %90 | 24 |
| 30 sayfa ve üstü | %3,8 (531'in 20'si) |
| 25 sayfa ve üstü | %9 |
| Başlığında deney/değerlendirme/karşılaştırma/performans/çalışma geçenler (60 makale): medyan, %75 | 14,5 ; 20 |

Sınırlar: yalnızca 2014–2019; makale türleri karışık (anket, kısa makale dahil); başlık anahtar kelimesiyle yapılan sınıflama kaba; yeni ciltlerin sayfa sayıları alınamadı. Dergi kılavuzunda uzunluk sınırı yok. Elimizdeki makale (~27–32 basılı sayfa tahmini) dağılımın en uzun %5–8'inde.

## Hedef

Gövde yaklaşık 9.000–10.000 kelime, ana metinde 11–12 tablo, 4 şekil. Preprint düzeninde yaklaşık 30–32 sayfa. Gerisi çevrimiçi ek materyale (supplementary) gider ve metinde bir cümleyle anılır.
Hocanın kuralı korunur: nedensel analiz (E19) ve quantization (E20) kesilmez, kısaltılırsa da ana sonuçları kalır.

## Bölüm bölüm

| Bölüm | Şimdi (kelime) | Hedef | Ne yapılır |
|---|---|---|---|
| Giriş | 683 | 450 | Katkı listesini kısaltmak |
| Arka plan ve ilgili çalışma | 939 | 350 | "Systems and Indexes Outside This Study" (340) 3 cümleye iner; HNSW ve mimari farkları kısalır |
| Yöntem | 2.165 | 1.100 | Experiment Map ve Provenance bölümleri çıkar (tablolar ek materyale); Environment ve Measurement Protocol tek parçaya iner |
| Ölçüm karıştırıcıları (confounders) | 172 | 172 | Kalır; kontrol listesi tablosu ana tabloyla birleşir |
| Sonuçlar | ~11.000 | ~5.200 | aşağıdaki tablo |
| Tartışma | 2.073 | 1.000 | "Threats" ve "Future work" kısalır |
| Sonuç | 660 | 300 | |

Sonuçlar bölümü alt bölümleri:

| Alt bölüm | Şimdi | Hedef | Karar |
|---|---|---|---|
| Build Time + Ingestion Fairness | 986 | 400 | tek alt bölüm; `tab:ingest` ek materyale |
| Latency at Matched Recall | 239 | 239 | kalır |
| Planner Exposure | 658 | 350 | kalır (özgün bulgu) ama kısalır |
| Latency vs CPU Cost | 276 | 276 | kalır |
| Causal Decomposition | 719 | 500 | **kalır** (hocanın kuralı) |
| Per-Query Recall | 243 | 100 | ek materyale, ana metinde 2 cümle |
| Concurrency | 983 | 450 | kısalır |
| HNSW Parameters | 407 | 120 | ek materyale, 2 cümle |
| Dimensionality | 320 | 120 | ek materyale, 2 cümle |
| Memory Pressure | 1.690 | 750 | `tab:caps`, `tab:caps_nvme` kalır; `tab:sb` ve buffer-pool anlatımı kısalır |
| Quantization | 665 | 400 | **kalır** (hocanın kuralı) |
| Ranking Quality | 733 | 350 | kısalır |
| Connection Pooling | 1.027 | 400 | kısalır |
| Open-Loop Load | 877 | 450 | kısalır |

## Tablolar (21 → 12 ana metinde)

Ana metinde kalacak: `tab:confounders` (kontrol listesiyle birleşik), `tab:build`, `tab:matched`, `tab:cpu`, `tab:causal`, `tab:caps`, `tab:caps_nvme`, `tab:quant`, `tab:ranking`, `tab:pooling`, `tab:openloop`, `tab:dataset` (ya da metne).
Ek materyale gidecek: `tab:expmap`, `tab:sources`, `tab:commits`, `tab:laptop`, `tab:checklist`, `tab:ingest`, `tab:perquery`, `tab:hnsw`, `tab:sb`.
Her tablo ek materyalde de bir manifeste bağlı kalır; `make verify-paper` ek materyal dosyasını da denetleyecek biçimde genişletilir.

## Üslup düzeltmeleri ("garip yazılmış" geri bildirimi)

* Makalenin içinde ders raporuna ve süreç geçmişine gönderme var: dizüstü bilgisayar ölçümleri (8 yerde), "earlier version", "earlier study", "our first measurements" (4), "as the referee suspected" (1). Dergi okuyucusu bu geçmişi bilmez. Çıkarılacak ya da tarafsız anlatıma çevrilecek ("an earlier 300-query design" gibi).
* Özetin son cümlesi ("three overturned our own earlier conclusions") da bu geçmişe dayanıyor; okuyucunun bilmediği bir önceki çalışmaya gönderme yapıyor. Tarafsız bir cümleyle değiştirilecek.
* Süreç ve denetim anlatımı ("every table is bound to a manifest…", provenance ayrıntıları) ana metinde bir paragrafa iner, ayrıntılar ek materyale gider.
* Tekrar eden "we do not claim…" tipi cümleler ve her bölümün sonundaki sınır listeleri tek "Threats" bölümünde toplanır.

## Bilinen risk

Kısaltma, `verify-paper` kayıtlarını (tablo-manifest bağları, 35 başlık iddiası, 10 tablo hücresi denetimi) etkiler. Her adımda `make verify-paper` çalıştırılacak ve yeni etiket (`analysis-v4`) alınacak. Üreteçle yazılan bölümler (E19, E21, E22, E23, M7, commit tablosu) kelime kelime denetlendiği için kısaltılacaksa üreteçleri değişecek.

## Sonuç (13 Aralık 2026, uygulandı)

| Ölçü | Önce | Sonra |
|---|---|---|
| Gövde (kelime, tablolar hariç, beyanlar dahil) | 17.023 | ~8.900 (beyanlar ~300, bunlar çıkınca ~8.600) |
| Ana metinde tablo | 21 | 9 |
| Ana metinde şekil | 4 | 2 |
| Özet | 296 kelime | 246 |
| Anahtar kelime | 8 | 7 |
| Ayrı highlights dosyası | yok | `paper/highlights.txt` |
| Ek materyal | yok | `paper/supplement.tex` (11 tablo, 2 şekil) |

Ana metinde kalanlar: ölçüm karıştırıcıları ve kontrol listesi, build, eşleşmiş recall gecikmesi, planner maruziyeti (kısa), gecikme ve CPU, nedensel analiz, eşzamanlılık, bellek (iki platform), quantization, ranking, pooler ve open-loop (kısa).
Ek materyale giden bölümler: deney haritası, tablo kaynakları, commit tablosu, dizüstü ölçümleri, build ve ingestion ayrıntıları, planner ayrıntısı, per-query recall, eşzamanlılık ayrıntıları, HNSW parametreleri, boyut, buffer pool, pooling, open-loop ve ranking (üreteçli bölümler aynen).
Üslup: ders raporu ve dizüstü geçmişi tek paragrafa ve bir ek bölüme indirildi; "referee" ve "our first measurements" ifadeleri çıkarıldı ya da tarafsız hale getirildi. Girişte Zhang vd. hakkındaki yanlış cümle (pgvector'ü incelediklerini söylüyordu) düzeltildi: PASE'i incelediler.
Sayfa sayısı derlenmeden ölçülemedi; Overleaf'te ölçülecek (`paper/OVERLEAF.md`).
