# DevOps Kursu — Katılımcı Referans Kitabı

> Bu döküman, 2 günlük DevOps kursunda işlenen **her kavramı** sonradan tek başınıza tekrar edebilmeniz için ayrıntılı olarak açıklar. Ajandadaki (bkz. *Eğitmen Planı*) her başlık burada derinlemesine anlatılmıştır. Komut düzeyindeki uygulama adımları için *Lab Kılavuzu* dosyasına bakın.

## İçindekiler (Kavram Haritası)

**1. GÜN — Kültür, Teori ve Güvenlik**
1. DevOps Nedir? (geleneksel model, tanım, CALMS, DORA, yaşam döngüsü)
2. Yazılım Yaşam Döngüsü ve Çevik Yaklaşım (SDLC, Agile/Scrum)
3. CI/CD Teorisi (CI, Continuous Delivery vs Deployment, pipeline anatomisi)
4. Sürüm Kontrolü ve Dallanma Stratejileri (Git, branch, PR)
5. **DevSecOps** (shift-left güvenlik, SAST/DAST/SCA/IAST, gizli yönetimi, tedarik zinciri)
6. Azure DevOps Platformu (Organization, Project, 5 servis)
7. Azure Boards (iş öğeleri, backlog, sprint, board)
8. Azure Repos (Git akışı, PAT, pull request)

