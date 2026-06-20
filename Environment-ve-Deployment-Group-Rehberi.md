<div class="cover">

# Azure DevOps

### Environment & Deployment Group Rehberi

<p class="cover-sub">Self-hosted agent kurulumu, <strong>Environment</strong> ve <strong>Deployment Group</strong> oluşturma süreçleri — gerçek kurulumda yaşanan hatalar ve sorularla birlikte.</p>

<p class="cover-meta">Eğitmen Referansı · Proje: CSB · Org: cahityusuf</p>

</div>

<div class="page-break"></div>

## İçindekiler

1. Bu Doküman Hakkında
2. Üç Kavram: Agent Pool · Environment · Deployment Group
3. Self-hosted Agent Kurulumu (Linux) — Adım Adım
4. Environment Oluşturma ve VM Resource Ekleme
5. Deployment Group Oluşturma ve Kayıt
6. Aynı Sunucuda Üç Rol: Pool + Environment + Deployment Group
7. Agent'ı Durdurma, Başlatma ve Kaldırma
8. Pipeline'da Kullanım (YAML vs Klasik Release)
9. **Yaşadığım Hatalar ve Çözümleri**
10. **Sorduğum Sorular ve Cevapları**
11. Karar Şeması ve Özet

<div class="page-break"></div>

## 1. Bu Doküman Hakkında

Bu rehber, bir uygulamayı kendi sunucumuza (self-hosted) dağıtmak için Azure DevOps'ta hedef makineyi nasıl tanımlayacağımızı anlatır. İki yol vardır — **Environment** (YAML pipeline'ları için) ve **Deployment Group** (klasik Release için). Kurulum sırasında karşılaşılan gerçek hatalar ve sorular 9. ve 10. bölümlerde toplanmıştır.

> **Senaryo:** `master1` adlı bir Linux makineyi Azure DevOps'a deploy hedefi olarak ekleyip, .NET uygulamasının publish edilmiş DLL'lerini bu makinedeki bir dizine kopyalamak.

<div class="page-break"></div>

## 2. Üç Kavram: Agent Pool · Environment · Deployment Group

En sık karıştırılan ve bu kurulumdaki tüm kafa karışıklığının kaynağı olan ayrım:

| Kavram | Kapsam | Ne için | Pipeline türü | YAML'de |
|---|---|---|---|---|
| **Agent Pool** | Organizasyon | Genel build/deploy agent'ları | YAML | `pool:` |
| **Environment** | Proje | Deploy hedefleri + onay/izleme | **YAML** | `environment:` |
| **Deployment Group** | Proje | Deploy hedef makineleri | **Klasik Release** | (kısıtlı) |

<div class="note" markdown="1">

**Kritik kural:** Bir agent **tek bir hedefe** kaydolur — ya pool, ya environment, ya da deployment group. Aynı makinede birden fazla rol istiyorsan, **ayrı klasörlerde ayrı agent** kurarsın (örn. `/azagent` + `/azagent-dg`).

</div>

**Düz `./config.sh` ne yapar?** Hiçbir bayrak vermezsen **agent pool**'a kaydeder ("Enter agent pool" diye sorar). Environment veya Deployment Group istiyorsan **özel bayrak** şarttır:

- Environment → `./config.sh --environment --environmentname "..."`
- Deployment Group → `./config.sh --deploymentgroup --deploymentgroupname "..."`

<div class="page-break"></div>

## 3. Self-hosted Agent Kurulumu (Linux) — Adım Adım

```bash
# 1) Agent paketini çıkar
mkdir /azagent && cd /azagent
tar zxf vstsagent.tar.gz       # Azure DevOps'tan indirilen paket

# 2) Yapılandır (ÖNCE config, SONRA run!)
export AGENT_ALLOW_RUNASROOT=1   # root isen gerekli (aşağıda açıklama)
./config.sh

# 3) Servis olarak başlat (kalıcı)
sudo ./svc.sh install
sudo ./svc.sh start
sudo ./svc.sh status             # "active (running)" görmelisin
```

