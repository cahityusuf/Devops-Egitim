# 2 Günlük DevOps Kursu — Eğitmen Planı

**Hedef kitle:** DevOps / CI-CD'ye yeni başlayanlar (Git ve temel terminal bilgisi olan)
**Uygulama platformu:** Azure DevOps
**Bitiş hedefi:** Daha önce Kubernetes kursu için hazırlanan **k8s-playground** projesini Azure DevOps'a taşıyıp, bir CI/CD pipeline ile **tek-node bare-metal Kubernetes cluster** üzerinde yayınlamak.
**Süre:** 2 tam gün (09:00–17:00), her gün ~6 saat etkin eğitim + molalar.

---

## 1. Kursun Genel Amacı

Kursun sonunda katılımcılar:

1. DevOps kültürünün ne olduğunu, neden ortaya çıktığını ve hangi sorunları çözdüğünü açıklayabilecek.
2. CI/CD (Sürekli Entegrasyon / Sürekli Teslimat) kavramlarını ve sağladığı faydaları anlayacak.
3. Azure DevOps'un beş ana servisini (Boards, Repos, Pipelines, Artifacts, Test Plans) kullanabilecek.
4. Bir projeyi Azure Repos'a (Git) taşıyabilecek.
5. Container ve Kubernetes temel kavramlarını öğrenecek.
6. Uçtan uca bir pipeline kurarak bir uygulamayı (k8s-playground) Docker imajına paketleyip Kubernetes cluster'a otomatik deploy edebilecek.

> **Öğretim yaklaşımı:** Her teori bloğunu hemen ardından gelen küçük bir lab ile pekiştir. "Anlat → Göster → Yaptır" döngüsünü uygula. Başlangıç seviyesi olduğu için her komutun *neden* çalıştırıldığını açıkla.

---

## 2. Ön Koşullar ve Hazırlık (Eğitmen Kontrol Listesi)

Kurstan **önce** hazır olması gerekenler:

| # | Madde | Açıklama |
|---|-------|----------|
| 1 | Azure DevOps organizasyonu | Eğitmen hesabı + katılımcılar için davet/erişim (dev.azure.com) |
| 2 | Microsoft / Azure DevOps hesapları | Her katılımcı giriş yapabilmeli |
| 3 | k8s-playground projesi | Yerel kopya hazır; Dockerfile ve K8s manifest dosyaları içeriyor olmalı |
| 4 | Git | Her makinede kurulu (`git --version`) |
| 5 | Docker Desktop / Docker Engine | İmaj build/test için |
| 6 | kubectl | Cluster ile konuşmak için kurulu |
| 7 | Bare-metal tek-node cluster | Erişilebilir, `kubectl get nodes` çalışıyor; kubeconfig hazır |
| 8 | Container registry | Docker Hub veya Azure Container Registry (ACR) hesabı |
| 9 | Self-hosted agent makinesi | Cluster'a ağ erişimi olan bir makine (genelde cluster'ın kendisi veya aynı ağdaki bir VM) |

> **Neden self-hosted agent?** Cluster özel bir bare-metal makinede olduğu için Microsoft'un bulut (hosted) agent'ları ona doğrudan erişemez. Bu yüzden cluster ile aynı ağda çalışan, kubectl'in kurulu olduğu bir **self-hosted agent** kullanacağız.

---

## 3. İki Günün Kuş Bakışı

| | 1. GÜN — Temeller & Azure DevOps | 2. GÜN — Container, Pipeline & Deployment |
|---|---|---|
| **Sabah** | DevOps kültürü, SDLC, CI/CD teorisi, **DevSecOps** | Docker temelleri + imaj build labı |
| **Öğleden sonra** | Azure DevOps tanıtımı, Boards labı, Repos'a proje taşıma | Kubernetes temelleri, Azure Pipelines, uçtan uca deploy labı |
| **Çıktı** | k8s-playground Azure Repos'ta | k8s-playground cluster'da yayında 🎉 |

---

## 4. BİRİNCİ GÜN — Ayrıntılı Akış

