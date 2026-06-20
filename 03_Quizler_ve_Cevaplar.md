# Günlük Quizler ve Cevap Anahtarı

## 1. Gün Quizi

1. DevOps'u en iyi tanımlayan ifade hangisidir?
   a) Yalnızca bir araç b) Kültür + süreç + araçların birleşimi c) Bir programlama dili
2. CALMS çerçevesindeki "M" neyi temsil eder?
3. Continuous Integration'ın temel amacı nedir?
4. Azure DevOps'un beş ana servisini sayın.
5. Bir kodu Azure Repos'a göndermek için kullanılan komut nedir?

**Cevaplar:** 1-b · 2-Measurement (Ölçüm) · 3-Kod değişikliklerini sık sık birleştirip otomatik build/test ile erken hata yakalamak · 4-Boards, Repos, Pipelines, Artifacts, Test Plans · 5-`git push`

---

## 2. Gün Quizi

1. Container ile sanal makine arasındaki temel fark nedir?
2. Bir Dockerfile'da uygulamayı başlatan talimat hangisidir? (FROM / CMD / COPY)
3. Kubernetes'te en küçük dağıtım birimi nedir?
4. Bare-metal cluster'a deploy için neden self-hosted agent gerekir?
5. Pipeline'ın `trigger: main` satırı ne işe yarar?

**Cevaplar:** 1-Container OS çekirdeğini paylaşır, hafif ve hızlıdır; VM tüm işletim sistemini içerir · 2-CMD (veya ENTRYPOINT) · 3-Pod · 4-Bulut agent'ları özel ağdaki bare-metal cluster'a erişemez; self-hosted agent aynı ağdadır · 5-main dalına push yapıldığında pipeline'ı otomatik tetikler