**`config.sh` soruları ve cevapları:**

| Soru | Cevap |
|---|---|
| Enter server URL | `https://dev.azure.com/cahityusuf` (organizasyon URL'i — proje DEĞİL) |
| Enter authentication type | Enter'a bas → **PAT** |
| Enter personal access token | Oluşturduğun PAT (yapıştır, ekranda görünmez) |
| Enter agent pool / deployment group / environment | Akışa göre (bkz. aşağı) |
| Enter agent name | Enter → makine adı (`master1`) |
| Enter work folder | Enter → `_work` |

> **PAT nasıl alınır:** Sağ üst kullanıcı ikonu → Personal access tokens → New Token → Scope: Full access (veya Deployment Groups: Read & manage) → kopyala.

<div class="page-break"></div>

## 4. Environment Oluşturma ve VM Resource Ekleme

**YAML pipeline'ları için doğru yol budur.**

1. Azure DevOps → **Pipelines → Environments → New environment**
2. Ad: `linux-prod` → **Resource: Virtual machines** → Create
3. Açılan ekranda **Linux** sekmesi → üretilen **kayıt script'ini kopyala**
4. Script'i hedef makinede (master1) çalıştır — URL + token + doğru bayraklar **hazır gelir**, soru sormaz

Elle yapmak istersen bayrak:
```bash
export AGENT_ALLOW_RUNASROOT=1
./config.sh --environment --environmentname "linux-prod" \
  --url https://dev.azure.com/cahityusuf --projectname "CSB" \
  --auth pat --token <PAT> --agent master1 --runasservice
```

**Doğrula:** Environments → linux-prod → **Resources** → master1 **Online** (yeşil) görünmeli.

**Pipeline'da kullanım (YAML):**
```yaml
jobs:
  - deployment: DeployLinux
    environment:
      name: linux-prod
      resourceType: VirtualMachine     # iş master1'de YEREL çalışır
    strategy:
      runOnce:
        deploy:
          steps:
            - download: current
              artifact: app
            - bash: |
                cp -r "$(Pipeline.Workspace)/app/." /var/www/example-app/
```

<div class="page-break"></div>

## 5. Deployment Group Oluşturma ve Kayıt

**Klasik Release pipeline'ları için yol budur.**

1. Azure DevOps → **Pipelines → Deployment groups → New**
2. Ad: `linux-dg` → **Linux** script'ini kopyala
3. Hedef makinede çalıştır (Environment'taki makineyi bozmamak için **ayrı klasör**):

```bash
mkdir /azagent-dg && cd /azagent-dg
tar zxf /azagent/vstsagent.tar.gz
export AGENT_ALLOW_RUNASROOT=1
./config.sh --deploymentgroup --deploymentgroupname "linux-dg" \
  --projectname "CSB" --url https://dev.azure.com/cahityusuf \
  --auth pat --token <PAT> --agent master1-dg --runasservice
```

**Klasik Release'de kullanım:** Release → Stage → **Deployment group job** ekle → `linux-dg` seç → içine dosya aktarma task'ları koy:
- **Copy Files Over SSH**
- **Copy Files**
- **Bash / Shell script**

<div class="page-break"></div>

## 6. Aynı Sunucuda Üç Rol: Pool + Environment + Deployment Group

**Tek bir makine aynı anda hem agent pool, hem Environment, hem Deployment Group olabilir.** Ama bir agent yalnız **tek** hedefe kaydolur — bu yüzden üç rol için **üç ayrı klasörde üç ayrı agent** kurarsın. Her biri kendi systemd servisi olarak yan yana çalışır.

| Rol | Klasör | config bayrağı | Pipeline'da |
|---|---|---|---|
| **Agent Pool** | `/azagent-pool` | (bayrak yok → "Enter agent pool") | `pool: <havuz>` |
| **Environment** | `/azagent-env` | `--environment --environmentname` | `environment: <ad>` |
| **Deployment Group** | `/azagent-dg` | `--deploymentgroup --deploymentgroupname` | Klasik Release job |

### Kurulum — üç klasör, üç ayrı agent

Root isen her oturumda `export AGENT_ALLOW_RUNASROOT=1`. **Agent adlarını farklı tut.**

**1) Agent Pool**
```bash
export AGENT_ALLOW_RUNASROOT=1
mkdir /azagent-pool && cd /azagent-pool && tar zxf <agent>.tar.gz
./config.sh --url https://dev.azure.com/cahityusuf --auth pat --token <PAT> \
  --pool "Default" --agent master1-pool --runasservice
sudo ./svc.sh install && sudo ./svc.sh start
```

**2) Environment**
```bash
export AGENT_ALLOW_RUNASROOT=1
mkdir /azagent-env && cd /azagent-env && tar zxf <agent>.tar.gz
./config.sh --environment --environmentname "linux-prod" \
  --projectname "CSB" --url https://dev.azure.com/cahityusuf \
  --auth pat --token <PAT> --agent master1-env --runasservice
sudo ./svc.sh install && sudo ./svc.sh start
```

