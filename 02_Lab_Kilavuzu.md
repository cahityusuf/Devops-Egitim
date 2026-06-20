# Lab Kılavuzu — Komut Düzeyi Adımlar (k8s-playground)

Bu kılavuz, kurs planındaki (01_Kurs_Plani.md) lab bloklarının adım adım, komut düzeyinde karşılığıdır. Komutlar **gerçek k8s-playground projesine** göre yazılmıştır.

> **Projenin gerçek değerleri:**
> - Uygulama: **.NET 8 ASP.NET Core MVC**, container portu **8080**
> - Container imajı: `docker.io/cahityusuf/k8s-playground` (Docker Hub kullanıcı: `cahityusuf`)
> - Namespace: `k8s-playground` · Deployment: `k8sp` · Service: `k8sp` (ClusterIP, 80 → 8080)
> - Manifest'ler `k8s/` klasöründe, **kustomize** ile uygulanır: `kubectl apply -k k8s/`
>
> Aşağıdaki yer tutucuları kendi değerinizle değiştirin:
> - `<ORG>` = Azure DevOps organizasyon adı
> - `<PROJECT>` = proje adı (örn. `k8s-playground`)

---

## LAB 1 — Azure DevOps Organizasyon ve Proje

1. https://dev.azure.com adresine giriş yap.
2. **New organization** → ad ver, bölge seç.
3. **New project** →
   - Project name: `k8s-playground`
   - Visibility: Private
   - Version control: **Git**
   - Work item process: **Agile** (veya Scrum)
4. Sol menüden servisleri tanı: **Overview, Boards, Repos, Pipelines, Artifacts, Test Plans**.
5. **Project settings → Permissions / Users** üzerinden katılımcıları davet et.

✅ **Kontrol:** Proje açıldı ve sol menüde beş servis görünüyor.

---

## LAB 2 — Azure Boards

1. **Boards → Work items → New Work Item → Epic**: "k8s-playground'ı yayına alma".
2. Epic altına 2–3 **User Story** ekle, örn:
   - "Uygulama Docker imajına paketlensin"
   - "Uygulama cluster'a deploy edilsin"
3. Her story'ye **Task**'lar ekle (örn. "Dockerfile gözden geçir", "Pipeline kur").
4. **Boards → Boards** görünümüne geç; bir öğeyi **To Do → Doing → Done** sütunları arasında sürükle.
5. (Opsiyonel) **Sprints** → mevcut sprint'e öğeleri ata.

✅ **Kontrol:** Board'da en az bir öğe taşındı, hiyerarşi (Epic > Story > Task) görünüyor.

---

## LAB 3 — Projeyi Azure Repos'a Taşıma

### 3.1 Kimlik doğrulama (PAT oluştur)
1. Sağ üst → **User settings → Personal Access Tokens → New Token**.
2. Scope: **Code (Read & Write)**. Token'ı kopyala (bir daha gösterilmez).

### 3.2 Boş repo URL'sini al
- **Repos → Files** sayfasında HTTPS clone URL'sini kopyala:
  `https://<ORG>@dev.azure.com/<ORG>/<PROJECT>/_git/<PROJECT>`

### 3.3 Yerel projeyi push et
> k8s-playground zaten bir git deposu. Var olan remote'u koruyup Azure Repos'u ikinci remote olarak ekleyebilir veya origin'i değiştirebilirsiniz. Aşağıda yeni `azure` remote'u ekleniyor:

```bash
# k8s-playground klasörüne gir
cd k8s-playground

# Azure Repos'u remote olarak ekle
git remote add azure https://<ORG>@dev.azure.com/<ORG>/<PROJECT>/_git/<PROJECT>

# Ana dalı push et (kullanıcı adı: e-posta, parola: PAT)
git push -u azure main
```

> İlk kez kuran katılımcılar için (boş klasörden):
> ```bash
> git init && git add . && git commit -m "İlk commit: k8s-playground"
> git branch -M main
> git remote add origin <REPO_URL>
> git push -u origin main
> ```

✅ **Kontrol:** Azure DevOps **Repos → Files** altında `Dockerfile`, `k8s/`, `src/` görünüyor.