**2. GÜN — Container, Orkestrasyon ve Otomasyon**
9. Container ve Docker Temelleri (container vs VM, image, katmanlar, Dockerfile, registry)
10. Kubernetes Temelleri (mimari, nesneler, kubectl, manifest'ler)
11. Azure Pipelines (Classic vs YAML, yapı, agent, service connection)
12. Uçtan Uca CI/CD ve Sonraki Adımlar

---

# 1. GÜN — KÜLTÜR, TEORİ VE GÜVENLİK

## 1. DevOps Nedir?

### 1.1 Geleneksel model ve sorunları
Klasik yazılım organizasyonlarında **geliştirme (Dev)** ve **operasyon (Ops)** ekipleri birbirinden ayrı çalışırdı. Geliştiriciler yeni özellik yazıp kodu "duvarın üstünden atar" (throw over the wall), operasyon ekibi de bu kodu üretim ortamında çalıştırmaya çalışırdı. Bu modelin tipik sorunları:

- **Hedef çatışması:** Dev ekibi *değişim* (yeni özellik) ister, Ops ekibi *kararlılık* (sistemin ayakta kalması) ister. Bu iki hedef birbirine zıt göründüğü için ekipler birbirini yavaşlatır.
- **"Bende çalışıyordu" sendromu:** Geliştiricinin makinesinde çalışan kod, farklı yapılandırma nedeniyle üretimde patlar.
- **Uzun ve riskli sürümler:** Sürümler seyrek (ayda/çeyrekte bir) ve büyük olduğu için her sürüm yüksek risk taşır; bir şey bozulduğunda hangi değişikliğin sebep olduğunu bulmak zordur.
- **Suçlama kültürü:** Hata olduğunda ekipler birbirini suçlar, kök neden analizi yapılmaz.
- **Manuel işler:** Build, test ve dağıtım elle yapıldığı için yavaş ve hataya açıktır.

### 1.2 DevOps'un tanımı
**DevOps**, geliştirme ve operasyon ekipleri arasındaki duvarı kaldırarak yazılımı *daha sık, daha hızlı ve daha güvenilir* biçimde teslim etmeyi amaçlayan bir **kültür + süreç + araçlar** bütünüdür. DevOps tek bir araç ya da unvan değildir; bir çalışma biçimidir. Üç ayağı vardır:

- **Kültür:** Ekiplerin ortak sorumluluk alması, şeffaflık, suçlamadan öğrenme (blameless postmortem).
- **Süreç:** Küçük ve sık değişiklikler, otomatik akışlar, sürekli geri bildirim.
- **Araçlar:** Sürüm kontrol, CI/CD, container, orkestrasyon, izleme — kültürü ve süreci mümkün kılan teknolojiler.

> **Anahtar fikir:** DevOps'un amacı "daha çok araç kullanmak" değil, *değer akışını* (bir fikrin koddan kullanıcıya ulaşmasını) hızlandırmak ve güvenilir kılmaktır.

### 1.3 CALMS çerçevesi
CALMS, bir organizasyonun DevOps olgunluğunu değerlendirmek için kullanılan beş boyuttur:

- **C — Culture (Kültür):** İşbirliği, ortak sorumluluk, suçlamasız öğrenme. DevOps her şeyden önce bir kültür değişimidir; araçlar kültürü desteklemek için vardır.
- **A — Automation (Otomasyon):** Tekrar eden işlerin (build, test, dağıtım, altyapı kurulumu) otomatikleştirilmesi. İnsan hatasını azaltır, hızı artırır, tekrar üretilebilirlik sağlar.
- **L — Lean (Yalınlık):** Değer akışındaki israfı (gereksiz bekleme, fazla iş, yeniden çalışma) azaltmak. Küçük partiler hâlinde çalışmak, iş yığınını sınırlamak.
- **M — Measurement (Ölçüm):** "Ölçemediğini iyileştiremezsin." Performans, kalite ve süreç metriklerini toplamak (örn. DORA metrikleri).
- **S — Sharing (Paylaşım):** Bilginin, sorumluluğun ve geri bildirimin ekipler arasında açıkça paylaşılması. Şeffaf panolar, ortak dokümantasyon, postmortem'ler.

### 1.4 DORA metrikleri
**DORA** (DevOps Research and Assessment) ekibinin yıllık araştırmalarıyla doğrulanmış, yüksek performanslı ekipleri ayırt eden dört temel metrik vardır. İlk ikisi **hız**, son ikisi **istikrar** ölçer; iyi ekipler dördünü birlikte iyileştirir (hız ile istikrar bir ödünleşim değildir):

- **Deployment Frequency (Dağıtım Sıklığı):** Üretime ne sıklıkla başarılı dağıtım yapıldığı. Elit ekipler günde birden fazla dağıtım yapar; düşük performanslılar ayda/çeyrekte bir.
- **Lead Time for Changes (Değişiklik Teslim Süresi):** Bir kod değişikliğinin commit edilmesinden üretimde çalışmasına kadar geçen süre. Kısa olması, geri bildirim döngüsünün hızlı olduğunu gösterir.
- **Change Failure Rate (Değişiklik Hata Oranı):** Üretime çıkan değişikliklerin yüzde kaçının arızaya/geri almaya (rollback) yol açtığı. Düşük olması kalite ve test güvenini gösterir.
- **MTTR — Mean Time to Restore (Ortalama Toparlanma Süresi):** Bir üretim arızasından sonra hizmetin ne kadar sürede normale döndüğü. Düşük olması dayanıklılığı ve hızlı müdahale yeteneğini gösterir.

> **Not:** 2021 sonrası araştırmalarda beşinci bir boyut olarak **Reliability (güvenilirlik / operasyonel performans)** da eklenmiştir; SLO'lara uyum gibi.

### 1.5 DevOps yaşam döngüsü (sonsuzluk döngüsü)
DevOps genellikle sonsuzluk (∞) sembolüyle gösterilir; çünkü süreç hiç bitmez, sürekli geri besleme ile döner. Aşamalar:

1. **Plan:** İş gereksinimlerinin belirlenmesi, backlog oluşturma (Azure Boards).
2. **Code:** Kodun yazılması ve sürüm kontrolüne işlenmesi (Azure Repos / Git).
3. **Build:** Kodun derlenip çalıştırılabilir/paketlenebilir hale getirilmesi (CI).
4. **Test:** Otomatik testlerle kalitenin doğrulanması.
5. **Release:** Sürümün yayına hazırlanması, onaylar.
6. **Deploy:** Sürümün üretim ortamına aktarılması (CD).
7. **Operate:** Uygulamanın çalıştırılması, altyapı yönetimi.
8. **Monitor:** İzleme, log, metrik toplama; elde edilen geri bildirim tekrar **Plan**'a döner.

Soldaki yarım (Plan→Deploy) **geliştirme akışını**, sağdaki yarım (Operate→Monitor) **operasyon akışını** temsil eder; DevOps bu ikisini tek bir sürekli döngüde birleştirir.

---

## 2. Yazılım Yaşam Döngüsü ve Çevik Yaklaşım

### 2.1 SDLC (Software Development Life Cycle)
SDLC, bir yazılımın fikir aşamasından emekliye ayrılmasına kadar geçtiği aşamaların genel adıdır: **gereksinim analizi → tasarım → geliştirme → test → dağıtım → bakım**. Geleneksel **Şelale (Waterfall)** modelinde bu aşamalar sırayla, biri bitmeden diğeri başlamadan ilerler; bu yüzden değişikliklere yavaş uyum sağlar. DevOps, SDLC'yi *yinelemeli (iterative)* ve *otomatik* hâle getirerek hızlandırır.

### 2.2 Çevik (Agile) yaklaşım
Agile, büyük ve tek seferlik teslim yerine **küçük, sık ve değer odaklı** teslimleri savunan bir yazılım geliştirme felsefesidir. Temel ilkeleri: müşteriyle sürekli iş birliği, değişime açık olma, çalışan yazılımı düzenli aralıklarla teslim etme. DevOps, Agile'ın geliştirme felsefesini *operasyona ve dağıtıma* kadar uzatır.

### 2.3 Scrum kavramları
Scrum, Agile'ın en yaygın uygulama çerçevesidir. Kursta Azure Boards ile pratiğini yapacağımız temel kavramlar:

- **Sprint:** Genellikle 1–4 haftalık, sabit süreli çalışma döngüsü. Her sprint sonunda potansiyel olarak teslim edilebilir bir ürün artışı çıkar.
- **Product Backlog:** Yapılacak tüm işlerin (özellik, hata, iyileştirme) önceliklendirilmiş listesi.
- **Sprint Backlog:** O sprintte yapılmaya seçilmiş işlerin alt kümesi.
- **İş öğesi (Work Item):** Yapılacak işin takip edilebilir birimi (User Story, Task, Bug vb.).
- **Roller:** Product Owner (ne yapılacağına karar verir), Scrum Master (süreci kolaylaştırır), Geliştirme Ekibi (işi yapar).
- **Törenler:** Sprint Planning, Daily Standup, Sprint Review, Retrospective.

---

## 3. CI/CD Teorisi

CI/CD, DevOps'un otomasyon omurgasıdır. Üç ayrı ama bağlantılı kavramı kapsar.

### 3.1 Continuous Integration (CI) — Sürekli Entegrasyon
**Tanım:** Geliştiricilerin kod değişikliklerini ortak bir dala (genellikle `main`) **sık sık** (günde birkaç kez) birleştirmesi ve her birleştirmenin **otomatik build ve test** ile doğrulanmasıdır.

**Neden önemli?** Geliştiriciler kodu uzun süre kendi dallarında bekletirse, birleştirme anında devasa çakışmalar (merge hell) ve gizli hatalar ortaya çıkar. CI, sık birleştirme + otomatik test ile hataları *daha küçük ve daha ucuzken* yakalar.

**Tipik CI akışı:** geliştirici commit/push yapar → pipeline tetiklenir → kod derlenir → birim/entegrasyon testleri koşar → sonuç (yeşil/kırmızı) ekibe bildirilir.

**"Kırık build" kültürü:** Build kırıldığında (testler patladığında) bunu düzeltmek **en yüksek önceliktir**; çünkü kırık bir ana dal tüm ekibi bloke eder.

### 3.2 Continuous Delivery (Sürekli Teslim)
CI'nin bir adım ötesidir: her başarılı build sonrası uygulama **her an üretime çıkarılabilir** durumda paketlenir ve test/staging ortamlarına otomatik dağıtılır. Üretime çıkış için ise **manuel bir onay (butona basma)** beklenir. Yani "teslim edilebilir" ama "otomatik yayınlanmaz".

### 3.3 Continuous Deployment (Sürekli Dağıtım)
Continuous Delivery'nin tam otomatik hâlidir: tüm testlerden geçen her değişiklik, **insan onayı olmadan otomatik olarak üretime** çıkar. Bu, çok olgun test ve izleme altyapısı gerektirir.

> **Delivery vs Deployment farkı:** İkisinde de değişiklik her zaman yayına hazırdır. Fark **son adımdadır**: Delivery'de yayına çıkışı *insan* tetikler, Deployment'ta *sistem otomatik* tetikler.

### 3.4 Pipeline anatomisi
Bir CI/CD **pipeline**'ı, kaynaktan üretime kadar olan otomatik adımların tanımıdır. Hiyerarşisi:

- **Trigger (Tetikleyici):** Pipeline'ı başlatan olay (örn. `main` dalına push).
- **Stage (Aşama):** Mantıksal büyük bölüm (örn. *Build*, *Test*, *Deploy*). Aşamalar sırayla veya koşullu ilerleyebilir.
- **Job (İş):** Bir aşama içinde, belirli bir **agent** üzerinde çalışan bağımsız iş birimi. Farklı job'lar paralel koşabilir.
- **Step / Task (Adım):** Job içindeki en küçük çalıştırılabilir birim (örn. "Docker imajı build et", "testleri çalıştır"). Azure DevOps'ta hazır görevlere **task** denir.
- **Artifact (Yapıt):** Bir aşamanın ürettiği ve sonraki aşamaların kullandığı çıktı (örn. derlenmiş paket, Docker imajı, test raporu).
- **Agent:** Pipeline adımlarını fiilen çalıştıran makine (bulut tarafından sağlanan *hosted* veya sizin kurduğunuz *self-hosted*).

---

## 4. Sürüm Kontrolü ve Dallanma Stratejileri

### 4.1 Sürüm kontrolü ve Git
**Sürüm kontrol sistemi (VCS)**, kodun tüm değişiklik geçmişini saklayan, birden fazla kişinin aynı proje üzerinde çakışmadan çalışmasını sağlayan sistemdir. **Git**, bugün fiilî standart olan **dağıtık** sürüm kontrol sistemidir: her geliştiricinin makinesinde deponun tam bir kopyası bulunur.

**Temel Git kavram ve komutları:**

- **Repository (depo):** Projenin ve tüm geçmişinin tutulduğu yer.
- **`git clone`** — uzak depoyu yerele kopyalar.
- **`git add`** — değişiklikleri "staging" alanına alır (commit'e hazırlar).
- **`git commit`** — staged değişiklikleri açıklamayla birlikte yerel geçmişe kaydeder.
- **`git push`** — yerel commit'leri uzak depoya gönderir.
- **`git pull`** — uzak depodaki değişiklikleri çekip yerelle birleştirir.
- **`git branch`** — dal oluşturur/listeler.
- **`git merge`** — bir dalı diğerine birleştirir.
- **Commit:** Belirli bir andaki değişiklik kümesinin kalıcı kaydı (benzersiz bir hash ile).

### 4.2 Dallanma (branching) stratejileri
- **Branch (dal):** Ana koddan bağımsız çalışma çizgisi. Yeni özellikler ana dalı bozmadan dallar üzerinde geliştirilir.
- **Feature branch:** Her yeni özellik/iş için açılan kısa ömürlü dal.
- **Main/master:** Her zaman çalışır ve yayınlanabilir durumda tutulması beklenen ana dal.
- **Pull Request (PR) / Merge Request:** Bir dalın ana dala birleştirilmesi için açılan inceleme talebi. Kod gözden geçirme (code review), otomatik kontroller ve onay burada yapılır.

**Yaygın stratejiler:**
- **Trunk-Based Development:** Herkes kısa ömürlü dallarla doğrudan `main`'e sık sık entegre olur. CI ile en uyumlu yaklaşımdır.
- **Git Flow:** `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` gibi çok sayıda uzun ömürlü dal kullanan, daha ağır bir model. Sürümlerin seyrek olduğu projeler için uygundur.

### 4.3 Branch politikaları (Azure Repos)
Azure Repos'ta `main` gibi kritik dalları korumak için **branch policy** tanımlanır: doğrudan push'u engelleme, PR zorunluluğu, en az N onay, bağlı iş öğesi (work item) zorunluluğu, başarılı build şartı. Bu politikalar hem kaliteyi hem de (bir sonraki bölümde göreceğimiz) güvenliği uygular.

---

## 5. DevSecOps (1. Gün — Güvenlik Teorisi)

### 5.1 DevSecOps nedir ve neden ortaya çıktı?
**DevSecOps**, güvenliği yazılım yaşam döngüsünün *sonuna* eklenmiş bir kontrol noktası olmaktan çıkarıp, **her aşamasına** ve **her ekibin sorumluluğuna** yerleştiren yaklaşımdır. Adından da anlaşılacağı gibi **Dev + Sec + Ops** birleşimidir.

Geleneksel modelde güvenlik testi sürüm öncesi, ayrı bir güvenlik ekibi tarafından, çoğu zaman üretime çıkmadan hemen önce yapılırdı. Bu yaklaşımın sorunu: bir güvenlik açığı en geç ve en pahalı aşamada bulunuyordu; düzeltmek hem zaman alıyor hem de sürümü geciktiriyordu. DevSecOps, "güvenlik herkesin işidir" (security is everyone's responsibility) prensibiyle bu darboğazı ortadan kaldırır.

### 5.2 Shift-Left Security (Güvenliği Sola Kaydırmak)
DevOps yaşam döngüsünü soldan sağa (Plan → ... → Monitor) düşünürsek, "sola kaydırmak" güvenlik kontrollerini **mümkün olan en erken aşamaya** taşımak demektir. Bir açık ne kadar erken bulunursa düzeltmesi o kadar ucuz ve hızlıdır. Örnekler:

- Geliştirici kod yazarken IDE eklentisiyle anlık güvenlik uyarısı almak.
- Commit/PR anında otomatik güvenlik taraması çalıştırmak.
- Pipeline'da, üretime gitmeden önce imaj ve bağımlılık taraması yapmak.

> **Önemli denge:** Sola kaydırma tek başına yetmez; izleme ve müdahale ("shift-right") ile birlikte çalışır. Güvenlik hem geliştirmede hem çalışma anında süreklidir.

### 5.3 Güvenlik test türleri
DevSecOps pipeline'larında sık geçen otomatik test türleri:

- **SAST (Static Application Security Testing):** Kaynak kodu *çalıştırmadan* statik olarak analiz eder; SQL injection, sabit kodlanmış parola, güvensiz fonksiyon kullanımı gibi açıkları kodda arar. Çok erken aşamada (commit/PR) çalışır.
- **DAST (Dynamic Application Security Testing):** Uygulamayı *çalışır hâldeyken* dışarıdan, bir saldırgan gibi test eder (örn. çalışan web uygulamasına istek göndererek). Çalışma zamanı açıklarını bulur.
- **SCA (Software Composition Analysis):** Projenin kullandığı **üçüncü parti bağımlılıkları/kütüphaneleri** tarar ve bilinen güvenlik açıkları (CVE) içeren sürümleri tespit eder. Modern yazılımların büyük kısmı açık kaynak bağımlılıklardan oluştuğu için kritiktir.
- **IAST (Interactive Application Security Testing):** SAST ve DAST'ın melezidir; uygulama test edilirken içeriye yerleştirilmiş ajanlarla çalışma zamanı davranışını izleyerek daha doğru sonuç verir.
- **Container Image Scanning (İmaj Taraması):** Docker imajındaki işletim sistemi paketleri ve katmanlardaki bilinen açıkları tarar (örn. Trivy, Microsoft Defender for Containers).
- **Secret Scanning (Gizli Bilgi Taraması):** Koda yanlışlıkla yazılmış API anahtarı, parola, token gibi sırların commit'lere sızmasını yakalar.
- **IaC Scanning (Altyapı Kodu Taraması):** Terraform, Kubernetes YAML, ARM/Bicep gibi altyapı tanımlarındaki yanlış yapılandırmaları (örn. herkese açık depolama, fazla yetkili rol) bulur.

### 5.4 Gizli (secret) yönetimi
Parolalar, API anahtarları, sertifikalar ve bağlantı dizeleri **asla** kaynak koda veya repoya açıkça yazılmamalıdır. Doğru yaklaşımlar:

- **Azure DevOps'ta:** Pipeline'larda **secret variables** ve **variable groups** ile gizli değerleri şifreli saklamak; bunları **Azure Key Vault** ile entegre etmek.
- **Kubernetes'te:** Hassas verileri **Secret** nesnesinde tutmak (ileride göreceğiz), erişimi RBAC ile kısıtlamak.
- **Prensip:** Gizli değerler şifreli depolanır, loglara yazılmaz, en az ayrıcalık (least privilege) ile erişilir ve düzenli olarak döndürülür (rotation).

### 5.5 Tedarik zinciri güvenliği (Supply Chain Security)
Yazılım tedarik zinciri; kullandığınız tüm bağımlılıkları, temel imajları (base image), build araçlarını ve pipeline'ları kapsar. Bu zincirin herhangi bir halkasına sızan kötücül kod uygulamanıza bulaşır (örn. SolarWinds tipi saldırılar). Önlemler:

- Güvenilir ve resmî **base image** kullanmak, sürümleri sabitlemek (pin) veya digest ile bağlamak.
- **SCA** ile bağımlılık açıklarını sürekli izlemek.
- **SBOM (Software Bill of Materials):** Yazılımın içindeki tüm bileşenlerin envanterini çıkarmak; bir açık duyurulduğunda etkilenip etkilenmediğinizi hızla görmek.
- İmajları ve yapıtları **imzalamak** (signing) ve doğrulamak.

### 5.6 Diğer DevSecOps unsurları
- **Threat Modeling (Tehdit Modelleme):** Tasarım aşamasında "sistemime nasıl saldırılabilir?" sorusunu sistematik sormak (örn. STRIDE yöntemi). Sola kaydırmanın en uç noktasıdır: kod yazılmadan güvenliği düşünmek.
- **Least Privilege (En Az Ayrıcalık):** Her kullanıcı/servis yalnızca işini yapacak kadar yetkiye sahip olmalı. Kubernetes'te **RBAC** ve **ServiceAccount**, Azure DevOps'ta ince ayar izinleri bunu sağlar.
- **Policy as Code:** Güvenlik ve uyumluluk kurallarını kod olarak tanımlayıp pipeline'da otomatik uygulamak (örn. "imzasız imaj dağıtılamaz").
- **Compliance & Audit:** Düzenlemelere (KVKK, GDPR, ISO 27001 vb.) uyumu otomatik kontrol ve kayıt altına almak.
- **Güvenlik kapıları (security gates):** Pipeline'da, belirli bir önem seviyesinin üzerindeki açık bulunursa dağıtımı durduran otomatik eşikler.

### 5.7 DevSecOps'un Azure DevOps'taki karşılığı
Kurstaki pratikle ilişkilendirmek için: Azure DevOps'ta DevSecOps şu şekillerde uygulanır — `main` dalında **branch policy** ile zorunlu PR ve onay; pipeline'da **SAST/SCA/secret tarama** task'ları; **GitHub Advanced Security for Azure DevOps** ile kod tarama ve gizli tarama; **Microsoft Defender for DevOps/Cloud** ile pipeline ve bulut güvenliği; gizli değerler için **secret variables + Key Vault**; ve dağıtım öncesi **container image scanning**. Bu kavramları 2. günkü pipeline labında nereye yerleştirebileceğimizi de tartışacağız.

---

## 6. Azure DevOps Platformu

### 6.1 Genel mimari
Azure DevOps, Microsoft'un uçtan uca DevOps araç setidir (https://dev.azure.com). Hiyerarşisi:

- **Organization (Organizasyon):** En üst kapsayıcı. Bir şirket veya ekip için tek bir organizasyon açılır; faturalandırma, kullanıcılar ve genel ayarlar bu seviyede yönetilir.
- **Project (Proje):** Organizasyon içinde bir ürün veya çalışma alanı. Her projenin kendi backlog'u, repo'su, pipeline'ları ve izinleri vardır.
- **Servisler:** Her proje içinde aşağıdaki beş ana servis bulunur.

### 6.2 Beş ana servis
- **Azure Boards:** İş planlama ve takip (Agile/Scrum/Kanban panoları, iş öğeleri).
- **Azure Repos:** Git tabanlı kaynak kod yönetimi (PR, branch policy dahil).
- **Azure Pipelines:** CI/CD otomasyonu (build, test, dağıtım). Hem bulut hem self-hosted agent destekler.
- **Azure Artifacts:** Paket besleme servisi — NuGet, npm, Maven, Python paketlerini ve container'ları depolama/paylaşma.
- **Azure Test Plans:** Manuel ve keşifsel testlerin planlanması, test senaryolarının yönetimi.

### 6.3 Kimlik ve erişim
- **Kullanıcı/izin yönetimi:** Project Settings → Permissions ile kullanıcılar gruplara (Readers, Contributors, Project Administrators) atanır.
- **PAT (Personal Access Token):** Komut satırı veya araçların Azure DevOps ile kimlik doğrulaması için üretilen, kapsamı (scope) ve süresi sınırlı belirteç. Örneğin Git push için "Code (Read & Write)" kapsamlı bir PAT kullanılır.

---

## 7. Azure Boards

### 7.1 İş öğesi (Work Item) hiyerarşisi
Azure Boards'ta işler katmanlı öğelerle modellenir:

- **Epic:** En büyük iş birimi; haftalar/aylar süren bir hedef (örn. "Uygulamayı yayına alma").
- **Feature:** Bir Epic'i oluşturan büyük işlev parçası.
- **User Story (Kullanıcı Hikâyesi):** Kullanıcı bakış açısıyla yazılmış, bir sprintte bitebilecek işlev ("Bir kullanıcı olarak ... istiyorum ki ..."). 
- **Task:** Bir Story'yi tamamlamak için yapılacak somut teknik adım.
- **Bug:** Düzeltilmesi gereken hata kaydı.

### 7.2 Backlog, Sprint ve Board
- **Backlog:** Tüm iş öğelerinin önceliklendirilmiş listesi. Buradan öğeler sprintlere çekilir.
- **Sprint:** Belirli bir zaman aralığına atanmış iş kümesi; kapasite planlaması burada yapılır.
- **Board (Kanban Panosu):** İş öğelerini *durum sütunlarında* (To Do → Doing → Done) görselleştiren, sürükle-bırak ile güncellenen pano.
- **İş akışı durumları (workflow states):** Bir öğenin yaşam döngüsü (New → Active → Resolved → Closed). Süreç şablonuna (Agile/Scrum/CMMI) göre değişir.

### 7.3 İzlenebilirlik
İş öğeleri; commit'ler, PR'lar ve pipeline çalışmaları ile **bağlanabilir**. Böylece "bu özellik hangi kod değişikliğiyle, hangi dağıtımla geldi?" sorusu uçtan uca izlenebilir hâle gelir. Bu, hem yönetim hem de denetim (audit) için değerlidir.

---

## 8. Azure Repos

### 8.1 Repo ve Git akışı
Azure Repos, projeye ait Git deposunu barındırır. Tipik akış: yerelde clone → feature branch → commit → push → Pull Request → review/onay → `main`'e merge. 

### 8.2 Kimlik doğrulama
HTTPS ile push yaparken kullanıcı adı olarak e-posta, parola yerine **PAT** kullanılır (veya Git Credential Manager). SSH anahtarı da bir alternatiftir.

### 8.3 Pull Request ve kod incelemesi
PR; değişikliklerin ana dala girmeden önce gözden geçirildiği yerdir. PR üzerinde: satır bazlı yorumlar, otomatik build kontrolü, gerekli onay sayısı, bağlı iş öğesi şartı ve (DevSecOps bölümünde anlatılan) otomatik güvenlik kontrolleri uygulanır. Bu sayede kalite ve güvenlik kapısı **birleştirme öncesinde** devreye girer.

---

# 2. GÜN — CONTAINER, ORKESTRASYON VE OTOMASYON

## 9. Container ve Docker Temelleri

### 9.1 Container nedir? VM ile farkı
Bir **container**, bir uygulamayı çalıştırmak için gereken her şeyi (kod, çalışma zamanı, kütüphaneler, bağımlılıklar) tek bir izole pakette toplayan, taşınabilir bir çalıştırma birimidir.

**Sanal Makine (VM) ile fark:**
- **VM**, fiziksel donanımı sanallaştırır; her VM'in *kendi tam işletim sistemi* (guest OS) vardır. Bu yüzden ağır (GB'larca), yavaş başlar (dakikalar).
- **Container**, işletim sistemini sanallaştırır; **ana makinenin çekirdeğini (kernel) paylaşır**, yalnızca uygulama ve bağımlılıklarını taşır. Bu yüzden hafiftir (MB'lar), saniyeler içinde başlar.
- **Sonuç:** Aynı donanımda çok daha fazla container çalıştırılabilir; "bende çalışıyordu" sorunu ortadan kalkar çünkü ortam imajla birlikte taşınır.

### 9.2 Image (imaj) ve Container ilişkisi
- **Image (imaj):** Uygulamanın çalışması için gereken her şeyi içeren, *salt-okunur bir şablon*. Bir "kalıp" gibidir.
- **Container:** Bir imajdan oluşturulan *çalışan örnek*. Aynı imajdan birçok container üretilebilir (sınıf–nesne ilişkisine benzer).

### 9.3 Katmanlı (layer) yapı
Docker imajları **katmanlardan** oluşur. Dockerfile'daki her talimat yeni bir katman üretir. Katmanlar önbelleğe alınır (cache); değişmeyen katmanlar yeniden build'de tekrar kullanılır, bu da build'i hızlandırır ve depolamayı verimli kılar. Bu yüzden Dockerfile'da *az değişen* adımları üste, *sık değişen* adımları (kaynak kod kopyası gibi) alta koymak iyi bir pratiktir.

### 9.4 Dockerfile anatomisi
**Dockerfile**, bir imajın nasıl inşa edileceğini tanımlayan metin dosyasıdır. Sık kullanılan talimatlar:

- **`FROM`** — temel imaj (base image). Her Dockerfile bununla başlar (örn. `FROM mcr.microsoft.com/dotnet/aspnet:8.0`).
- **`WORKDIR`** — sonraki komutların çalışacağı dizini ayarlar.
- **`COPY`** — yerel dosyaları imaja kopyalar.
- **`RUN`** — build sırasında komut çalıştırır (örn. paket kurma, derleme). Yeni katman üretir.
- **`ENV`** — ortam değişkeni tanımlar.
- **`EXPOSE`** — container'ın hangi portu dinlediğini *belgeler* (portu otomatik açmaz, bilgi amaçlıdır).
- **`USER`** — sonraki komutların ve uygulamanın hangi kullanıcıyla çalışacağını belirler (güvenlik için non-root önerilir).
- **`CMD` / `ENTRYPOINT`** — container başladığında çalışacak komut. `ENTRYPOINT` sabit çalıştırılabilir, `CMD` ona varsayılan argüman verir.

### 9.5 Çok aşamalı (multi-stage) build — projemizin Dockerfile'ı
k8s-playground'ın Dockerfile'ı **çok aşamalı build** kullanır; bu önemli bir DevOps/DevSecOps pratiğidir:

- **Build aşaması:** `dotnet/sdk:8.0` imajıyla kod `restore` + `publish` edilir. SDK büyük olduğu için sadece derleme için kullanılır.
- **Runtime aşaması:** Çok daha küçük `dotnet/aspnet:8.0` imajına yalnızca *derlenmiş çıktı* kopyalanır. Böylece nihai imaj küçülür ve içinde derleyici/araçlar bulunmadığı için **saldırı yüzeyi azalır**.
- **Non-root kullanıcı:** `useradd -u 10001` ile oluşturulan ayrıcalıksız kullanıcı (`USER 10001`) güvenliği artırır.
- **Port:** `ASPNETCORE_URLS=http://+:8080` ile uygulama 8080'i dinler; `EXPOSE 8080` bunu belgeler.

### 9.6 Registry (kayıt deposu)
İmajlar **registry** denen merkezi depolarda saklanır ve paylaşılır:
- **Docker Hub:** En yaygın genel registry (projemizde `cahityusuf/k8s-playground`).
- **Azure Container Registry (ACR):** Azure'un özel registry servisi; Azure DevOps ve AKS ile sıkı entegredir.
- **Akış:** `docker build` (imaj üret) → `docker tag` (etiketle) → `docker push` (registry'ye gönder) → Kubernetes `pull` (cluster imajı çeker).
- **Tag (etiket):** İmajın sürümünü belirtir (`:v1.0.1`, `:latest`). Üretimde değişmez (immutable) etiketler veya digest sabitleme önerilir; `latest` belirsizdir.

---

## 10. Kubernetes Temelleri

### 10.1 Kubernetes neden var? (Orkestrasyon)
Tek tek container'ları elle çalıştırmak küçük ölçekte mümkündür; ama onlarca/yüzlerce container'ı çalışır tutmak, ölçeklemek, güncellemek, arızalandığında yeniden başlatmak ve aralarında ağ kurmak elle yönetilemez. **Kubernetes (K8s)**, container'ları otomatik olarak dağıtan, ölçekleyen, iyileştiren ve yöneten bir **orkestrasyon platformudur**. Temel yetenekleri: kendi kendini iyileştirme (self-healing), otomatik ölçekleme, yük dengeleme, otomatik dağıtım/geri alma, gizli ve yapılandırma yönetimi.

### 10.2 Cluster mimarisi ve tek-node kurulum
Bir Kubernetes **cluster**'ı iki tür bileşenden oluşur:
- **Control Plane (Kontrol Düzlemi):** Cluster'ın beynidir. *API Server* (tüm komutların giriş kapısı), *Scheduler* (pod'ları hangi node'a yerleştireceğine karar verir), *Controller Manager* (istenen durumu korur), *etcd* (cluster durumunun veritabanı).
- **Node (Worker):** Uygulamaların (pod'ların) fiilen çalıştığı makineler. Üzerinde *kubelet* (node ajanı), *kube-proxy* (ağ), ve bir *container runtime* bulunur.

**Bizim ortamımız:** Tek-node bare-metal cluster. Burada control plane ve worker rolleri **aynı makinede** çalışır (genellikle kurulumda control plane node'una uygulama çalıştırmasına izin veren bir ayar — taint kaldırma — yapılır). Eğitim ve test için idealdir; üretimde yüksek erişilebilirlik için çoklu node önerilir.

### 10.3 kubectl ve kubeconfig
- **`kubectl`:** Cluster ile konuşmak için kullanılan komut satırı aracı. `kubectl get pods`, `kubectl apply -f ...`, `kubectl logs ...` gibi komutlarla cluster'a *istenen durumu* bildirirsiniz.
- **kubeconfig:** `kubectl`'in hangi cluster'a, hangi kimlikle bağlanacağını tanımlayan yapılandırma dosyası (genelde `~/.kube/config`). İçinde cluster adresi, sertifikalar ve kullanıcı bilgisi bulunur. Pipeline'ın cluster'a erişebilmesi için bu kubeconfig'i bir **service connection** olarak Azure DevOps'a tanıtacağız.

### 10.4 Temel Kubernetes nesneleri
Kubernetes **bildirimsel (declarative)** çalışır: "ne istediğinizi" YAML manifest'lerinde yazarsınız, Kubernetes mevcut durumu istenen duruma getirir.

- **Pod:** En küçük dağıtım birimi. Bir veya birkaç container'ı *birlikte* barındırır (aynı ağ ve depolamayı paylaşırlar). Genellikle bir pod = bir uygulama örneği.
- **ReplicaSet:** Belirtilen sayıda pod kopyasının (replica) her zaman çalışmasını sağlar. Bir pod ölürse yenisini başlatır.
- **Deployment:** ReplicaSet'i yöneten üst seviye nesne. Sürüm güncellemelerini **rolling update** (kademeli, kesintisiz) ile yapar, gerektiğinde **rollback** sağlar. Uygulamaları genelde Deployment ile dağıtırız.
- **Service:** Pod'lar gelip gittiği (IP'leri değiştiği) için, onlara *sabit bir erişim noktası* ve **yük dengeleme** sağlayan nesne. Türleri: **ClusterIP** (yalnızca cluster içi — projemizdeki gibi), **NodePort** (node IP:port ile dışarı), **LoadBalancer** (bulut yük dengeleyici).
- **Namespace:** Cluster içinde mantıksal bölme/izolasyon (örn. `k8s-playground` namespace'i). Kaynakları, isimleri ve yetkileri ayırır.
- **ConfigMap:** Hassas olmayan yapılandırma verisini (ayarlar, ortam değişkenleri) pod'lardan ayrı tutar.
- **Secret:** Parola, token, sertifika gibi *hassas* verileri tutar (base64 ile kodlanır; RBAC ile korunmalıdır).
- **HPA (Horizontal Pod Autoscaler):** CPU/bellek gibi metriklere göre pod sayısını **otomatik artırıp azaltır**. Projemizde `/Stress` sayfası bu davranışı tetiklemek için vardır.
- **PDB (Pod Disruption Budget):** Bakım/güncelleme sırasında aynı anda en fazla kaç pod'un devre dışı kalabileceğini sınırlar; böylece hizmet sürekliliği korunur.
- **Ingress:** HTTP/HTTPS trafiğini dış dünyadan cluster içindeki servislere yönlendiren kural seti (alan adı/yol bazlı yönlendirme).
- **ServiceAccount:** Pod'ların cluster API'siyle kimlik doğrulaması için kullandığı kimlik (least privilege uygulamasının parçası).

### 10.5 Projemizin manifest'leri (k8s/ klasörü)
k8s-playground, bu nesnelerin çoğunu gerçek örneklerle gösterir. `k8s/` altındaki dosyalar **kustomize** ile tek komutla uygulanır (`kubectl apply -k k8s/`):
- `00-namespace` (k8s-playground namespace'i), `10-configmap`, `11-secret`, `25-serviceaccount`
- `30-deployment` (2 replika, RollingUpdate, init container, 3 tip probe, downward API env, resource limits, securityContext)
- `40-service` (ClusterIP, 80 → 8080), `50-ingress`, `60-hpa`, `61-pdb`
- Opsiyonel: `70-networkpolicy`, `80-servicemonitor`, `90-job-cronjob` (cluster destekliyorsa açılır)

**Probe'lar (sağlık kontrolleri)** — deployment'ta üç tip vardır ve önemli kavramlardır:
- **livenessProbe:** Uygulama "takıldı mı?" diye kontrol eder; başarısız olursa container yeniden başlatılır.
- **readinessProbe:** Uygulama "trafik almaya hazır mı?" diye kontrol eder; başarısız olursa Service o pod'a trafik göndermez (endpoint'ten düşer).
- **startupProbe:** Yavaş başlayan uygulamalara "başlaması için ek süre" tanır; bu süre dolana kadar diğer probe'lar beklemeye alınır.

---

## 11. Azure Pipelines

### 11.1 Classic (UI) vs YAML pipeline
Azure Pipelines iki şekilde tanımlanabilir:
- **Classic (grafik arayüz):** Pipeline adımları web arayüzünden tıklayarak kurulur. Öğrenmesi kolaydır ama sürüm kontrolünde tutulmaz, tekrar üretilmesi zordur.
- **YAML pipeline:** Pipeline, `azure-pipelines.yml` dosyasında *kod olarak* tanımlanır ve repoda saklanır. Avantajları: sürüm kontrolü (pipeline'ın geçmişi tutulur), kod incelemesi, kolay kopyalama, "pipeline as code". **Modern yaklaşım YAML'dır** ve kursta bunu kullanırız.

### 11.2 YAML pipeline yapısı
Bir YAML pipeline'ın temel öğeleri (bkz. *Lab Kılavuzu*'ndaki tam örnek):
- **`trigger`:** Pipeline'ı hangi olayın başlatacağı (örn. `main` dalına push). Buna **CI tetikleyici** denir.
- **`pool`:** İşlerin hangi agent havuzunda çalışacağı (bizde self-hosted `onprem`).
- **`variables`:** Yeniden kullanılan değerler (imaj adı, etiket vb.); gizliler için secret variable/variable group.
- **`stages` → `jobs` → `steps`/`tasks`:** Daha önce anlatılan hiyerarşi. Her **task** hazır bir yetenektir (örn. `Docker@2` imaj build/push, `KubernetesManifest@1` cluster'a dağıtım).

### 11.3 Agent: hosted vs self-hosted
- **Microsoft-hosted agent:** Microsoft'un bulutunda, her çalıştırmada temiz olarak sağlanan makineler. Kurulum gerektirmez ama **özel ağdaki kaynaklara (bizim bare-metal cluster'a) erişemez**.
- **Self-hosted agent:** Sizin kurup yönettiğiniz, kendi ağınızdaki makine. Bizim senaryomuzda **zorunludur**: cluster özel bir bare-metal makinede olduğu için, ona ağdan erişebilen (genelde cluster'ın kendisi veya aynı ağdaki bir makine) bir self-hosted agent kurarız. Bu agent'ta `docker` ve `kubectl` bulunur.

### 11.4 Service connection (servis bağlantısı)
Pipeline'ın dış sistemlere güvenli erişmesi için **service connection** tanımlanır. İki tanesini kullanacağız:
- **Docker Registry connection:** İmajı build edip Docker Hub'a push etmek için (kimlik bilgileri şifreli saklanır).
- **Kubernetes connection:** Cluster'a manifest uygulamak için; kubeconfig (veya ServiceAccount token) ile tanımlanır.

Service connection'lar, kimlik bilgilerini pipeline YAML'ına yazmadan güvenli kullanmamızı sağlar — bu da DevSecOps'taki **gizli yönetimi** prensibinin pratik uygulamasıdır.

---

## 12. Uçtan Uca CI/CD ve Sonraki Adımlar

### 12.1 Bütün resmi birleştirmek
Kursun doruk noktasında tüm kavramlar tek bir akışta buluşur:

1. Geliştirici kodu değiştirir ve `main` dalına **push** eder (Git / Azure Repos).
2. `trigger: main` pipeline'ı otomatik başlatır (CI).
3. **Build aşaması:** Docker imajı çok aşamalı Dockerfile ile build edilir ve Docker Hub'a push edilir.
4. **Deploy aşaması:** Self-hosted agent, Kubernetes service connection üzerinden manifest'leri (kustomize ile) cluster'a uygular ve Deployment'ı yeni imajla günceller (CD).
5. Kubernetes, **rolling update** ile pod'ları kesintisiz yeniler; probe'lar yeni pod'ların hazır olduğunu doğrular.
6. Sonuç doğrulanır: `kubectl get pods/svc`, uygulamaya erişim. Bir sonraki push tüm döngüyü otomatik tekrarlar.

Bu akış, DevOps yaşam döngüsünün **Code → Build → Test → Release → Deploy** kısmını canlı olarak gösterir; izleme (Monitor) ve geri bildirim ile döngü tamamlanır.

### 12.2 Sık karşılaşılan kavramsal hatalar
- **`latest` etiketine güvenmek:** Hangi sürümün çalıştığı belirsizleşir; sürümlü etiket kullanın.
- **Gizlileri koda yazmak:** Asla; secret variable / Key Vault / K8s Secret kullanın.
- **readiness/liveness karıştırmak:** readiness = trafiğe hazırlık, liveness = canlılık/yeniden başlatma.
- **Tek node'da kaynak sınırlarını unutmak:** HPA çok pod isteyince node kaynağı yetmeyebilir; `resources.requests` değerlerini ortamınıza göre ayarlayın.

### 12.3 Sonraki adımlar ve öğrenme yolu
- **Ortam bazlı dağıtım:** dev/test/prod ortamları, onay kapıları (approvals), environment'lar.
- **Otomatik test entegrasyonu:** birim/entegrasyon testlerini pipeline'a eklemek.
- **Gözlemlenebilirlik (observability):** Prometheus/Grafana ile metrik, merkezi loglama, izleme (tracing).
- **DevSecOps derinleştirme:** SAST/SCA/secret tarama task'larını ve image scanning'i pipeline'a eklemek.
- **GitOps:** Argo CD/Flux ile "Git'i tek doğruluk kaynağı" yapan dağıtım modeli.
- **Sertifikalar:** **AZ-400** (Designing and Implementing Microsoft DevOps Solutions) ve Kubernetes için **CKA/CKAD**.

### 12.4 Faydalı kaynaklar
- Azure DevOps: https://learn.microsoft.com/azure/devops/
- Kubernetes: https://kubernetes.io/docs/
- Docker: https://docs.docker.com/
- DORA araştırması: https://dora.dev/
- OWASP (uygulama güvenliği): https://owasp.org/

---

*Bu referans kitabı, kurs ajandasındaki tüm başlıkların kavramsal karşılığını içerir. Uygulama adımları için Lab Kılavuzu'na, kendinizi sınamak için Quizler ve Seviye Tespit Sınavı'na bakın.*
