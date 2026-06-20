<div class="cover">

# Azure DevOps Pipelines ile CI/CD

### Eğitmen Dokümanı · Uygulamalı Kurs

<p class="cover-sub">Tek bir ASP.NET Core MVC uygulamasını <strong>kod → build → test → Docker image → registry → Kubernetes</strong> zincirinden geçirerek CI/CD'nin tüm yapı taşlarını öğretir.</p>

<p class="cover-meta">Örnek proje: <code>Example-Project</code> · .NET 8 (LTS) · Docker · Kubernetes</p>

</div>

<div class="page-break"></div>

## İçindekiler

1. Kurs Hakkında ve Pedagojik Yaklaşım
2. Modül 1 — CI/CD Temelleri
3. Modül 2 — YAML Pipeline Anatomisi
4. Modül 3 — Docker ve Container Registry
5. Modül 4 — Sırlar (Secrets) ve Güvenlik
6. Modül 5 — Çok Aşamalı (Multi-stage) Pipeline
7. Modül 6 — Kubernetes'e Deploy
8. Modül 7 — Tekrar Kullanım, Cache, Matrix
9. Capstone Projesi
10. Örnek Proje Referansı
11. Ek A — "denied" Hatası Vaka Çalışması

<div class="page-break"></div>

## 1. Kurs Hakkında ve Pedagojik Yaklaşım

Bu kurs, CI/CD'yi soyut anlatım yerine **tek bir gerçek uygulama** üzerinden öğretir. Öğrenci her modülde aynı projeyi (`Example-Project`) biraz daha büyütür; kurs sonunda elinde production'a benzeyen, uçtan uca otomatik bir pipeline olur.

**Altın kural — "bozuk → düzelt":** Her modülde, çözümü vermeden önce öğrenciye bilerek bozuk bir pipeline verilir. Öğrenci log'u okur, kök nedeni bulur, düzeltir. CI/CD'de asıl beceri yeşil tik almak değil, **hata ayıklamaktır.**

> **Eğitmen notu:** Bu dokümandaki her modül şu kalıbı izler: *Senaryo → Çalışan Örnek → Anlatım Noktaları → Bozuk-Düzelt Alıştırması.* Alıştırmaların cevap anahtarı her bölümün sonundadır.

<div class="page-break"></div>

## 2. Modül 1 — CI/CD Temelleri

**Amaç:** "Neden pipeline?" sorusunu cevaplamak.

- **CI/CD nedir, neyi çözer:** Manuel build/deploy'un acıları (insan hatası, "benim makinemde çalışıyordu", yavaş geri bildirim).
- **Azure DevOps'un 5 bileşeni:** Boards / Repos / **Pipelines** / Artifacts / Test Plans.
- **Agent kavramı:** Microsoft-hosted (`vmImage: ubuntu-latest`) vs self-hosted fark.
- **Lab:** Boş bir repoya ilk "Hello World" pipeline'ı bağlamak.

```yaml
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - script: echo "Merhaba CI/CD"
    displayName: 'İlk adım'
```

<div class="page-break"></div>

## 3. Modül 2 — YAML Pipeline Anatomisi

**Senaryo:** "Pipeline'ın iskeletini tanıyalım — ne zaman, nerede, ne çalışır?"

### Çalışan örnek

```yaml
# Ne zaman çalışır?
trigger:
  branches:
    include:
      - main
      - release/*
  paths:
    include:
      - src/*          # sadece kod değişince
    exclude:
      - docs/*         # döküman değişince boşuna çalışma
      - README.md

# Pull request açılınca da çalışsın
pr:
  branches:
    include:
      - main

# Nerede çalışır?
pool:
  vmImage: ubuntu-latest

# Tekrar eden değerler tek yerden
variables:
  buildConfiguration: 'Release'
  imageName: 'example-project'

# Ne çalışır?
steps:
  - script: echo "Build #$(Build.BuildId) — branch: $(Build.SourceBranchName)"
    displayName: 'Ortam bilgisi'

  - script: |
      echo "Yapılandırma: $(buildConfiguration)"
      echo "Image adı   : $(imageName)"
    displayName: 'Değişkenleri yazdır'
```