---

## LAB 4 — Docker İmajını Build, Test ve Push

### 4.1 Dockerfile'ı incele
Proje **çok aşamalı (multi-stage)** bir Dockerfile kullanıyor:
- **build aşaması:** `mcr.microsoft.com/dotnet/sdk:8.0` ile `dotnet restore` + `dotnet publish`.
- **runtime aşaması:** `mcr.microsoft.com/dotnet/aspnet:8.0`, non-root kullanıcı (UID 10001), `8080` portu.

> Öğretim noktaları: çok aşamalı build neden küçük imaj üretir, non-root kullanıcı neden güvenli, `ASPNETCORE_URLS=http://+:8080` ne işe yarar.

### 4.2 Build ve lokal test
```bash
# Proje kökünden (Dockerfile burada)
docker build -t cahityusuf/k8s-playground:v1.0.1 .

# İmajları listele
docker images | grep k8s-playground

# Lokal çalıştır ve test et (README'deki örnek)
docker run --rm -p 8080:8080 \
  -e APP_VERSION=1.0.1 \
  -e POD_NAME=local-test \
  -e POD_NAMESPACE=demo \
  cahityusuf/k8s-playground:v1.0.1
# Tarayıcı: http://localhost:8080  (Info, Env, Health, Stress sayfalarını gez)
```

### 4.3 Registry'ye push (Docker Hub)
```bash
docker login                      # Docker Hub kullanıcı: cahityusuf
docker push cahityusuf/k8s-playground:v1.0.1
```

✅ **Kontrol:** İmaj Docker Hub'da görünüyor; `docker run` ile uygulama lokal açıldı.

---

## LAB 5 — Uçtan Uca CI/CD Pipeline

### 5.1 Self-hosted agent kurulumu
> Cluster'a ağdan erişebilen makinede (genelde tek-node bare-metal cluster'ın kendisi) çalıştır. Bu makinede `docker`, `kubectl` ve geçerli `kubeconfig` kurulu olmalı (`kubectl get nodes` çalışmalı).

1. **Project settings → Agent pools → Add pool** → tür **Self-hosted**, ad: `onprem`.
2. Pool içinde **New agent** → OS seç, gösterilen adımları izle:
```bash
mkdir myagent && cd myagent
tar zxvf ~/Downloads/vsts-agent-linux-x64-*.tar.gz
./config.sh    # URL: https://dev.azure.com/<ORG> · auth: PAT · pool: onprem
sudo ./svc.sh install && sudo ./svc.sh start   # servis olarak kalıcı çalıştır
```

✅ **Kontrol:** Agent pool'da agent **Online**.

### 5.2 Service connection'lar
**Project settings → Service connections → New service connection**:
- **Docker Registry** → Docker Hub (kullanıcı `cahityusuf`) → ad: `dockerhub-conn`.
- **Kubernetes** → **KubeConfig** yöntemi → bare-metal cluster kubeconfig içeriğini yapıştır → ad: `k8s-conn`.

### 5.3 Pipeline YAML'ı
Repo köküne `azure-pipelines.yml` ekle. Bu pipeline imajı build/push eder ve manifest'leri **kustomize** ile uygular:

```yaml
trigger:
  - main

variables:
  imageRepo: 'cahityusuf/k8s-playground'
  tag: '$(Build.BuildId)'

stages:
  - stage: Build
    displayName: 'CI - Build & Push'
    jobs:
      - job: build
        pool:
          name: 'onprem'            # self-hosted agent
        steps:
          - task: Docker@2
            displayName: 'Build & Push image'
            inputs:
              containerRegistry: 'dockerhub-conn'
              repository: '$(imageRepo)'
              command: 'buildAndPush'
              Dockerfile: 'Dockerfile'
              buildContext: '.'
              tags: |
                $(tag)
                latest

  - stage: Deploy
    displayName: 'CD - Deploy to Cluster'
    dependsOn: Build
    jobs:
      - job: deploy
        pool:
          name: 'onprem'
        steps:
          # Deployment imajını yeni tag ile güncelle, sonra kustomize ile uygula
          - task: KubernetesManifest@1
            displayName: 'Deploy with kustomize'
            inputs:
              action: 'deploy'
              connectionType: 'kubernetesServiceConnection'
              kubernetesServiceConnection: 'k8s-conn'
              namespace: 'k8s-playground'
              strategy: 'none'
              kustomizationPath: 'k8s'
              containers: 'docker.io/$(imageRepo):$(tag)'
```

