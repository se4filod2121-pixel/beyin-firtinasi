# Soru

İstanbul Tuzla'da yaşayan, Amazon deposunda vardiyalı çalışan bir kişi için boş vakitlerinde yapabileceği en iyi 5 ek gelir fikri nedir? Her fikir için: ilk hafta ne yapılır, ilk parası ne zaman gelir, ayda gerçekçi kaç TL kazandırır, en büyük riski ne?
## Bağlam

Kısıtlar: bilgisayarı yok, sadece telefonu var. Yüzünü kimseye göstermek, video çekmek ya da yüz yüze satış yapmak istemiyor; sadece telefon, e-posta ve mesajla çalışmak istiyor. Bütçesi yok ya da çok az. Vardiyalı çalıştığı için saatleri değişken. Flutter ile mobil uygulama yazabiliyor, yapay zekâ araçlarını (Claude, GitHub Actions) telefondan kullanıyor. Daha önce denediği ya da başladığı işler: kurye/araç paylaşımı, Tuzla'daki küçük restoranlara QR menü satma fikri, yapay zekâ ile YouTube kanalı (hukuk/dava içerikli Shorts), kripto analiz projesi. Bunları tekrar önermek yerine yeni ve yaratıcı fikirler ver; benzerse nasıl farklılaşacağını söyle. Türkiye'de yasal ve vergi açısından basit olanları öne çıkar.

---

## google/gemini (Gemini API)

Ekipteki rolüm gereği doğrudan çözüme odaklanıyorum. Bilgisayarsız, sadece telefon ve vardiyalı yaşam gerçekliğiyle; Flutter bilgin, Claude ve GitHub Actions hakimiyetin elindeki en büyük koz. Yüz yüze satış, video çekmek ve QR menü gibi sahada süründüren modelleri tamamen eliyoruz. 

Türkiye şartlarında en risksiz vergilendirme **Mobil Uygulama Geliştiriciliği İstisnası (GVK Mükerrer Madde 20/B)** kapsamıdır (Şirket kurmazsın, vergi dairesinden yazı alıp bankada özel hesap açarsın, yatan paradan banka otomatik %15 stopaj keser, geri kalanı temizdir).

İşte sadece telefonla yürütebileceğin 5 somut fikir:

---

### 1. Vardiyalı İşçiler İçin "Net Mesai & Brüt-Net Maaş Takip" Mikro-Flutter Uygulaması
Tuzla ve Gebze devasa bir lojistik/sanayi havzası. Binlerce Amazon, Getir, fabrika ve taşeron işçisi her ay vergi dilimi kayması yüzünden ne kadar mesai ücreti alacağını hesaplayamıyor.

*   **İlk Hafta Ne Yapılır:** FlutLab veya doğrudan GitHub Web/Codespaces üzerinden Claude'a tek ekranlık, internetsiz çalışan bir Flutter hesaplayıcı yazdır. (Saatlik brüt ücret, fazla mesai saati, gece vardiyası primi ve güncel vergi dilimini seçip ay sonu net maaşı çıkaran bir formül). GitHub Actions ile release APK/AAB derle. Play Store Console hesabına mobilden yükle.
*   **Gereken Para:** 25$ (Tek seferlik Google Play Geliştirici Hesabı ücreti - yaklaşık 900 TL).
*   **İlk Para Ne Zaman Gelir:** 3. veya 4. hafta (Google AdMob veya uygulama içi tek seferlik "reklamı kaldır" satışı ile).
*   **Aylık Gerçekçi Kazanç:** 3.000 TL – 8.000 TL (Tuzla/Gebze depo işçilerinin WhatsApp ve Facebook gruplarında linki anonim paylaşarak 1.000-2.000 aktif kullanıcıya ulaşıldığında AdMob geliri).
*   **En Büyük Riski:** Türkiye'deki vergi/asgari ücret mevzuatının değişmesi durumunda formülleri güncellemek zorunda kalman (kodun Claude'a güncelletilmesi gerekir).
*   **Vergi:** GVK 20/B istisnası ile bankadan %15 kesintiyle tamamen yasal.

---

### 2. Yurt Dışı Pazara Hazır "Flutter UI Bileşeni / Şablonu" Satışı (Gumroad / CodeCanyon)
Telefonundan DartPad veya Claude kullanarak tüm uygulamayı değil, yabancı geliştiricilerin uğraşmak istemediği spesifik, estetik ekran bileşenlerini (Örn: "Logistics Dashboard UI", "Dark Mode Shift Planner UI") kodlayıp paket olarak satmak.

*   **İlk Hafta Ne Yapılır:** Claude'a şık, animasyonlu 3 farklı arayüz bileşeni yazdır. DartPad üzerinden mobilde ekran görüntüsü/GIF al. Kodları GitHub'da gizli repoya koy. Gumroad hesabı açıp (telefon tarayıcısından 10 dk) 9$ - 19$ fiyatla listele. Reddit'teki `r/FlutterDev` ve Flutter Discord kanallarında anonim olarak paylaş.
*   **Gereken Para:** 0 TL.
*   **İlk Para Ne Zaman Gelir:** Satış yapıldığı an Gumroad bakiyene yansır, ilk ödeme 2. haftada gelir.
*   **Aylık Gerçekçi Kazanç:** 100$ – 300$ (Yaklaşık 3.500 TL – 11.000 TL).
*   **En Büyük Riski:** Tanıtımı iyi yapamazsan ürünlerin listelerde kaybolması; yabancı platformlardaki komisyon kesintileri.
*   **Vergi:** Yurt dışına dijital yazılım ihracı kapsamında kazancın %80'i gelir vergisinden istisnadır. Gelir büyüyene kadar arızi kazanç/yurt dışı transferi olarak değerlendirilebilir.

