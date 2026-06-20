<div class="cover">

# Azure DevOps

### Project Settings & Repositories Rehberi

<p class="cover-sub">Proje ayarları menüsünün tüm bölümleri ve <strong>Repositories</strong> altındaki dört sekmenin — <strong>Settings · Policies · Security · Approvals and checks</strong> — kapsamlı açıklaması.</p>

<p class="cover-meta">Eğitmen Referansı · Azure DevOps Services</p>

</div>

<div class="page-break"></div>

## İçindekiler

1. Bu Doküman Hakkında
2. Project Settings Nedir?
3. Project Settings Menüleri (Özet Tur)
4. Repositories'e Genel Bakış — Dört Sekme
5. Sekme 1 — Settings (Depo Davranışı)
6. Sekme 2 — Policies (Push / Merge Kuralları)
7. Sekme 3 — Security (İzinler)
8. Sekme 4 — Approvals and checks (Kaynak Kapıları)
9. Kurs İçin Öncelik ve Pratik Öneriler

<div class="page-break"></div>

## 1. Bu Doküman Hakkında

Bu rehber, bir Azure DevOps projesindeki **Project Settings** (Proje Ayarları) ekranını ve özellikle CI/CD kursunda en çok kullanılan **Repositories** bölümünü ayrıntılı açıklar. Amaç; her menünün *ne işe yaradığını*, *ne zaman kullanılacağını* ve *kursta hangi öncelikte ele alınacağını* tek kaynakta toplamaktır.

> **Org Settings vs Project Settings:** *Organization Settings* tüm organizasyonu (faturalama, kullanıcılar, tüm projeler) yönetir. *Project Settings* yalnızca **içinde bulunduğun projeyi** yönetir. Bu doküman Project Settings'i anlatır.

<div class="page-break"></div>

## 2. Project Settings Nedir?

Tek bir projeye ait **tüm yapılandırmanın** merkezi. Sol menü mantıksal gruplara ayrılır:

- **General** — proje kimliği, takımlar, izinler, bildirimler.
- **Boards** — iş takibi (sprint, alan, GitHub bağlantısı).
- **Pipelines** — CI/CD altyapısı (agent, paralellik, service connection).
- **Repos** — kod depoları ve depo politikaları.
- **Artifacts** — paket feed depolaması.
- **Test** — test sonuçları retention.

Bu ekrana proje içinde sol-alttaki **⚙️ (dişli)** ikonundan ulaşılır.

<div class="page-break"></div>

## 3. Project Settings Menüleri (Özet Tur)

### General

| Menü | Amaç |
|---|---|
| **Overview** | Proje adı/açıklaması, **Process** (Agile/Scrum/CMMI/Basic), yöneticiler, servis aç/kapat |
| **Teams** | Proje içi takımlar; her takımın kendi backlog/board/sprint'i |
| **Permissions** | Güvenlik grupları (Administrators/Contributors/Readers) ve izinler |
| **Notifications** | Proje düzeyinde e-posta bildirim kuralları |
| **Service hooks** | Dış sistem entegrasyonu (Slack/Teams/webhook/Jenkins) |
| **Dashboards** | Dashboard oluşturma ayarları/izinleri |

### Boards

| Menü | Amaç |
|---|---|
| **Project configuration** | Proje geneli Sprint (Iterations) ve Alan (Areas) yapısı |
| **Team configuration** | Takım bazında alan/sprint, çalışma günleri, backlog seviyeleri |
| **GitHub connections** | Projeyi GitHub depolarına bağlama (kod ↔ iş takibi köprüsü) |

### Pipelines — *kursun kalbi*