> **Alternatif (en sade) CD adımı** — kustomize task'ı yerine doğrudan kubectl:
> ```yaml
>           - task: Kubernetes@1
>             inputs:
>               connectionType: 'Kubernetes Service Connection'
>               kubernetesServiceEndpoint: 'k8s-conn'
>               command: 'apply'
>               arguments: '-k k8s/'
>           - task: Kubernetes@1
>             inputs:
>               connectionType: 'Kubernetes Service Connection'
>               kubernetesServiceEndpoint: 'k8s-conn'
>               command: 'set'
>               arguments: 'image deployment/k8sp web=docker.io/cahityusuf/k8s-playground:$(tag) -n k8s-playground'
> ```

> **Not:** `k8s/kustomization.yaml` içinde NetworkPolicy ve ServiceMonitor satırları yorumlu. Tek-node cluster'ınızda CNI NetworkPolicy desteklemiyorsa veya Prometheus Operator yoksa bunları kapalı bırakın.

### 5.4 Pipeline'ı çalıştır
1. **Pipelines → New pipeline → Azure Repos Git → repo seç → Existing YAML file** → `azure-pipelines.yml`.
2. **Run** → Build → Deploy aşamalarını izle.

### 5.5 Doğrulama (cluster üzerinde)
```bash
kubectl get pods -n k8s-playground
kubectl get svc,endpoints -n k8s-playground
kubectl rollout status deployment/k8sp -n k8s-playground

# ClusterIP servisine erişim (Ingress yoksa port-forward ile):
kubectl port-forward svc/k8sp -n k8s-playground 8080:80
# Tarayıcı: http://localhost:8080
```

### 5.6 Otomatik tetikleme testi
```bash
# Kodda küçük bir değişiklik yap (örn. Views/Home başlığı)
git add .
git commit -m "Demo: ana sayfa başlığı güncellendi"
git push azure main
```
→ `trigger: main` sayesinde pipeline otomatik başlar, yeni imaj build edilir ve `k8sp` deployment'ı rolling update ile güncellenir.

✅ **Final Kontrol:** Pod'lar `Running`, servis erişilebilir, push sonrası yeni sürüm otomatik yayınlandı. 🎉

---

## Sık Karşılaşılan Sorunlar (Troubleshooting)

| Belirti | Olası Neden | Çözüm |
|---------|-------------|-------|
| `git push` 401 | PAT yanlış/expired | Yeni PAT oluştur, scope: Code R/W |
| Agent offline | run.sh kapandı | Servis olarak kur (`svc.sh install/start`) |
| ImagePullBackOff | Cluster Docker Hub'a erişemiyor | Ağ/registry erişimini kontrol et; özel ise imagePullSecret |
| Deploy timeout | Kubeconfig/ağ sorunu | Agent makinesinden `kubectl get nodes` test et |
| Pod CrashLoopBackOff | Uygulama hatası | `kubectl logs <pod> -n k8s-playground` |
| Pod Pending (HPA) | Tek node'da kaynak yetersiz | `resources.requests` düşür veya HPA'yı kaldır |
| NetworkPolicy hatası | CNI desteklemiyor | kustomization'da 70-networkpolicy satırını kapalı tut |

---

## Lab Tamamlama Kontrol Listesi

- [ ] LAB 1 — Org & proje oluşturuldu
- [ ] LAB 2 — Board öğeleri girildi ve taşındı
- [ ] LAB 3 — k8s-playground Azure Repos'a push edildi
- [ ] LAB 4 — Docker imajı build edilip Docker Hub'a gönderildi
- [ ] LAB 5 — Pipeline çalıştı, uygulama cluster'da yayında
- [ ] Otomatik tetikleme (push → deploy) doğrulandı