**3) Deployment Group**
```bash
export AGENT_ALLOW_RUNASROOT=1
mkdir /azagent-dg && cd /azagent-dg && tar zxf <agent>.tar.gz
./config.sh --deploymentgroup --deploymentgroupname "linux-dg" \
  --projectname "CSB" --url https://dev.azure.com/cahityusuf \
  --auth pat --token <PAT> --agent master1-dg --runasservice
sudo ./svc.sh install && sudo ./svc.sh start
```

### Doğrula — üç servis yan yana

```bash
systemctl list-units 'vsts.agent.*' --no-pager
#   vsts.agent.cahityusuf.Default.master1-pool      (pool)
#   vsts.agent.cahityusuf.linux-prod.master1-env    (environment)
#   vsts.agent.cahityusuf.linux-dg.master1-dg       (deployment group)
```

<div class="note" markdown="1">

**İpuçları:**
- **Agent adlarını farklı tut** (`-pool` / `-env` / `-dg`) → kayıtlar karışmaz.
- Her klasörün kendi `svc.sh`'i var; birini durdurmak/kaldırmak diğerlerini etkilemez (bkz. Bölüm 7).
- **Kaynak:** üç agent = üç ayrı süreç (boşta her biri ~100–150 MB RAM). Tek makinede sorun değil ama bir k8s control-plane node'unda (master1) gereksiz yük; öğrenme için ayrı host daha doğru.
- Pratikte çoğu ekip **birini** kullanır (YAML → Environment). Üçünü birden kurmak, her dağıtım türünü aynı makinede denemek/öğrenmek içindir.

</div>

<div class="page-break"></div>

## 7. Agent'ı Durdurma, Başlatma ve Kaldırma

Her agent **kendi klasöründeki** `svc.sh` ile yönetilir. Birden fazla agent varsa (örn. `/azagent` = Environment, `/azagent-dg` = Deployment Group) **her birini ayrı ayrı** yönetirsin — biri diğerini etkilemez.

### Geçici durdurma / başlatma

```bash
cd /azagent-dg
sudo ./svc.sh stop      # durdur
sudo ./svc.sh status    # "inactive (dead)"
sudo ./svc.sh start     # tekrar başlat
```

### Kalıcı kaldırma (servis + Azure DevOps kaydı)

Sadece durdurmak yetmez — hedef, Environment/Deployment Group'ta **offline** olarak asılı kalır. Tamamen silmek için:

```bash
cd /azagent-dg
sudo ./svc.sh stop
sudo ./svc.sh uninstall          # systemd servisini kaldır

export AGENT_ALLOW_RUNASROOT=1
./config.sh remove --auth pat --token <PAT>   # Azure DevOps kaydını sil

cd / && rm -rf /azagent-dg       # klasörü de sil (opsiyonel)
```