| Menü | Amaç |
|---|---|
| ⭐ **Agent pools** | İşleri çalıştıran makineler: Microsoft-hosted vs self-hosted. `pool:` buraya işaret eder |
| ⭐ **Parallel jobs** | Aynı anda kaç iş paralel çalışır. *Yeni ücretsiz hesapta 0 → grant başvurusu şart* |
| ⭐ **Service connections** | Dış servis kimlik doğrulaması: Docker Registry, Kubernetes, Azure, GitHub… `denied` kaynağı |
| **Settings** | Pipeline güvenlik/davranışı (kim oluşturur, OAuth token, job scope) |
| **Test management** | Test çalıştırma sonuçları |
| **Release retention** | Klasik Release kayıt saklama süresi |
| **XAML build services** | Eski (legacy) XAML build — kullanılmıyor |

### Repos / Artifacts / Test

| Menü | Amaç |
|---|---|
| **Repositories** | Depoları yönet: politika, izin, branch koruma (bu dokümanın ana konusu) |
| **Storage** | Azure Artifacts paket feed depolama kullanımı/retention |
| **Retention (Test)** | Test sonuçlarının saklanma politikası |

<div class="page-break"></div>

## 4. Repositories'e Genel Bakış — Dört Sekme

Repos › **Repositories** › bir depo seç (CSB) → üstte **dört sekme** açılır. Her biri **o depoya özel** yapılandırmadır:

| Sekme | Konu | Ne zaman / saat |
|---|---|---|
| **Settings** | Depo davranışı, PR varsayılanları, gelişmiş güvenlik | Kurulum anında |
| **Policies** | Push & merge kuralları, **branch koruma** | *Push / merge anında* |
| **Security** | Grup/kullanıcı izinleri, pipeline & git-ref izinleri | Erişim yönetimi |
| **Approvals and checks** | Depoyu *korunan kaynak* olarak kullanan pipeline kapıları | Deploy anında |

<div class="page-break"></div>

## 5. Sekme 1 — Settings (Depo Davranışı)

### Advanced Security (ücretli)

GitHub Advanced Security for Azure DevOps — aktif geliştirici başına faturalanır. Öğrenme ortamında **kapalı** tut.

| Plan | Ne yapar | Örnek |
|---|---|---|
| **Secret Protection plan** | Koda sızmış sır/token/anahtarı tarar (*Secret alerts*) ve sırrı **push anında** engeller (*Push protections*) | Bir geliştirici yanlışlıkla `appsettings.json`'a AWS erişim anahtarı yazıp push ederse, push protection açıksa push **reddedilir** ve uyarı açılır |
| **Code Security plan** | Zafiyetli bağımlılıkları (*Dependency alerts*), kod açıklarını statik analizle (*CodeQL alerts*) bulur; kendi tarama aracını da bağlayabilirsin | Projedeki `Newtonsoft.Json` eski sürümünde bilinen bir zafiyet çıkınca otomatik uyarı düşer; CodeQL bir SQL injection desenini işaretler |

### Repository Settings

