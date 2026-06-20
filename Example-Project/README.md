# DevOps Kursu — Örnek MVC Uygulaması

Azure DevOps CI/CD kursu için hazırlanmış, **uçtan uca** bir ASP.NET Core MVC örneği.
Amaç: tek bir uygulamayı *kod → build → test → Docker image → registry → Kubernetes*
zincirinden geçirerek bir pipeline'ın tüm taşlarını canlı göstermek.

Uygulama bilinçli olarak küçük: ana sayfa, **o an çalışan sürümü** (build numarası),
ortamı ve makineyi/pod'u gösteren bir "Build Info" kartı sunar. Bu sayede bir deploy
sonrası "doğru sürüm mü yayında?" sorusu gözle doğrulanabilir.

## Proje Yapısı

```
Example-Project/
├── ExampleProject.sln
├── Dockerfile                 # Çok aşamalı (multi-stage) build
├── .dockerignore
├── azure-pipelines.yml        # Build · Test · Image · K8s deploy
├── azure-pipelines.docker-compose.yml   # Build · Test · Image · Compose deploy (SSH)
├── k8s/
│   ├── deployment.yaml        # 2 replica + /health probe + resource limit
│   └── service.yaml           # LoadBalancer (80 -> 8080)
├── compose/
│   ├── docker-compose.yml     # web + nginx reverse proxy
│   ├── nginx.conf             # proxy -> web:8080
│   └── .env.example           # IMAGE_REPOSITORY / TAG / HTTP_PORT
├── src/Example.Web/           # MVC uygulaması
│   ├── Controllers/
│   │   ├── HomeController.cs   # Index -> BuildInfo gösterir
│   │   └── HealthController.cs # GET /health  (k8s probe + JSON)
│   ├── Services/
│   │   ├── IBuildInfoProvider.cs
│   │   └── BuildInfoProvider.cs  # Sürüm çözümleme (test edilen mantık)
│   ├── Models/BuildInfo.cs
│   └── Views/Home/Index.cshtml
└── tests/Example.Tests/       # xUnit birim testleri
    └── BuildInfoProviderTests.cs
```

## Yerelde Çalıştırma

```bash
# Derle + test
dotnet build
dotnet test

# Çalıştır (Development)
dotnet run --project src/Example.Web
# Tarayıcı: https://localhost:xxxx  (port launchSettings.json'da)
```

Sürüm bilgisini elle vererek dene:

```bash
App__Version=manuel-1 dotnet run --project src/Example.Web
# Ana sayfada Version = "manuel-1" görünür
```

## Docker

```bash
# Image'ı build et (sürümü build-arg ile bas)
docker build -t example-project:1 --build-arg APP_VERSION=1 .

# Çalıştır
docker run -p 8080:8080 example-project:1
# http://localhost:8080        -> Version "1"
# http://localhost:8080/health -> {"status":"healthy","version":"1",...}
```

> **Docker Hub'a push** için image adı `<kullanıcı>/<repo>` olmalı.
> `repository: 'example-project'` (namespace'siz) `docker.io/library/...`
> kabul edilir ve **`denied`** hatası alırsın — Modül 3'teki klasik tuzak.

## Kubernetes

```bash
kubectl create namespace example-project
kubectl apply -n example-project -f k8s/
kubectl rollout status -n example-project deployment/example-project
```

## Docker Compose ile Dağıtım (Alternatif)

Kubernetes yerine, uygulamayı bir **Docker host'unda** (Linux VM) docker-compose ile de yayınlayabilirsin. İki servis: `web` (bizim imaj) + önündeki `proxy` (nginx). Yalnız nginx dışarı port açar, `web`'e iç ağdan `web:8080` ile erişilir.

**Lokalde dene:**

```bash
docker build -t example-project:1 --build-arg APP_VERSION=1 .
IMAGE_REPOSITORY=example-project TAG=1 HTTP_PORT=8088 \
  docker compose -f compose/docker-compose.yml up -d

# nginx üzerinden:
curl http://localhost:8088/        # -> ana sayfa (Version "1")
curl http://localhost:8088/health  # -> {"status":"healthy",...}

docker compose -f compose/docker-compose.yml down
```

**Pipeline (`azure-pipelines.docker-compose.yml`):** Build & Test → image build+push → **SSH ile uzak host'a** compose dosyalarını kopyalar ve `docker compose up -d` çalıştırır. Gereksinimler:

| Gereksinim | Açıklama |
|---|---|
| Docker host VM | Docker + Docker Compose kurulu Linux sunucu |
| **SSH service connection** | `docker-host-ssh` — host'a anahtar/parola ile erişim |
| `deployPath` dizini | `/opt/example-project` (kullanıcı yazabilmeli: `sudo mkdir -p /opt/example-project && sudo chown $USER /opt/example-project`) |
| Özel registry ise | Host'ta `docker login` (pipeline'daki yorumlu satır) |

> **Neden ayrı pipeline + `trigger: none`?** İki pipeline aynı `main` push'unda çalışırsa uygulama hem k8s'e hem compose host'una deploy olur. Bu örnekte compose pipeline'ı **elle** tetiklenir; pratikte hedeflerden birini seçersin.

## Pipeline'ı Bağlamak (Azure DevOps)

`azure-pipelines.yml` üç değişkene bağlıdır — kendi ortamına göre güncelle:

| Değişken | Açıklama |
|---|---|
| `dockerRegistryServiceConnection` | Docker registry service connection adı |
| `kubernetesServiceConnection` | Kubernetes service connection adı |
| `imageRepository` | `<dockerhub-kullanıcı>/example-project` |

Ek olarak Azure DevOps'ta:
- **Environments > `example-project-prod`** oluştur, üstüne **Approval** ekle (deploy onay kapısı).

---

## Kurs Modülleriyle Eşleşme

| Modül | Bu projede nerede |
|---|---|
| **M2 — YAML Anatomisi** | `azure-pipelines.yml` trigger / pool / variables / stages |
| **M3 — Docker & Registry** | `Dockerfile` (multi-stage, build-arg), `build`+`push` adımları, `denied` tuzağı |
| **M4 — Secrets** | registry/k8s service connection; `imageRepository` namespace; PAT scope |
| **M5 — Multi-stage** | `Build` → `Deploy` aşamaları, `dependsOn` + `condition` test gate |
| **M6 — Kubernetes Deploy** | `k8s/*`, `KubernetesManifest@1` image substitution, Environment approval, sürüm doğrulama |
| **M6 — Alternatif: Compose** | `azure-pipelines.docker-compose.yml`, `compose/*`, SSH ile uzak host deploy, nginx reverse proxy |
| **M7 — İleri** | restore katman cache'i (Dockerfile), `containers` substitution, build-arg ile sürüm enjekte |

### Önerilen "bozuk → düzelt" alıştırmaları
1. `imageRepository`'den namespace'i sil → `denied` hatasını logdan okut → düzelt. (M3)
2. `Deploy` aşamasının `condition`'ını `always()` yap → test kırıkken bile deploy olduğunu göster → `succeeded()`'a çevir. (M5)
3. Pipeline `$(tag)` push ederken `deployment.yaml`'da `image: ...:latest` sabit bırak ve `containers` substitution'ı kaldır → eski sürümün yayında kaldığını ana sayfadan göster → substitution'ı geri ekle. (M6)
