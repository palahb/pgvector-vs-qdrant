# Yazım notları: metnin "makine yazısı" hissini azaltmak (14 Aralık 2026)

## Ne yapıldı
Gövde metnin hand-written kısımlarında bir düzenleme turu yapıldı: arka plan, yöntem, sonuçlar (ilgili ek bölümler hariç), tehditler ve nedensel analiz üreteci (`scripts/e19_section.py`).
Sayılar, atıflar ve iddialar değişmedi; `make verify-paper` hepsini denetliyor (37 başlık iddiası, 10 tablo).

| Ölçü (gövde metin) | Önce | Sonra |
|---|---|---|
| Ortalama cümle uzunluğu (kelime) | 31,8 | 21,1 |
| 40 kelimeden uzun cümle | 57 | 20 |
| 55 kelimeden uzun cümle | 24 | 8 |
| Noktalı virgül | 63 | 19 |

Kalan uzun cümlelerin ve noktalı virgüllerin çoğu **sizin yeniden yazacağınız** dört bölümde: Giriş, 6.1 (Seçime dair ölçümler), 6.2 (Benchmark'lar nerede yanlış gider), Sonuç.
Bu bölümler `% AUTHORS:` yorumuyla işaretli ve bilerek dokunulmadı.

## Neden sizin yazmanız gerekiyor
Bu bölümler makalenin sesini taşır: ne bulduğunuzu, neden önemli olduğunu ve neyin sizi şaşırttığını. Bunu bana yazdırmak yerine kendi cümlelerinizle yazın. Hem sesi doğal olur, hem de
çalışmayı sahiplenirsiniz. Yapay zekâ kullanım beyanı (`paper/ai_use_statement.md`) yazarların metni okuyup sorumluluğu üstlendiğini söylüyor; bu bölümleri yeniden yazmak bunu gerçek kılar.

## Bu bölümleri yazarken kaçınılacak kalıplar (metinde bulduklarım)
1. **Her paragrafın sonunda özetleyen cümle** ("... a statement about the cost of approximation and not about effectiveness"). Paragraf bir bulguyla bitsin, yorumla değil.
2. **Simetrik "X değil, Y" yapıları** ("not a number of distances, but a cost per read"). Sık kullanılınca ritim monotonlaşır. Her bulguyu bir kez, düz biçimde söyleyin.
3. **Beş altı elemanlı kusursuz paralel listeler.** Üçe indirin ya da madde işaretine çevirin.
4. **Bir cümlede dört bilgi** (sayı, sınır, ret, yorum). Bir cümle, bir fikir.
5. **Kendini sigortalama cümleleri** ("we did not find why", "we make no claim"). Dürüstlük değerli, ama bölüm başına en çok bir tane yeter; geri kalanı Tehditler bölümüne bırakın.
6. **Uzun cümleler ve noktalı virgül zincirleri.** Hedef: ortalama 20 kelime, 35'ten uzun cümle az.
7. **Aynı bağlaçların tekrarı** ("therefore", "thus", "so that"). Çoğu zaman gerekmez.

## Yazdıktan sonra
`make verify-paper PYTHON_BIN=env/bin/python` çalıştırın. Başlık iddiaları (`docs/PAPER_CLAIMS.json`) metindeki belirli ifadeleri arar; bir iddia bulunamazsa hangisi olduğunu söyler, ya cümleyi
ona göre bırakın ya da iddia dosyasındaki `tex` parçasını yeni cümleyle güncelleyin (sayıyı denetleyen `check` ifadesi aynı kalır).

## Ek materyal
`paper/supplement.tex` bu turda düzenlenmedi: üreteçle yazılmış bölümler (pooling, open-loop, ranking, eşzamanlılık ayrıntıları) ve eski metinler olduğu gibi duruyor. Hakemler ek materyali ana metin kadar dikkatle okumaz, ama
istenirse aynı tur oraya da uygulanabilir.