### 09:00 – 09:30 · Açılış ve Ortam Kontrolü
- Tanışma, kursun hedefleri ve günlük akış.
- Beklentilerin toplanması (kısa tur).
- Ortam kontrolü: herkes `git --version`, `docker --version`, `kubectl version --client` çalıştırsın.
- Azure DevOps'a giriş kontrolü.

### 09:30 – 10:30 · DevOps Nedir? (Teori)
- Geleneksel "duvar üstünden atma" modeli (Dev vs Ops) ve sorunları.
- DevOps'un tanımı: kültür + süreç + araçlar.
- **CALMS** çerçevesi: Culture, Automation, Lean, Measurement, Sharing.
- **DORA metrikleri:** Deployment Frequency, Lead Time, MTTR, Change Failure Rate.
- DevOps yaşam döngüsü (sonsuzluk döngüsü): Plan → Code → Build → Test → Release → Deploy → Operate → Monitor.

### 10:30 – 10:45 · ☕ Mola

### 10:45 – 11:30 · Yazılım Yaşam Döngüsü ve CI/CD Teorisi
- SDLC kısa özeti, Agile/Scrum'a kısa değinme (sprint, backlog, iş öğesi).
- **Continuous Integration (CI):** kod birleştirme, otomatik build & test, "kırık build" kültürü.
- **Continuous Delivery / Deployment (CD):** otomatik paketleme ve yayınlama; Delivery vs Deployment farkı.
- Pipeline kavramı: stage, job, step, artifact.
- Versiyon kontrol ve branching stratejilerine giriş (main, feature branch, pull request).

### 11:30 – 12:00 · DevSecOps'a Giriş (Teori)
- DevSecOps nedir, neden ortaya çıktı; "güvenlik herkesin işidir".
- **Shift-Left Security:** güvenliği yaşam döngüsünün en erken aşamasına taşımak.
- Güvenlik test türleri: **SAST, DAST, SCA, IAST**, image scanning, secret scanning, IaC scanning.
- Gizli (secret) yönetimi; tedarik zinciri güvenliği (base image, SBOM, imzalama).
- Threat modeling, least privilege, policy as code, güvenlik kapıları (gates).
- Azure DevOps'ta DevSecOps karşılığı (branch policy, pipeline güvenlik task'ları, Key Vault, Defender) → 2. günkü pipeline labında nereye eklenir.

> Bu başlığın tüm kavram detayları için **00_Katilimci_Referans_Kitabi.md → Bölüm 5** referans alınmalıdır.

### 12:00 – 13:00 · 🍽️ Öğle Arası

### 13:00 – 14:00 · Azure DevOps Tanıtımı + LAB 1
- Azure DevOps mimarisi: Organization → Project → Servisler.
- Beş ana servis: **Boards, Repos, Pipelines, Artifacts, Test Plans**.
- **LAB 1:** Organizasyon ve proje oluşturma, kullanıcı davet etme, servislerde gezinme.

### 14:00 – 15:00 · Azure Boards + LAB 2
- İş öğeleri: Epic, Feature, User Story, Task, Bug.
- Backlog, Sprint, Board (Kanban), iş akışı durumları.
- **LAB 2:** Bir backlog oluştur, k8s-playground için birkaç User Story/Task gir, board üzerinde taşı.

### 15:00 – 15:15 · ☕ Mola

### 15:15 – 16:30 · Git + Azure Repos + LAB 3
- Git hızlı tazeleme: clone, add, commit, push, pull, branch, merge.
- Azure Repos: repo oluşturma, kimlik doğrulama (PAT / Git credential).
- **LAB 3 (kilit lab):** k8s-playground projesini Azure Repos'a taşı (push et).

### 16:30 – 17:00 · Gün Özeti
- Günün özeti, kısa quiz (5 soru), soru-cevap.
- 2. güne köprü: "Yarın bu kodu çalışır bir imaja çevirip cluster'a göndereceğiz."

---

## 5. İKİNCİ GÜN — Ayrıntılı Akış

