# Hocaya teslim maili (TASLAK, GÖNDERİLMEDİ)

Gönderen: Burak. Bu dosya bir taslaktır; göndermek ve metni değiştirmek sizin kararınızdır.

---

**Konu:** Re: CMP653 ders rapor çalışmanı makaleye dönüştürme hakkında: tam taslak (gönderim yıl sonundan önce)

Hocam merhaba,

17 Kasım cevabınızdaki karara ve son mesajınızdaki yıl sonundan önce gönderim hedefine göre çalıştım; makalenin tam taslağı hazır. Metin, kodlar ve ham sonuçların özetleri şu branch'te:
https://github.com/palahb/pgvector-vs-qdrant/tree/paper-full-revision (etiketler `harness-v1` ve `analysis-v6`). Makale Elsevier şablonunda (`paper/main.tex`), hedef Information Systems. İlk taslak 57 sayfaydı; dergideki tipik uzunluğa (medyan 16 basılı sayfa, Crossref'ten 531 makale) göre kısalttım: gövde yaklaşık 8.600 kelime, 9 tablo, 2 şekil; ayrıntılar ayrı bir ek materyal dosyasında (`paper/supplement.tex`). Derginin kılavuzuna uydurdum: özet 250 kelime altında, 7 anahtar kelime, ayrı highlights dosyası. Kılavuz araştırma verisinin bir veri deposuna yüklenmesini zorunlu kılıyor; ham sonuçları (~3 GB) yüklemek için bir depo (ör. Zenodo) seçmemiz gerekiyor.

**Önce bir düzeltme.** Daha önce yazdığım mailde "qrels elimizde" demiştim; bunu referee raporundan almıştım ve doğrulamamıştım. O sırada qrels diskte yoktu. Sonradan indirdim ve ölçtüm.

**Ne yapıldı.** Başlık "RAG" olmadan, "Where Vector Search Benchmarks Go Wrong: A Controlled Comparison of pgvector and Qdrant". Geri çağırdığınız beş madde yapıldı:

1. *Nedensel analiz (E19).* pgvector, Qdrant'tan daha az vektör okuyor ama okuma başına yaklaşık 2,3 kat döngü harcıyor; döngülerinin yarısı mesafe hesabı ve eleman yükleme dışında (buffer manager ve defter tutma). Mesafe sayısını doğrudan ölçemedim (sayaç yok, root yok); vekil ve üst sınırlarla raporladım.
2. *`halfvec` ve `int8` (E20).* `halfvec` indeksi üçte bire indiriyor, hız ve recall'da ölçülebilir kayıp yok; `int8` Qdrant'ı sorgu başına 1,6 kat hızlandırıyor ama depolamayı küçültmüyor. "pgvector iki kat yer kaplıyor" bulgusu 32 bit yerleşimin özelliği olarak yeniden yazıldı.
3. *PgBouncer (E21).* Aşırı yükte p99'u yaklaşık yarıya indiriyor, verimi artırmıyor.
4. *Open-loop (E22).* %80 yükte pgvector'ün p99'u Qdrant'ınkinin yaklaşık iki katı; pgvector %95'te 90 saniyelik pencerede oturmadı, Qdrant oturdu.
5. *nDCG@10 (E23).* Korpusumuz (ilk 1M) yargılı ilgili belgelerin yalnızca %0,72'sini içeriyor. Kuralı ölçümden önce yazdım; sonuç "yalnızca duyarlılık analizi": recall 0,95'te yaklaşık arama, kesin aramanın nDCG@10'unun %98'ini koruyor. Mutlak etkinlik iddiası yok.

Tüm tablolar bir manifeste bağlı ve `make verify-paper` ham sonuçlardan analizleri yeniden üretiyor, başlık sayılarını ve tablo hücrelerini denetliyor (etiketli sürümde 32 adımın hepsi geçiyor). Bu denetim son turda yuvarlama kaynaklı dört küçük hata buldu; düzelttim. Ayrıntılar `docs/NE_DEGISTI.md` içinde.