| Ayar | Ne yapar | Örnek |
|---|---|---|
| **Forks** | Kullanıcının deponun bağımsız kopyasını **kendi alanında** oluşturmasına izin verir; doğrudan yazma yetkisi olmayanlar fork üzerinden PR açar | Dış katkıcı `CSB`'yi fork'lar, kendi kopyasında geliştirir, PR ile katkı gönderir; orijinale yazma izni gerekmez |
| **Commit mention linking** | Commit mesajındaki `#123` ifadesini ilgili iş öğesine **bağlar** (durumunu değiştirmez) | `git commit -m "Buton rengi düzeltildi #57"` → commit, #57 iş öğesine iliştirilir; iş öğesinde "Development" altında görünür |
| **Commit mention work item resolution** | `Fixes/Closes #123` anahtar kelimeleriyle iş öğesini **otomatik kapatır** | `git commit -m "Fixes #57"` push'lanınca #57 otomatik *Done/Closed* olur — elle kapatmaya gerek kalmaz |
| **Work item transition preferences** | PR'ı tamamlarken iş öğesini hangi duruma taşıyacağın tercihini **hatırlar** | İlk PR'da "Resolve as Fixed" seçersin; sonraki PR'larda bu seçim otomatik işaretli gelir |
| **Permissions management** | Kullanıcının **kendi oluşturduğu** branch üzerinde başkalarına izin atamasına olanak tanır | `feature/login` branch'ini açan geliştirici, takım arkadaşına o branch'e push izni verebilir |
| **Strict Vote Mode** | PR'da onay/oy verebilmek için *Contribute* iznini **zorunlu** kılar; salt-okur kişiler oy veremez | *Readers* grubundaki biri PR'a "Approve" basamaz; yalnız *Contributors* basabilir |
| **Inherit PR creation mode** | Yeni PR varsayılanlarını (taslak / auto-complete) **projeden miras** alır | Proje "PR'lar taslak açılsın" diyorsa bu depo da öyle davranır; kapatırsan depoya özel ayar verirsin |
| → **Create PRs as draft by default** | Yeni PR'lar **taslak (draft)** açılır; reviewer atanmaz, hazır olunca "ready" yapılır | Yarım işi erken paylaşmak için: PR draft açılır, CI koşar ama kimseye onay isteği gitmez |
| → **Set PRs to auto-complete on creation** | PR açılırken "tüm policy'ler geçince **otomatik merge et**" kutusu işaretli gelir | PR aç → reviewer onayı + build geçince sen tıklamadan otomatik merge olur |
| **Include PR ID in completion commit title** | PR merge edilince oluşan commit başlığına **PR numarasını** ekler | Merge commit'i: `Merged PR 42: Login hatası düzeltildi` → geçmişte hangi commit hangi PR'dan gelmiş izlenir |

### Disable Repository

Depoyu erişime kapatır (build/PR durur) ama keşfedilebilir kalır (uyarı rozetiyle). Arşivleme yerine geçici durdurma için.

### Searchable Branches

Kod araması varsayılan olarak yalnız **default branch**'te çalışır; buradan en fazla **5 ek branch** eklenebilir.

<div class="page-break"></div>

## 6. Sekme 2 — Policies (Push / Merge Kuralları)

### Repository Policies (push anında, tüm depo)

Hepsi varsayılan **Off**. Açıldığında ilgili push'u **reddeder**.