### Anlatım noktaları

- **3 soru = 3 anahtar:** `trigger` (ne zaman) → `pool` (nerede) → `steps` (ne).
- **İki tür değişken:** hazır olanlar (`$(Build.BuildId)`, `$(Build.SourceBranchName)`) ve senin tanımladıkların (`$(imageName)`).
- `paths` filtresi neden önemli: dökümana her dokunuşta build başlatmak para/zaman israfı.
- `displayName` her step'e yazılmalı → log okunabilirliği.
- `script: |` çok satırlı komut, `script:` tek satır.

<div class="exercise">

### 🔧 Bozuk → Düzelt

**Problem:** "Bu pipeline README değişince bile çalışıyor, build dakikalarımız bitiyor. Neden?"

```yaml
trigger:
  branches:
    include:
      - main
# paths filtresi YOK → her dosya değişikliği tetikliyor
```

**Çözüm:** `paths.exclude` bloğunu ekleyip dökümanları kapsam dışına almak. Öğrenci "tetiklenme kapsamı" kavramını yaşayarak öğrenir.

</div>

<div class="page-break"></div>

## 4. Modül 3 — Docker ve Container Registry

**Senaryo:** "İmajımızı build edip Docker Hub'a yollayalım." Bu modülün yıldızı `denied` hatasıdır.

### Çalışan örnek

```yaml
trigger:
  - main

pool:
  vmImage: ubuntu-latest

variables:
  dockerRegistryServiceConnection: 'cahityusuf-container'
  imageRepository: 'cahityusuf/example-project'   # <-- namespace/repo
  tag: '$(Build.BuildId)'

steps:
  - task: Docker@2
    displayName: 'Build ve Push (tek task)'
    inputs:
      containerRegistry: $(dockerRegistryServiceConnection)
      repository: $(imageRepository)
      command: 'buildAndPush'
      Dockerfile: '**/Dockerfile'
      tags: |
        $(tag)
        latest
```

### Anlatım noktaları