**Bellek deneyi (1 Aralık ölçütünüz).** Tam sorgu seti, üç tekrar, bağımsız soğuk başlangıç ve cgroup tamam. Eksik kalan iki şeyi de kapattım: pgvector'ün 4 GB kolları 3 saatlik limitte bitmemişti, limiti ben koymuştum (kuyruk 3 güne izin veriyor); 48 saatle yeniden koştum, hepsi 3–4 saatte bitti (sorgu başına yaklaşık 2,2 s, saniyede 0,4–0,5 sorgu). NVMe için: Ekim'deki mailimde düğümlerdeki diskin HDD olduğunu yazmıştım; siz de NVMe kullanabileceğimi söylediniz. İlk baktığım hamsi düğümünde dönen disk çıkmıştı, bunu bütün kümeye genellemeden diğer bölümlere de baktım: hamsi, barbun ve smp'de dönen disk var, NVMe yalnızca orfoz'da. Tüm matrisi orfoz'da tekrarladım. Orfoz farklı bir işlemci olduğu için sonuçlar ayrı bir tabloda ve hamsi ile havuzlanmıyor. pgvector 8 GB'ta yaklaşık 36 ms, 4 GB'ta yaklaşık 100 ms (diskte 636–1171 ms ve 2,2 s); sıralama iki platformda da aynı, Qdrant bellek sınırıyla bozulmuyor. Fark büyük ölçüde depolamadan, ama platformdan ayıramıyorum; makalede böyle yazdım.

**Sizden beklediklerim:**

1. *Yorumlarınız için süre.* Gönderimi yıl sonundan önceye aldığımıza göre yorumlarınızı 20 Aralık civarında alabilirsem 23–28 Aralık'ı düzeltmelere, 29–30 Aralık'ı gönderime ayırırım.
2. *Information Systems'in "Guide for Authors"ı.* ScienceDirect sayfasını otomatik araçla açamadım (403). Kapsam, makale türü, uzunluk sınırı ve hakem modeli için bir tarayıcıda bakabilir misiniz? Metin bu konularda bir iddia taşımıyor.
3. *Yapay zekâ beyanı.* Taslak metinde kaynakçadan önce duruyor (Elsevier'in istediği yer). Kullandığım araçlar Claude ve GPT/Codex. Sizin Claude ve Gemini ile hazırladığınız değerlendirme belgelerini beyanda ayrıca anmamı ister misiniz? Son cümle yazarların taahhüdü, ikimizin de metni okuması gerekiyor.
4. *Beyanlar:* sorumlu yazar, yazar katkıları (CRediT), rakip çıkar, fonlama, ham sonuçların (yaklaşık 3 GB) nerede saklanacağı.
5. *pgvector planlayıcı bulgusu:* upstream'e issue açmak için taslak hazır; tekrar üretici betiği henüz çalıştırmadım. Onayınızla önce çalıştırıp sonra göndermeyi öneriyorum.

**Eksikler ve sınırlar.** Makaleyi derleyemedim (bu makinede TeX yok), Overleaf'te derleyip biçimi kontrol edeceğim. Orfoz'un 9 düğümünden 8'ini doğrudan kontrol ettim, hepsinde NVMe var. Orfoz'da Qdrant'ın bazı koşuları açıklayamadığım kadar yavaş (5 / 12), bunu makalede "Qdrant bellek sınırıyla bozulmuyor" ötesinde bir hız iddiası taşımadan yazdım. Build deneylerini NVMe'de tekrarlamadım. Qdrant'ın depolama boyutu aynı yapılandırmanın build'leri arasında yaklaşık üçte bir oynuyor, nedenini bulamadım.

Takvim: yorumlarınızı 20 Aralık civarında alabilirsem 29–30 Aralık'ta göndermeyi hedefliyorum.

Saygılarımla,
Burak