### 09:00 – 09:30 · 1. Gün Tekrarı
- Hızlı tekrar, dünkü quiz cevapları.
- Günün hedefi: "Repo'daki koddan → çalışan deployment'a."

### 09:30 – 10:30 · Container ve Docker Temelleri (Teori)
- Container nedir? Sanal makine vs container farkı.
- Image vs Container; katmanlı (layer) yapı.
- Dockerfile anatomisi: FROM, WORKDIR, COPY, RUN, EXPOSE, CMD/ENTRYPOINT.
- Registry kavramı: Docker Hub, Azure Container Registry.

### 10:30 – 10:45 · ☕ Mola

### 10:45 – 12:00 · LAB 4 — Docker İmajı Build & Test
- k8s-playground'daki Dockerfile'ı birlikte inceleme.
- `docker build`, `docker images`, `docker run`, lokal test.
- İmajı registry'ye push (`docker tag` + `docker push`).

### 12:00 – 13:00 · 🍽️ Öğle Arası

### 13:00 – 14:00 · Kubernetes Temelleri (Teori)
- Kubernetes neden var? Orkestrasyon ihtiyacı.
- Temel nesneler: Pod, ReplicaSet, Deployment, Service, Namespace, ConfigMap/Secret (giriş).
- Tek-node bare-metal cluster mimarisi: control-plane + worker aynı makinede.
- `kubectl` ve kubeconfig mantığı.
- k8s-playground manifest dosyalarının (deployment.yaml, service.yaml) incelenmesi.

### 14:00 – 15:00 · Azure Pipelines (Teori + Hazırlık)
- Pipeline türleri: Classic (UI) vs YAML; neden YAML.
- YAML pipeline yapısı: trigger, pool, stages → jobs → steps, tasks.
- **Self-hosted agent** nedir ve neden gerekli (bare-metal cluster'a erişim).
- **Service connection** kavramı: Container Registry ve Kubernetes bağlantıları.

### 15:00 – 15:15 · ☕ Mola

### 15:15 – 16:45 · LAB 5 — Uçtan Uca CI/CD (Kursun Doruk Noktası)
1. Self-hosted agent kurulumu (cluster ile aynı ağdaki makinede).
2. Service connection'lar: Docker registry + Kubernetes (kubeconfig/service account).
3. **CI aşaması:** kodu çek → Docker imajı build et → registry'ye push.
4. **CD aşaması:** self-hosted agent üzerinden `kubectl apply` ile manifest'leri cluster'a uygula.
5. Doğrulama: `kubectl get pods/svc`, uygulamaya tarayıcıdan erişim.
6. Küçük bir kod değişikliği yapıp push → pipeline'ın otomatik tetiklenip yeni sürümü yayınladığını izleme.

### 16:45 – 17:00 · Kapanış
- Tüm akışın özeti (kod → repo → build → registry → cluster).
- Sık karşılaşılan hatalar ve sorun giderme.
- İleri konular ve kaynak önerileri, sertifika yolu (AZ-400 vb.).
- Geri bildirim ve kapanış.

---

## 6. Değerlendirme

- **Günlük quiz** (her gün sonunda 5 soru) — bilgi pekiştirme.
- **Lab tamamlama** — her katılımcının kendi pipeline'ını çalıştırması.
- **Final başarı kriteri:** k8s-playground'ın cluster'da çalışır halde yayınlanması ve bir kod değişikliğinin otomatik deploy edilmesi.

---

## 7. Kaynaklar

- Azure DevOps dokümantasyonu: https://learn.microsoft.com/azure/devops/
- Kubernetes dokümantasyonu: https://kubernetes.io/docs/
- Docker dokümantasyonu: https://docs.docker.com/
- DORA / DevOps araştırması: https://dora.dev/
- Sertifika: **AZ-400 Designing and Implementing Microsoft DevOps Solutions**

---

> Lab adımlarının komut düzeyinde detayı için **02_Lab_Kilavuzu.md** dosyasına bakın.