---

### 3. Sahibinden/Dolap Satıcılarına Metin/WhatsApp Üzerinden "SEO & Liste İyileştirme"
Tuzla Sanayi ve çevresinde yüzlerce çıkmacı, oto yedek parçacı ve ikinci el eşya satıcısı var. İlanları "temiz parça" yazıp geçtikleri için aramalarda çıkmıyor ve ürünleri satılmıyor.

*   **İlk Hafta Ne Yapılır:** Sahibinden'de Tuzla/Pendik konumlu, açıklaması çok kötü girilmiş 20 parça/ürün ilanı tespit et. Sahibinden içi mesajla satıcıya yaz: *"İlanınız aramalarda çıkmıyor. Claude yapay zeka ile anahtar kelimeli, alıcıyı ikna eden kusursuz ilan metnini hazırladım. İlk metin hediyemdir (metni yolla). Diğer 5 ilanınızı 250 TL'ye 1 saatte revize edebilirim."*
*   **Gereken Para:** 0 TL.
*   **İlk Para Ne Zaman Gelir:** 3. veya 4. günde (İlk kabul eden satıcıdan doğrudan IBAN/Havale ile).
*   **Aylık Gerçekçi Kazanç:** 4.000 TL – 10.000 TL (Günde sadece 2-3 satıcı bağlayarak).
*   **En Büyük Riski:** Satıcıların ilk ücretsiz metni alıp sonrakiler için ödeme yapmaması (Bu yüzden günde 15-20 kişiye yazarak hacim yaratmalısın).
*   **Vergi:** Yılda belirli bir tutarı aşmayan küçük arızi hizmet gelirleri veya Esnaf Muafiyet Belgesi (evden/internetten aracısız hizmet).

---

### 4. GitHub Actions ile Niş Web Scraping / Telegram Fiyat Takip Botu
İkinci el telefon, konsol ya da Tuzla tersanelerindeki spesifik sarf malzemelerini ucuza kovalayan al-satçılar için çalışan kapalı bir sistem.

*   **İlk Hafta Ne Yapılır:** GitHub Actions üzerinde her 30 dakikada bir cron-job ile çalışan, Sahibinden/Dolap gibi sitelerden belirli filtrelerde (örn: "Piyasa fiyatının %30 altına düşen iPhone/Playstation ilanları") veri çekip bir Telegram kanalına link atan Python scripti yazdır (Claude bunu 10 dakikada yazar). Bu kanala erişimi Shopier üzerinden aylık 150-200 TL'ye sat.
*   **Gereken Para:** 0 TL (GitHub Actions ücretsiz dakikaları bu tip hafif scriptler için yeterlidir).
*   **İlk Para Ne Zaman Gelir:** 2. hafta (Al-sat odaklı forumlarda ve gruplarda botun attığı birkaç fırsatı paylaşıp grubu büyüttükten sonra).
*   **Aylık Gerçekçi Kazanç:** 3.000 TL – 7.500 TL (20-30 abonede stabil kalır).
*   **En Büyük Riski:** Kaynak sitelerin IP bloklaması veya scraper'ı engellemesi (GitHub Actions IP havuzu geniş olsa da botun bozulma riski vardır, kod revizesi gerekir).
*   **Vergi:** Shopier üzerinden Esnaf Muafiyet Belgesi ile vergiden muaf satış.

---

### 5. Yabancı Indie Geliştiricilere "GitHub Actions CI/CD Kurulum" Desteği (Fiverr / Upwork)
Pek çok amatör Flutter geliştiricisi, uygulamayı kodlar ama GitHub Actions ile otomatik APK/AAB derleme (build) ve Play Store'a otomatik test sürümü gönderme (Fastlane/Actions) pipeline'ını kuramaz.

*   **İlk Hafta Ne Yapılır:** Upwork ve Fiverr uygulamasını telefona indir. *"I will set up automated GitHub Actions CI/CD for your Flutter app"* başlıklı bir ilan aç. Fiyatı ilk 5 sipariş için piyasanın altına (15$ - 25$) çek. Müşteri sana repoya erişim verir, sen telefondan `.github/workflows/build.yml` dosyasını yapıştırır, test eder teslim edersin. Sıfır konuşma, sadece mesajlaşma.
*   **Gereken Para:** 0 TL.
*   **İlk Para Ne Zaman Gelir:** 2. veya 3. hafta (İlk iş alındığında platform kurallarına göre 14 gün içinde hesaba geçer).
*   **Aylık Gerçekçi Kazanç:** 100$ – 400$ (3.500 TL – 14.000 TL).
*   **En Büyük Riski:** Platformda ilk siparişi almanın zaman alabilmesi (Teklifi çok düşük tutup teslimatı hızlı yaparak ilk 3 yorumu hızlıca toplamak şart).
*   **Vergi:** Upwork/Fiverr gelirleri doğrudan bankaya çekildiğinde yazılım ihracı istisnası kapsamına sokulabilir.

### Benim Önerim / Başlama Planı:
Gündüz Amazon'da fiziksel yorgunluk yaşarken telefondan müşteri kovalamak yerine **1. Fikir (Vardiya/Mesai Flutter Uygulaması)** senin şartlarına en uygunudur. Çünkü:
1. Sorunu bizzat yaşıyorsun, neyin eksik olduğunu biliyorsun.
2. Kimseyle konuşman gerekmez.
3. Bir kez yükledikten sonra sen vardiyadayken bile AdMob üzerinden pasif gelir üretir. 
4. Türkiye'deki %15 stopajlı istisna sayesinde vergi dairesiyle, fatura kesmekle uğraşmazsın.