- **İmaj adının anatomisi:** `registry / namespace / repo : tag` → `docker.io/cahityusuf/example-project:42`.
- **`library/` tuzağı:** namespace yazmazsan Docker `library/` (resmi imajlar) varsayar → yetkin yok.
- `buildAndPush` = `build` + `push` tek adımda; ayrı yazmak ne zaman gerekir (arada test/scan veya build-arg varsa).
- **Tag stratejisi:** `latest` tek başına neden tehlikeli (hangi sürüm prod'da belli değil) → `$(Build.BuildId)` veya commit SHA ile izlenebilirlik.
- Service connection = registry kimlik doğrulaması (PAT burada devreye girer).

<div class="exercise">

### 🔧 Bozuk → Düzelt (altın alıştırma)

**Problem:** Öğrenciye bilerek bu hatalı satır verilir, çalıştırılır, log okutulur:

```yaml
    repository: 'example-project'   # namespace eksik!
```

Log çıktısı:

```text
The push refers to repository [docker.io/library/example-project]
denied: requested access to the resource is denied
```

**Sınıfa sor:** "İmaj neden `library/`'ye gitti? `denied` neyin sonucu?"

**Çözüm:** `repository: 'cahityusuf/example-project'`. Logdan kök-neden bulma refleksi kazandırır.

</div>

<div class="page-break"></div>

## 5. Modül 4 — Sırlar (Secrets) ve Güvenlik

**Senaryo:** "Şifreyi YAML'a yazmak neden felaket? Doğrusu nasıl?"

### Çalışan örnek

```yaml
variables:
  - group: 'docker-credentials'          # Pipelines > Library'de tanımlı grup
  - name: imageRepository
    value: 'cahityusuf/example-project'

steps:
  - script: |
      echo "Kullanıcı: $(dockerUser)"
      echo "Şifre    : $(dockerPassword)"   # secret olduğu için log'da *** çıkar
    displayName: 'Secret maskeleme demosu'
```

Daha ileri — **Azure Key Vault**'tan çekme:

```yaml
steps:
  - task: AzureKeyVault@2
    inputs:
      azureSubscription: 'azure-aboneligim'
      KeyVaultName: 'kurs-keyvault'
      SecretsFilter: 'dockerPassword'
```

### Anlatım noktaları

- **Secret variable** işaretlenince Azure log'da otomatik `***` maskeler — canlı göster.
- **Variable group vs Key Vault:** küçük ekip vs kurumsal/rotasyonlu sırlar.
- **Minimum yetki ilkesi:** PAT'a sadece gereken scope (örneğimizde Read & Write yeterli, admin değil).
- **Asla** sırrı komut satırı argümanı olarak verme (process listesinde / log'da sızar).

<div class="exercise">

### 🔧 Bozuk → Düzelt

**Problem:** "Güvenlik taraması pipeline'da düz şifre buldu."

```yaml
variables:
  dockerPassword: 'P@ssw0rd123'   # düz metin, repo'da herkese açık!
```

**Çözüm:** Değeri sil, `- group: 'docker-credentials'` ile secret gruba taşı. Bonus tartışma: bu şifre git geçmişine girdiyse ne yapmalı? (rotate et).

</div>

<div class="page-break"></div>

## 6. Modül 5 — Çok Aşamalı (Multi-stage) Pipeline

**Senaryo:** "Profesyonel akış: Build → Test → Deploy, her aşama bir öncekine bağlı."

### Çalışan örnek

```yaml
trigger:
  - main

pool:
  vmImage: ubuntu-latest

variables:
  imageRepository: 'cahityusuf/example-project'
  tag: '$(Build.BuildId)'

stages:
  - stage: Build
    displayName: 'İmajı üret'
    jobs:
      - job: BuildJob
        steps:
          - task: Docker@2
            inputs:
              containerRegistry: 'cahityusuf-container'
              repository: $(imageRepository)
              command: 'buildAndPush'
              Dockerfile: '**/Dockerfile'
              tags: $(tag)

  - stage: Test
    displayName: 'Testleri çalıştır'
    dependsOn: Build
    jobs:
      - job: TestJob
        steps:
          - script: echo "Birim testleri çalışıyor..."
            displayName: 'Testler'

  - stage: Deploy
    displayName: 'Yayına al'
    dependsOn: Test
    condition: succeeded()      # testler geçtiyse
    jobs:
      - deployment: DeployJob
        environment: 'production'
        strategy:
          runOnce:
            deploy:
              steps:
                - script: echo "$(imageRepository):$(tag) deploy ediliyor"
                  displayName: 'Deploy'
```

### Anlatım noktaları

- **Hiyerarşi:** `stages → jobs → steps` (görsel bir piramit çiz).
- `dependsOn` ile sıralama; olmazsa aşamalar **paralel** çalışır.
- `condition: succeeded()` → kalite kapısı; test düşerse deploy olmaz.
- `deployment` job'u, normal `job`'dan farkı: `environment` + deploy stratejisi (`runOnce`, ileride `canary`/`rolling`).
- Aşamalar arası dosya taşıma → publish/download artifact (kısaca tanıt).

<div class="exercise">

### 🔧 Bozuk → Düzelt

**Problem:** "Testler kırmızı ama yine de prod'a deploy oldu!"

```yaml
  - stage: Deploy
    dependsOn: Test
    condition: always()    # her durumda çalışır — TEHLİKE
```

**Çözüm:** `condition: succeeded()`. "always() ne zaman gerçekten gerekir?" diye tartıştır (örn. her zaman çalışacak temizlik/raporlama aşaması).

</div>

<div class="page-break"></div>

## 7. Modül 6 — Kubernetes'e Deploy

**Senaryo:** "`example-project` imajını gerçek bir cluster'a indirelim, onaylı (approval) kapıyla."

### Manifest (`k8s/deployment.yaml`)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: example-project
spec:
  replicas: 2
  selector:
    matchLabels:
      app: example-project
  template:
    metadata:
      labels:
        app: example-project
    spec:
      containers:
        - name: web
          image: cahityusuf/example-project   # tag pipeline'da basılacak
          ports:
            - containerPort: 8080
          readinessProbe:
            httpGet:
              path: /health
              port: 8080
```

### Deploy aşaması

```yaml
  - stage: Deploy
    dependsOn: Test
    condition: succeeded()
    jobs:
      - deployment: DeployToK8s
        environment: 'example-project-prod'   # onay buraya bağlanır
        strategy:
          runOnce:
            deploy:
              steps:
                - checkout: self
                - task: KubernetesManifest@1
                  displayName: 'Cluster’a uygula'
                  inputs:
                    action: 'deploy'
                    kubernetesServiceConnection: 'k8s-cluster'
                    namespace: 'example-project'
                    manifests: 'k8s/deployment.yaml'
                    containers: 'cahityusuf/example-project:$(tag)'   # doğru tag enjekte
```

### Anlatım noktaları

- **Kubernetes service connection** = cluster'a kimlik doğrulama (kubeconfig / service account).
- `containers:` input'u manifest'teki imajın tag'ini **pipeline'daki `$(tag)` ile değiştirir** — image-substitution kavramı.
- **Environment + Approval:** `Environments > production > Approvals` ile manuel onay kapısı; deploy bekler.
- `/health` probe'u (örnek projedeki `HealthController`) ile cluster pod'un sağlığını anlar.

<div class="exercise">

### 🔧 Bozuk → Düzelt (çok gerçekçi bug)

**Problem:** "Deploy yeşil ama cluster hâlâ eski sürümü çalıştırıyor."

Pipeline `:$(Build.BuildId)` push ediyor ama manifest `image: ...:latest` sabit ve `containers:` enjeksiyonu unutulmuş → cluster eski `latest`'i çekiyor.

**Çözüm:** `containers: 'cahityusuf/example-project:$(tag)'` ekle. Örnek projenin ana sayfasındaki **sürüm rozeti** sayesinde hangi sürümün yayında olduğu gözle görülür.

</div>

<div class="page-break"></div>

## 8. Modül 7 — Tekrar Kullanım, Cache, Matrix

**Senaryo:** "Aynı YAML'ı kopyala-yapıştır etmeyi bırak — şablonla, hızlandır, çoğalt."

### 1) Reusable template (`templates/docker-build.yml`)

```yaml
parameters:
  - name: repository
    type: string
  - name: tag
    type: string
    default: '$(Build.BuildId)'

steps:
  - task: Docker@2
    inputs:
      containerRegistry: 'cahityusuf-container'
      repository: ${{ parameters.repository }}
      command: 'buildAndPush'
      Dockerfile: '**/Dockerfile'
      tags: ${{ parameters.tag }}
```

Ana pipeline şablonu çağırır:

```yaml
steps:
  - template: templates/docker-build.yml
    parameters:
      repository: 'cahityusuf/example-project'
```

### 2) Cache (bağımlılıkları yeniden indirme)

```yaml
  - task: Cache@2
    inputs:
      key: 'nuget | "$(Agent.OS)" | **/*.csproj'
      path: '$(NUGET_PACKAGES)'
    displayName: 'NuGet cache'
```

### 3) Matrix (tek pipeline, çoklu sürüm)

```yaml
  - job: Test
    strategy:
      matrix:
        net8:
          sdkVersion: '8.0.x'
        net9:
          sdkVersion: '9.0.x'
    steps:
      - script: echo ".NET $(sdkVersion) ile test"
```

### Anlatım noktaları

- **İki söz dizimi farkı (kritik):**
  - `${{ parameters.x }}` → **derleme zamanı** (pipeline başlamadan çözülür; şablon/parametre).
  - `$(variable)` → **çalışma zamanı** (agent çalışırken çözülür).
- Template = DRY; 10 mikroservis aynı build mantığını paylaşır.
- Cache = build süresini dakikalardan saniyelere indirir.
- Matrix = aynı işi paralel varyasyonlarla.

<div class="exercise">

### 🔧 Bozuk → Düzelt

**Problem:** "Template parametresi bir türlü yerine geçmiyor, `${{ parameters.repository }}` düz metin gibi davranıyor."

```yaml
      repository: $(parameters.repository)   # YANLIŞ söz dizimi
```

**Çözüm:** `${{ parameters.repository }}`. Derleme-zamanı vs çalışma-zamanı ifadelerini somutlaştırır (kursun en sık karıştırılan konusu).

</div>

<div class="page-break"></div>

## 9. Capstone Projesi

**Tek cümlelik hedef:** *"Bir uygulamayı Repos'tan → build → test → Docker image → registry → Kubernetes'e otomatik deploy et, üstüne manuel onay kapısı koy."*

Bu, Modül 3–7'nin hepsini tek pipeline'da birleştirir:

| Adım | Modül | Çıktı |
|---|---|---|
| Build & test | M5 | yeşil testler |
| Image build + push (sürüm enjekte) | M3, M7 | registry'de `:buildId` imajı |
| Secret'tan auth | M4 | maskeli kimlik bilgisi |
| K8s deploy + onay | M6 | cluster'da yeni sürüm |
| Template ile sadeleştirme | M7 | tekrar kullanılır yapı |

Öğrenci kursu bitirince elinde production'a benzeyen, uçtan uca otomatik bir pipeline olur.

<div class="page-break"></div>

## 10. Örnek Proje Referansı

Kurs boyunca kullanılan `Example-Project`, deploy edilen **sürümü ekranda gösteren** küçük bir ASP.NET Core MVC uygulamasıdır. Bu sayede her deploy sonrası "doğru sürüm mü yayında?" sorusu gözle doğrulanabilir.

### Proje yapısı

```text
Example-Project/
├── ExampleProject.sln
├── Dockerfile                 # Çok aşamalı (multi-stage) build
├── .dockerignore  .gitignore
├── azure-pipelines.yml        # Build · Test · Image · K8s deploy
├── k8s/
│   ├── deployment.yaml        # 2 replica + /health probe + resource limit
│   └── service.yaml           # LoadBalancer (80 -> 8080)
├── src/Example.Web/           # MVC uygulaması
│   ├── Controllers/HomeController.cs    # Index -> BuildInfo gösterir
│   ├── Controllers/HealthController.cs  # GET /health (k8s probe + JSON)
│   ├── Services/BuildInfoProvider.cs    # Sürüm çözümleme (test edilen mantık)
│   ├── Models/BuildInfo.cs
│   └── Views/Home/Index.cshtml
└── tests/Example.Tests/                 # xUnit birim testleri
    └── BuildInfoProviderTests.cs
```

### Çok aşamalı Dockerfile

```dockerfile
# ---- 1. Aşama: Build (SDK imajı) ----
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY ["src/Example.Web/Example.Web.csproj", "src/Example.Web/"]
RUN dotnet restore "src/Example.Web/Example.Web.csproj"
COPY . .
RUN dotnet publish "src/Example.Web/Example.Web.csproj" \
    -c Release -o /app/publish /p:UseAppHost=false

# ---- 2. Aşama: Runtime (ince aspnet imajı) ----
FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS final
WORKDIR /app
ARG APP_VERSION=local-dev
ENV App__Version=$APP_VERSION
ENV ASPNETCORE_URLS=http://+:8080
EXPOSE 8080
COPY --from=build /app/publish .
ENTRYPOINT ["dotnet", "Example.Web.dll"]
```

### Yerelde çalıştırma

```bash
dotnet build
dotnet test
dotnet run --project src/Example.Web

# Sürümü elle vererek dene:
App__Version=manuel-1 dotnet run --project src/Example.Web
```

### Docker

```bash
docker build -t example-project:1 --build-arg APP_VERSION=1 .
docker run -p 8080:8080 example-project:1
# http://localhost:8080        -> Version "1"
# http://localhost:8080/health -> {"status":"healthy","version":"1",...}
```

### Kubernetes

```bash
kubectl create namespace example-project
kubectl apply -n example-project -f k8s/
kubectl rollout status -n example-project deployment/example-project
```

### Kurs modülleriyle eşleşme

| Modül | Bu projede nerede |
|---|---|
| **M2 — YAML Anatomisi** | `azure-pipelines.yml` trigger / pool / variables / stages |
| **M3 — Docker & Registry** | `Dockerfile` (multi-stage, build-arg), `build`+`push`, `denied` tuzağı |
| **M4 — Secrets** | service connection; `imageRepository` namespace; PAT scope |
| **M5 — Multi-stage** | `Build` → `Deploy` aşamaları, `dependsOn` + `condition` test gate |
| **M6 — Kubernetes** | `k8s/*`, image substitution, Environment approval, sürüm doğrulama |
| **M7 — İleri** | restore katman cache'i, `containers` substitution, build-arg sürüm enjekte |

### Önerilen "bozuk → düzelt" alıştırmaları

1. `imageRepository`'den namespace'i sil → `denied` hatasını logdan okut → düzelt. (M3)
2. `Deploy` aşamasının `condition`'ını `always()` yap → test kırıkken bile deploy olduğunu göster → `succeeded()`'a çevir. (M5)
3. Pipeline `$(tag)` push ederken manifest'te `image: ...:latest` sabit bırak ve `containers` substitution'ı kaldır → eski sürümün yayında kaldığını ana sayfadan göster → substitution'ı geri ekle. (M6)

<div class="page-break"></div>

## 11. Ek A — "denied" Hatası Vaka Çalışması

Bu, kursun en öğretici gerçek olayıdır. Öğrenciye önce hatayı yaşatın, sonra çözdürün.

### Belirti

Azure DevOps build log'unda Docker push task'ı kırmızı:

```text
The push refers to repository [docker.io/library/k8s-playground]
d32d2ad83c41: Preparing
...
denied: requested access to the resource is denied
##[error]denied: requested access to the resource is denied
##[error]The process '/usr/bin/docker' failed with exit code 1
```

### Kök neden

Pipeline'da repository adı **namespace içermiyordu:**

```yaml
repository: 'k8s-playground'   # namespace yok
```

Namespace olmayınca Docker imajı `docker.io/library/k8s-playground` olarak yorumlar. `library/` namespace'i **yalnızca Docker'ın resmi (official) imajlarına** ayrılmıştır — oraya push yetkisi yoktur, dolayısıyla `denied`.

> **Önemli:** PAT (Personal Access Token) Read & Write yetkisinde olsa ve servis bağlantısı doğru kurulmuş olsa bile bu hata alınır. Sorun kimlik doğrulama değil, **hedef adres**tir.

### Çözüm

Repository adının başına Docker Hub kullanıcı adını ekle:

```yaml
repository: 'cahityusuf/k8s-playground'   # <kullanıcı>/<repo>
```

### Sınıfta canlı gösterim

```bash
docker tag example-project:test example-project:test          # namespace yok
docker push example-project:test                              # -> denied

docker tag example-project:test cahityusuf/example-project:test   # namespace var
docker push cahityusuf/example-project:test                   # -> başarılı (login sonrası)
```

### Çıkarılacak ders

CI/CD'de yeşil tik almak değil, **log okumak** esastır. `denied` kelimesi "yetki yok" gibi görünse de gerçek neden çoğu zaman **yanlış hedef adres**tir. Öğrenciye log'un son 5 satırını okumayı, hata mesajının hemen üstündeki `The push refers to repository [...]` satırını yakalamayı öğretin.