### Doğrula

```bash
systemctl list-units 'vsts.agent.*' --no-pager   # kaldırılan servis listede olmamalı
```

<div class="note" markdown="1">

**Dikkat:** `svc.sh` komutları **bulunduğun agent klasörüne** etki eder. `/azagent-dg`'yi kaldırmak `/azagent`'taki Environment agent'ına dokunmaz. Yanlış agent'ı durdurmamak için `cat /azagent*/.agent | grep -i agentName` ile hangi klasörün hangi kayda ait olduğunu doğrula.

</div>

<div class="page-break"></div>

## 8. Pipeline'da Kullanım — YAML vs Klasik Release

| | YAML Pipeline | Klasik Release |
|---|---|---|
| Hedef tanımı | **Environment** (VM resource) | **Deployment Group** |
| Referans | `environment: linux-prod` | Deployment group job |
| Dosya aktarma | `cp` / `rsync` (bash step) | Copy Files Over SSH task |
| Önerilen (yeni) | ✓ | (legacy) |

<div class="note" markdown="1">

**Önemli:** Environment'a eklenen makine **klasik Release'de görünmez**, Deployment Group'a eklenen makine de **YAML environment'ında görünmez**. İkisi farklı kayıt türüdür. Sadece dosya aktarmak istiyorsan YAML + Environment zaten yeterli — klasik Release'e gerek yok.

</div>

<div class="page-break"></div>

## 9. Yaşadığım Hatalar ve Çözümleri

<div class="exercise" markdown="1">

### H1 — `./run.sh` hiçbir şey yapmadı
**Neden:** Agent önce yapılandırılmalı. `run.sh`, `config.sh`'ten önce çalışmaz.
**Çözüm:** Önce `./config.sh`, sonra `./run.sh` (veya `svc.sh install/start`).

</div>

<div class="exercise" markdown="1">

### H2 — `./config.sh` → "Must not run with sudo"
**Neden:** Agent güvenlik gereği root ile çalışmayı reddeder.
**Çözüm:** `export AGENT_ALLOW_RUNASROOT=1` sonra `./config.sh` — ya da root olmayan bir kullanıcı oluştur.

</div>

<div class="exercise" markdown="1">

### H3 — Agent yanlışlıkla "Default" pool'a kaydoldu
**Belirti:** Servis adı `vsts.agent.cahityusuf.**Default**.master1`.
**Neden:** Düz `./config.sh` "Enter **agent pool**" sordu → pool kaydı yapıldı; Environment/DG değil.
**Çözüm:** `./config.sh remove` ile sil, `--environment` (veya `--deploymentgroup`) bayrağıyla tekrar kaydet.

</div>

<div class="exercise" markdown="1">

### H4 — IIS pipeline'ı Linux makinede çalışmadı
**Neden:** **IIS Windows-only'dir; Linux'ta IIS yoktur.** `IISWebAppDeploymentOnMachineGroup` görevleri Linux'ta çalışmaz.
**Çözüm:** IIS için Windows Server + ASP.NET Core Hosting Bundle gerekir. Linux'a dağıtım için Docker/compose ya da publish-DLL + systemd yolu kullanılır.

</div>

<div class="exercise" markdown="1">

### H5 — "Enter agent pool" prompt'u tekrar çıktı
**Neden:** Yine düz `./config.sh` çalıştırıldı → pool akışı. Environment/DG akışında bu soru **çıkmaz**.
**Çözüm:** Ctrl+C; `--environment` bayraklı komutu veya UI'dan üretilen kayıt script'ini kullan.

</div>

<div class="exercise" markdown="1">

### H6 — Resource "offline" görünüyor
**Neden:** Agent servisi çalışmıyor (kayıt yapıldı ama başlatılmadı).
**Çözüm:** Agent klasöründe `sudo ./svc.sh install && sudo ./svc.sh start && sudo ./svc.sh status` → "active (running)" → sayfayı yenile, **online** olur.