| Politika | Engellediği şey | Örnek |
|---|---|---|
| **Commit author email validation** | Yazar e-postası belirtilen desen(ler)e **uymayan** commit'lerin push'unu reddeder | Desen `*@sirket.com` → `kisisel@gmail.com` ile atılan commit reddedilir (kurumsal kimlik zorunlu olur) |
| **File path validation** | Belirtilen yol desenine **uyan** dosya ekleyen push'u reddeder | Desen `**/*.env` → yanlışlıkla eklenen `config/prod.env` durdurulur (sır sızıntısı baştan önlenir) |
| **Case enforcement** | Var olan bir öğeyle yalnız **harf büyüklüğü** farklı dosya/klasör/branch eklemeyi engeller | Repo'da `README.md` varken `Readme.md` push'u reddedilir (Windows/macOS'ta dosya çakışması önlenir) |
| **Reserved names** | Platformda **rezerve isim** veya geçersiz karakter içeren öğeyi engeller | `CON`, `PRN`, `aux.txt` ya da `rapor?.txt` gibi Windows'ta yasak adlar reddedilir |
| **Maximum path length** | Belirlenen uzunluğu **aşan** dosya yollarını engeller | Limit 248 karakter → çok derin `a/b/c/.../dosya.cs` (260 krk.) reddedilir (klon hatası önlenir) |
| **Maximum file size** | Limit **üstü** yeni/değişen dosya içeren push'u reddeder | Limit 10 MB → 200 MB'lık `tanitim.mp4` durdurulur (repo şişmez; büyük dosya Git LFS'e yönlendirilir) |

### Branch Policies (merge anında — *CI/CD'nin kalbi*)

`main` gibi branch'leri **merge öncesi** koşullarla korur. Branch'e tıklayınca açılan başlıca kurallar:

- **Require a minimum number of reviewers** — Merge için en az N onay şartı koyar; "yazar kendi PR'ını onaylayamaz" ve "yeni push onayları sıfırlasın" seçenekleriyle. *Örnek:* min. 2 onay → tek kişi kendi kodunu tek başına merge edemez.
- **Check for linked work items** — PR en az bir iş öğesine bağlı olmadan merge'i engeller. *Örnek:* iş öğesi bağlanmamış PR'da **Complete** butonu kilitli kalır → her değişiklik bir talebe izlenir.
- **Check for comment resolution** — Tüm PR yorumları "resolved" olmadan merge'i engeller. *Örnek:* reviewer'ın "burada null kontrolü eksik" yorumu açık kaldıkça merge olmaz.
- **Limit merge types** — İzin verilen birleştirme türünü kısıtlar (squash / rebase / merge commit). *Örnek:* yalnız **Squash** → her PR `main`'e tek temiz commit olarak iner, geçmiş sade kalır.
- **Build Validation** ⭐ — Merge'den önce seçtiğin pipeline'ı çalıştırır; başarısızsa **Complete** kilitlenir. *Örnek:* PR açılır → CI testleri koşar → kırmızıysa merge butonu devre dışı kalır.
- **Status checks** — Dış servislerin (ör. SonarQube, üçüncü-taraf tarama) gönderdiği durum başarılı olmadan merge'i engeller. *Örnek:* kod kalite taraması "fail" dönerse merge yapılamaz.
- **Automatically included reviewers** — Belirli dosya/yolları değiştiren PR'lara otomatik zorunlu reviewer ekler. *Örnek:* `**/*.sql` değişen bir PR'a DBA otomatik reviewer olarak eklenir.

<div class="note" markdown="1">

**Eğitmen notu:** Branch policy olmadan `main` korumasızdır — herkes doğrudan push edebilir. Build Validation + min. reviewer, profesyonel ekiplerin olmazsa olmazıdır. Modül 5'teki "test gate" kavramının repo tarafındaki karşılığıdır.

</div>

<div class="page-break"></div>

## 7. Sekme 3 — Security (İzinler)

Depoya kimin ne yapabileceğini grup ve kullanıcı bazında belirler.

**Gruplar:** Build Administrators · Contributors · Project Administrators · Readers
**Kullanıcılar:** kişiler + **Build Service** kimliği (← pipeline'ın depoya erişmek için kullandığı hesap).

### Önemli izin satırları

| İzin | Ne yapar | Örnek |
|---|---|---|
| Read | Depoyu okuma ve klonlama | `git clone` ve PR'ları görüntüleme yapabilir |
| Contribute | Branch'e commit'leme ve push | `git push origin feature/login` çalışır |
| Contribute to pull requests | PR açma, yorum yazma, oy verme | Bir PR'a "Approve" / "Wait" oyu verebilir |
| Create branch / Create tag | Yeni branch ve etiket oluşturma | `git push origin v1.0` (etiket) yapabilir |
| **Force push (rewrite history)** | ⚠️ Geçmişi **yeniden yazma/silme** — `main`'de Deny olmalı | `git push --force` ile `main`'in son commit'lerini silmeye çalışmak; Deny ise reddedilir |
| **Delete or disable repository** | ⚠️ Depoyu **silme** veya devre dışı bırakma | Yanlışlıkla tüm `CSB` deposunu silmek — sadece admin'de açık olmalı |
| **Edit policies** | ⚠️ Branch **politikalarını** değiştirme | Birinin gizlice "min. reviewer" kuralını kaldırıp korumayı zayıflatması |
| **Manage permissions** | ⚠️ Başkalarının **izinlerini** değiştirme | Kendine yetki yükseltme riski — yalnız admin'de |
| Manage notes / Remove others' locks / Rename repository | İleri/nadir işlemler | Başkasının koyduğu branch kilidini açma; depoyu yeniden adlandırma |

**Değerler:** `Allow` · `Deny` · `Not set` · `Allow (inherited)`. *inherited* = üst gruptan miras. **Deny her zaman Allow'u ezer.**

### Pipeline permissions

Hangi **YAML pipeline'larının** bu depoya *kaynak (resource)* olarak erişebileceğini belirler. "No permitted pipelines" = henüz açık yetki yok; **klasik** pipeline'lar serbesttir, yalnız bu repodaki YAML pipeline'lar listelenir.

### Git refs permissions

`All Tags` / `All Branches` / `main` bazında **ince izin**. Örnek: yalnız belirli kişiye `main`'e force-push, veya bir branch'i kilitleme.

<div class="page-break"></div>

## 8. Sekme 4 — Approvals and checks (Kaynak Kapıları)

Depoyu **korunan kaynak (protected resource)** olarak kullanan pipeline'lara **kapı (gate/check)** koyar. *Değişiklikler anında, mevcut ve yeni tüm pipeline'lara etki eder.*

| Check | Ne yapar | Örnek |
|---|---|---|
| **Approvals** | Kaynağı kullanan deploy'u, belirli kişilerin **manuel onayına** bağlar | Prod deploy'u başlamadan ekip liderinden "Approve" beklenir; o tıklamadan pipeline ilerlemez |
| **Branch control** | Kaynağa yalnız **izinli branch'lerden** erişime izin verir | Sadece `refs/heads/main`'den deploy'a izin; `feature/*` denerse pipeline kaynakta durdurulur |
| **Business Hours** | Deploy'un yalnız **belirlenen zaman aralığında** başlamasına izin verir | Cuma 17:00'den sonra deploy engellenir → hafta sonu nöbeti riskini azaltır |
| *Invoke REST API / Azure Function* | Dış bir sistemden **koşul doğrular** | Harici change-management sistemi "onaylı" dönerse devam, dönmezse bekletir |
| *Evaluate artifact* | Artifact'ı bir **politika kuralına** (Rego) göre değerlendirir | İmzasız veya etiketsiz konteyner imajı reddedilir |
| *Required template* | Pipeline'ın **onaylı bir şablondan** türemesini zorunlu kılar | Güvenlik ekibinin şablonunu kullanmayan pipeline kaynağa erişemez |
| *Exclusive lock* | Kaynağı aynı anda **tek pipeline'a** tahsis eder | İki deploy çakışmasın diye ikincisi sıraya alınır |

<div class="note" markdown="1">

**Bağlam:** Aynı "Approvals and checks" mekanizması **Service connections** ve **Environments** için de vardır. Production deploy'unu onaya/saate/branch'e bağlamanın standart yoludur — Modül 6'daki "Environment + Approval" kavramının genel hâli.

</div>

<div class="page-break"></div>

## 9. Kurs İçin Öncelik ve Pratik Öneriler

| Öncelik | Konu | Neden |
|---|---|---|
| ⭐⭐⭐ | **Policies › Branch Policies (Build Validation)** | PR'da otomatik test; CI'ın merge kapısı |
| ⭐⭐⭐ | **Pipelines › Service connections** | Registry + K8s kimlik; `denied` kaynağı |
| ⭐⭐⭐ | **Pipelines › Parallel jobs** | Ücretsiz hesabı bloke eden #1 tuzak |
| ⭐⭐ | **Security (Force push / izinler)** | `main` koruması, build service kimliği |
| ⭐⭐ | **Settings › PR varsayılanları** | Taslak PR, auto-complete, iş öğesi bağlama |
| ⭐ | **Approvals and checks** | İleri seviye yönetişim (deploy kapıları) |
| — | **Advanced Security, XAML, Repository Policies** | Ücretli / nadir / ileri |

### Önerilen mini-lab akışı
1. `main`'e **branch policy** ekle → min. 1 reviewer + **Build Validation**.
2. Doğrudan `main`'e push dene → reddedilir, PR şart koşulur.
3. PR aç → pipeline otomatik koşar; testler geçmeden **Complete** butonu kilitli kalır.
4. Testleri geçir → merge serbest. *CI'ın koruma değeri canlı görülür.*
