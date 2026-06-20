# Seviye Tespit Sınavı — Temel Kavramlar

**Süre:** ~15 dakika · **Soru sayısı:** 10 (çoktan seçmeli) · **Amaç:** Kurs öncesi mevcut bilgi düzeyini ölçmek.

> Her soruda **tek** doğru şık vardır. Cevaplarınızı işaretleyin; puanlama için sayfa sonundaki cevap anahtarına bakın.

---

### 1. DevOps'u en doğru tanımlayan ifade hangisidir?
- A) Yalnızca bir yazılım aracıdır
- B) Sadece sunucu yönetimiyle ilgilenen bir ekiptir
- C) Geliştirme ve operasyonu yakınlaştıran kültür, süreç ve araçların bütünüdür
- D) Bir programlama dilidir

### 2. Continuous Integration (CI) öncelikle neyi hedefler?
- A) Kodu kullanıcıya manuel olarak teslim etmeyi
- B) Kod değişikliklerini sık sık birleştirip otomatik build/test ile hataları erken yakalamayı
- C) Sunucuları fiziksel olarak kurmayı
- D) Veritabanı yedeği almayı

### 3. Continuous Delivery (CD) ile Continuous Deployment arasındaki temel fark nedir?
- A) İkisi tamamen aynı şeydir
- B) Delivery'de yayına çıkış otomatiktir, Deployment'ta manueldir
- C) Delivery'de her değişiklik yayına *hazır* olur ama çıkış onaya bağlı olabilir; Deployment'ta onaylanan değişiklik *otomatik* yayınlanır
- D) Deployment yalnızca test ortamı içindir

### 4. Aşağıdaki Git komutlarından hangisi yerel commit'leri uzak depoya gönderir?
- A) `git pull`
- B) `git clone`
- C) `git push`
- D) `git status`

### 5. Container ile sanal makine (VM) arasındaki temel fark nedir?
- A) Container kendi işletim sistemi çekirdeğini taşır, VM taşımaz
- B) Container ana makinenin çekirdeğini paylaşır; daha hafif ve hızlı başlar
- C) VM her zaman container'dan daha hafiftir
- D) İkisi arasında hiçbir fark yoktur

### 6. Docker'da "image" ve "container" ilişkisini en iyi anlatan ifade hangisidir?
- A) Image çalışan örnektir, container ise şablondur
- B) Image bir şablondur; container ise o image'dan oluşturulan çalışan örnektir
- C) İkisi de aynı anlama gelir
- D) Container, image'ı internetten indirmek için kullanılır

### 7. Kubernetes'te uygulamanın çalıştığı en küçük dağıtım birimi nedir?
- A) Node
- B) Service
- C) Pod
- D) Cluster

### 8. Bir Dockerfile'da uygulamayı başlatan (çalıştıran) talimat genellikle hangisidir?
- A) `FROM`
- B) `COPY`
- C) `RUN`
- D) `CMD` / `ENTRYPOINT`

### 9. Azure DevOps'ta kaynak kodun (Git deposu) tutulduğu servis hangisidir?
- A) Azure Boards
- B) Azure Repos
- C) Azure Artifacts
- D) Azure Test Plans

### 10. Bir CI/CD "pipeline"ı en genel anlamda ne yapar?
- A) Yalnızca kod yazar
- B) Build, test ve dağıtım gibi adımları otomatik ve sıralı olarak çalıştırır
- C) Sadece veritabanı sorgusu çalıştırır
- D) Yalnızca dokümantasyon üretir

---

## Cevap Anahtarı

| Soru | Cevap | Ölçülen kavram |
|------|-------|----------------|
| 1 | C | DevOps tanımı |
| 2 | B | Continuous Integration |
| 3 | C | Delivery vs Deployment |
| 4 | C | Git temel komutları |
| 5 | B | Container vs VM |
| 6 | B | Image vs Container |
| 7 | C | Kubernetes Pod |
| 8 | D | Dockerfile talimatları |
| 9 | B | Azure DevOps servisleri |
| 10 | B | Pipeline kavramı |

## Değerlendirme Rehberi

- **8–10 doğru:** Temeller sağlam — kurs sırasında pratik/ileri uygulamalara hız verebilirsiniz.
- **5–7 doğru:** İyi bir temel var — teorik bloklara normal tempoda devam edin.
- **0–4 doğru:** Kavramlara giriş bölümlerine ekstra zaman ayırın; 1. gün teori akışı sizin için kritik.