</div>

<div class="exercise" markdown="1">

### H7 — Makine bir Kubernetes control-plane node'u (master1)
**Risk:** Cluster master'ına agent + uygulama yükü koymak prod'da risklidir (kaynak/kararlılık).
**Öneri:** Öğrenme için sorun değil; gerçek yük için ayrı bir worker/host kullan.

</div>

<div class="page-break"></div>

## 10. Sorduğum Sorular ve Cevapları

| Soru | Cevap |
|---|---|
| **Server URL ne yazacağım?** | Organizasyon URL'i: `https://dev.azure.com/cahityusuf` (proje adını **ekleme**) |
| **Authentication type?** | Enter'a bas → **PAT**; sonra User settings → Personal access tokens'tan token oluştur |
| **Work folder?** | Enter → varsayılan `_work` (agent'ın çalışma dizini) |
| **"Settings Saved" sonrası ne yapacağım?** | Agent'ı başlat: `svc.sh install` + `svc.sh start` (veya `./run.sh`) |
| **Publish DLL'lerini self-hosted sunucuya atabilir miyim?** | **Evet** — agent makinenin üstünde olduğu için artifact yerelde iner, `cp`/`rsync` ile dizine kopyalanır |
| **Deployment Group için makineyi yeniden mi configure etmeliyim?** | **Evet** — pool kaydını silip `--environment`/`--deploymentgroup` ile tekrar kaydet (veya ikinci agent) |
| **"Enter agent pool" prompt'una ne yazayım?** | **Yazma** — yanlış akış (pool). Ctrl+C, doğru bayrakla tekrar çalıştır |
| **Environment makinesini klasik Release task'larında kullanabilir miyim?** | **Hayır** — Environment YAML'a, klasik Release Deployment Group'a aittir. Klasik Release için ayrı DG kaydı gerekir |
| **Offline resource'u nasıl online yaparım?** | Agent servisini başlat (`svc.sh start`); kurulu değilse `svc.sh install` |
| **Kurduğum agent'ı nasıl durdururum/kaldırırım?** | Durdur: `svc.sh stop`. Kalıcı kaldır: `svc.sh stop` + `svc.sh uninstall` + `./config.sh remove` (Azure DevOps kaydını da siler) — bkz. Bölüm 7 |
| **Aynı makinede üç rolü (pool+env+DG) birden kurabilir miyim?** | Evet — **üç ayrı klasörde üç ayrı agent** (her biri farklı `--flag` + agent adı). Bkz. Bölüm 6 |

<div class="page-break"></div>

## 11. Karar Şeması ve Özet

**"Hedef makinemi nasıl kaydetmeliyim?"**

```
YAML pipeline mı kullanıyorum?
  ├─ EVET  -> ENVIRONMENT (VM resource)   ->  ./config.sh --environment ...
  │           pipeline:  environment: { name, resourceType: VirtualMachine }
  └─ HAYIR (klasik Release) -> DEPLOYMENT GROUP  ->  ./config.sh --deploymentgroup ...
              release:  Deployment group job
```

**Hızlı kontrol listesi**
1. Agent paketi çıkarıldı, `./config.sh` (root isen `AGENT_ALLOW_RUNASROOT=1`).
2. Doğru bayrak: `--environment` mı `--deploymentgroup` mu? (yoksa pool'a düşer)
3. `svc.sh install` + `start` → **online**.
4. Pipeline doğru hedefi gösteriyor mu? (`environment:` adı = kayıttaki ad)
5. IIS isteniyorsa → Windows; Linux'a IIS yok.

**Sonuç:** Bu kurulumda hedef, `master1` makinesini `linux-prod` **Environment**'ına VM resource olarak ekleyip, YAML pipeline ile publish DLL'lerini `/var/www/example-app` dizinine kopyalamaktı. Doğru yol: Environment + `environment: linux-prod` + bash `cp` adımı.
