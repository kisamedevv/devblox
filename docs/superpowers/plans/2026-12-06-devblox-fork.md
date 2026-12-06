# DevBlox Fork & Rebrand Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Corestrap'i (eski Bloxstrap) DevBlox adıyla rebrand edip yerelde derleyip kurmak, test etmek ve `kisamedevv/devblox` olarak GitHub'da yayınlamak.

**Architecture:** Upstream .NET 6 WPF uygulamasını olduğu gibi temel alıyoruz. Kullanıcıya görünen marka, kimlik sabitleri, dış URL'ler ve güncelleme davranışı değişiyor; iç namespace'ler (`Bloxstrap.*`) ilk fazda korunuyor. Geçmiş, tek ilk commit'lik orphan dal ile temizleniyor; `wpfui` submodule gitlink olarak korunuyor.

**Tech Stack:** C# / .NET 6 (`net6.0-windows`), WPF + WinForms, WPF UI (submodule), MSBuild, Git submodule, GitHub CLI.

**Spec:** `docs/superpowers/specs/2026-12-06-devblox-fork-design.md`

## Global Constraints

- Hedef framework `net6.0-windows`; `global.json` SDK **6.0.428** istiyor.
- Assembly adı ve exe: **`DevBlox`** (eski `Corestrap`).
- Kullanıcıya görünen marka: **DevBlox**. İç namespace'ler (`Bloxstrap.*`) bu fazda değişmez.
- MIT lisansı: `LICENSE` korunur, telif silinmez; `NOTICE` eklenir.
- Repo: `https://github.com/kisamedevv/devblox`. Upstream `selvoxel/corestrap` güncelleme hedefi **olmamalı**.
- İlk public sürümde otomatik güncelleme **kapalı** (`CheckForUpdates = false`), analytics **kapalı** (`EnableAnalytics = false`).
- Release **imzasız** (SmartScreen uyarısı bilinçli kabul).
- `wpfui` submodule build öncesi init edilmeli.
- Windows 10+ hedefi; macOS/Linux yok.

## Review Focus

Bu, bir test framework'ü olmayan WPF kabuğu; "test" = derleme + grep doğrulaması + çalışma anı smoke test.

1. **Kurulum yolu çakışması:** Makinede eski Corestrap/Bloxstrap kuruluysa DevBlox ayrı klasöre ve ayrı uninstall anahtarına gitmeli (`%LOCALAPPDATA%\DevBlox`, `...\Uninstall\DevBlox`).
2. **Sessiz upstream çağrısı:** Analytics/log veya update kontrolü hâlâ `corestrap.app` / `selvoxel/corestrap`'e gitmemeli.
3. **Submodule'suz build:** `wpfui` init edilmezse derleme anlaşılmaz hatalarla patlar.
4. **Yarım marka:** Kullanıcının gördüğü bir yerde hâlâ `Corestrap` kalmamalı (iç namespace hariç).
5. **İmzasız exe:** İlk çalıştırmada SmartScreen/Defender uyarısı beklenen davranış; kod hatası sanılmamalı.

---

### Task 1: Toolchain kurulumu ve upstream baseline build

**Files:**
- Modify: `docs/superpowers/specs/2026-12-06-devblox-fork-design.md` (yalnızca repoya kopyalanmış hali)
- Create: `docs/superpowers/plans/2026-12-06-devblox-fork.md` (bu dosya)

**Interfaces:**
- Consumes: yok
- Produces: `dotnet` 6.0.428, init edilmiş `wpfui/`, çalışan `Bloxstrap.sln` derlemesi.

- [ ] **Step 1: .NET 6 SDK'yı kur**

```powershell
winget install Microsoft.DotNet.SDK.6 --silent --accept-source-agreements --accept-package-agreements
```

- [ ] **Step 2: Sürümü doğrula**

```powershell
dotnet --version
```

Beklenen: `6.0.428`. Değilse `winget list Microsoft.DotNet.SDK.6` ile kurulumu kontrol et; yeni terminal aç.

- [ ] **Step 3: Git kimliğini repo için ayarla**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox config user.name "kisamedevv"
git -C C:\Users\oxy4f\Desktop\Desk\devblox config user.email "kisamedevv@users.noreply.github.com"
```

- [ ] **Step 4: Submodule'ü init et**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox submodule update --init --recursive
```

Beklenen: `wpfui` klasörü dolu, `git submodule status` `-` ile başlamıyor.

- [ ] **Step 5: Upstream'i olduğu gibi derle (baseline)**

```powershell
dotnet build C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap.sln -c Release
```

Beklenen: `Build succeeded`, `0 Error(s)`. Çıktı exe: `Bloxstrap\bin\Release\net6.0-windows\Corestrap.exe`.

- [ ] **Step 6: Baseline'ı commit'le**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox add docs
git -C C:\Users\oxy4f\Desktop\Desk\devblox commit -m "docs: add DevBlox design and implementation plan"
```

---

### Task 2: Çekirdek kimlik (assembly/exe, proje sabitleri)

**Files:**
- Modify: `Bloxstrap/Bloxstrap.csproj:15`
- Modify: `Bloxstrap/App.xaml.cs:17-23,30`

**Interfaces:**
- Consumes: Task 1 toolchain
- Produces:
  - `App.ProjectName == "DevBlox"`
  - `App.ProjectOwner == "DevBlox"`
  - `App.ProjectRepository == "kisamedevv/devblox"`
  - `App.UninstallKey == @"Software\Microsoft\Windows\CurrentVersion\Uninstall\DevBlox"`
  - Çıktı exe: `DevBlox.exe`

- [ ] **Step 1: csproj assembly adını değiştir**

`Bloxstrap/Bloxstrap.csproj` içinde:

```xml
<AssemblyName>DevBlox</AssemblyName>
```

ve sürümü kendi ilk sürümümüz yap:

```xml
<Version>0.1.0</Version>
<FileVersion>0.1.0</FileVersion>
```

- [ ] **Step 2: App sabitlerini değiştir**

`Bloxstrap/App.xaml.cs` içinde `#if QA_BUILD` bloğunu ve altındaki sabitleri şu değerlerle bırak:

```csharp
#if QA_BUILD
        public const string ProjectName = "DevBlox-QA";
#else
        public const string ProjectName = "DevBlox";
#endif
        public const string ProjectOwner = "DevBlox";
        public const string ProjectRepository = "kisamedevv/devblox";
```

ve:

```csharp
        public const string UninstallKey = $@"Software\Microsoft\Windows\CurrentVersion\Uninstall\DevBlox";
```

- [ ] **Step 3: Derle**

```powershell
dotnet build C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\Bloxstrap.csproj -c Release
```

Beklenen: başarılı; `Bloxstrap\bin\Release\net6.0-windows\DevBlox.exe` var.

- [ ] **Step 4: Sabitleri doğrula**

```powershell
Select-String -Path C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\App.xaml.cs -Pattern 'ProjectName|ProjectOwner|ProjectRepository|UninstallKey'
Test-Path C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\bin\Release\net6.0-windows\DevBlox.exe
```

Beklenen: dört satır beklenen değerleri gösterir; `True`.

- [ ] **Step 5: Commit**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox add Bloxstrap/Bloxstrap.csproj Bloxstrap/App.xaml.cs
git -C C:\Users\oxy4f\Desktop\Desk\devblox commit -m "feat: rebrand core identity to DevBlox"
```

---

### Task 3: Dış URL'leri nötrle, telemetri ve auto-update'i kapat

**Files:**
- Modify: `Bloxstrap/StaticContent.cs:11-24`
- Modify: `Bloxstrap/Models/Persistable/Settings.cs:15,20`
- Modify: `Bloxstrap/App.xaml.cs:146-154`
- Modify: `Bloxstrap/Bootstrapper.cs:1568`
- Modify: `Bloxstrap/Installer.cs:627`
- Modify: `Bloxstrap/UI/ViewModels/Installer/WelcomeViewModel.cs:8`

**Interfaces:**
- Consumes: Task 2 sabitleri
- Produces: `CheckForUpdates = false`, `EnableAnalytics = false`; `StaticContent` yalnızca kendi repo'nu gösterir; `corestrap.app` ve `selvoxel/corestrap` update/link hedefi değil.

- [ ] **Step 1: StaticContent'i kendimize çevir**

`Bloxstrap/StaticContent.cs` içeriği:

```csharp
        public const string WebsiteBase = "https://github.com/kisamedevv/devblox";
        public const string RobloxGroupURL = "https://github.com/kisamedevv/devblox";
        public const string DiscordURL = "https://github.com/kisamedevv/devblox/discussions";
        public const string DownloadURL = "https://github.com/kisamedevv/devblox/releases/latest";
        public const string HelpURL = "https://github.com/kisamedevv/devblox/issues";
        public const string NewsfeedURL = "https://github.com/kisamedevv/devblox/releases.atom";
        public const string NewsURL = "https://github.com/kisamedevv/devblox/releases";
```

- [ ] **Step 2: Varsayılanları kapat**

`Bloxstrap/Models/Persistable/Settings.cs`:

```csharp
        public bool CheckForUpdates { get; set; } = false;
        public bool EnableAnalytics { get; set; } = false;
```

- [ ] **Step 3: Analytics/log host'unu nötrle**

`Bloxstrap/App.xaml.cs` içindeki `ConstructBloxstrapWebUrl()` metodunun gövdesini sabit ve etkisiz hale getir:

```csharp
        public static string ConstructBloxstrapWebUrl()
        {
            return "services.invalid";
        }
```

(`SendStat`/`SendLog` zaten `EnableAnalytics` false iken erken döner.)

- [ ] **Step 4: Kalan corestrap.app linklerini değiştir**

`Bootstrapper.cs:1568` civarındaki yardım URL'sini şu adrese çevir:

```csharp
"[https://github.com/kisamedevv/devblox/issues](https://github.com/kisamedevv/devblox/issues)"
```

`Installer.cs:627` civarındaki "bloxstrap is now corestrap" haber bloğunu kaldır ya da DevBlox'a uyarla; upstream haber linki kalmasın.

`WelcomeViewModel.cs:8` içindeki GitHub bağlantısını:

```csharp
"[github.com/kisamedevv/devblox](https://github.com/kisamedevv/devblox)",
```

- [ ] **Step 5: Derle ve grep ile doğrula**

```powershell
dotnet build C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\Bloxstrap.csproj -c Release
Get-ChildItem C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap -Recurse -Include *.cs | Select-String -Pattern 'corestrap\.app|selvoxel/corestrap'
```

Beklenen: build başarılı. Kalan eşleşmeler yalnızca yorum/tarihsel referans olmalı; **çalışan bir URL veya `ProjectRepository` değeri olmamalı**. `App.xaml.cs` içindeki `ProjectRepository` `kisamedevv/devblox` olmalı.

- [ ] **Step 6: Commit**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox add -A
git -C C:\Users\oxy4f\Desktop\Desk\devblox commit -m "feat: disable telemetry and auto-update, point links to DevBlox"
```

---

### Task 4: Kullanıcıya görünen marka (metinler, README, lisans)

**Files:**
- Modify: `Bloxstrap/Resources/Strings.resx` (görünen `Corestrap` metinleri)
- Modify: `Bloxstrap/**/*.xaml`, `Bloxstrap/**/*.cs` (görünen `Corestrap` token'ları)
- Modify: `README.md`
- Create: `NOTICE`
- Keep: `LICENSE`

**Interfaces:**
- Consumes: Task 2/3
- Produces: Kullanıcı yüzeyinde `Corestrap` kalmamış; MIT atıfı ve Roblox disclaimer'ı mevcut.

- [ ] **Step 1: Görünen `Corestrap` token'larını değiştir (case-sensitive)**

PowerShell ile yalnızca büyük `C` ile yazılan marka token'ını değiştir; `corestrap.app` gibi küçük harfli URL'ler etkilenmez:

```powershell
Get-ChildItem C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap -Recurse -Include *.resx,*.xaml,*.cs |
  ForEach-Object {
    $p = $_.FullName
    $t = Get-Content -Raw -LiteralPath $p
    $n = $t -replace 'Corestrap', 'DevBlox'
    if ($n -ne $t) { Set-Content -NoNewline -LiteralPath $p -Value $n }
  }
```

- [ ] **Step 2: Kalan görünen marka izlerini doğrula**

```powershell
Get-ChildItem C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap -Recurse -Include *.resx,*.xaml |
  Select-String -Pattern 'Corestrap'
```

Beklenen: **hiç eşleşme yok**. `.cs` tarafında kalanlar yalnızca namespace (`Bloxstrap.*`), yorum veya tarihsel migration kodu olabilir.

- [ ] **Step 3: README'yi yeniden yaz**

`README.md` şu iskeletle değiştir (kendi üslubunla doldurabilirsin):

```markdown
# DevBlox

Roblox için alternatif bir bootstrapper. [Corestrap](https://github.com/selvoxel/corestrap)
(eski adıyla Bloxstrap) temel alınmıştır; MIT lisansı altındadır.

> Roblox Corporation ile bağlantılı değildir. "Roblox" ilgili sahiplerinin ticari markasıdır.

## Kurulum
[Releases](https://github.com/kisamedevv/devblox/releases) sayfasından indir ve çalıştır.

## Geliştirme
.NET 6 SDK gerekir:
```powershell
git submodule update --init --recursive
dotnet build Bloxstrap.sln -c Release
```
```

- [ ] **Step 4: NOTICE ekle, LICENSE'ı koru**

`NOTICE`:

```text
DevBlox
This product includes software from Corestrap (formerly Bloxstrap),
Copyright (c) Selvoxel Software and contributors, licensed under the MIT License.
See LICENSE for the full text.
```

`LICENSE` dosyasına dokunma (telif satırı silinmeyecek).

- [ ] **Step 5: Derle ve README/NOTICE varlığını doğrula**

```powershell
dotnet build C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\Bloxstrap.csproj -c Release
Test-Path C:\Users\oxy4f\Desktop\Desk\devblox\NOTICE
Select-String -Path C:\Users\oxy4f\Desktop\Desk\devblox\README.md -Pattern 'DevBlox|MIT|Roblox Corporation'
```

Beklenen: build başarılı, `True`, üç kavram da README'de geçer.

- [ ] **Step 6: Commit**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox add -A
git -C C:\Users\oxy4f\Desktop\Desk\devblox commit -m "feat: rebrand user-facing text, add attribution and disclaimer"
```

---

### Task 5: Yerel kurulum ve smoke test

**Files:**
- No source changes; runtime doğrulama.

**Interfaces:**
- Consumes: Task 2-4 build çıktısı `DevBlox.exe`
- Produces: `%LOCALAPPDATA%\DevBlox` kurulumu, uninstall anahtarı, çalışan UI.

- [ ] **Step 1: Önceki kurulumları kontrol et (çakışma)**

```powershell
Test-Path "$env:LOCALAPPDATA\Corestrap"
Test-Path "$env:LOCALAPPDATA\Bloxstrap"
Test-Path "$env:LOCALAPPDATA\DevBlox"
Get-ChildItem "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall" | Where-Object { $_.PSChildName -match 'Bloxstrap|Corestrap|DevBlox' }
```

Beklenen: DevBlox yok. Varsa önce kaldır veya farklı install yolu seç.

- [ ] **Step 2: Derlenmiş exe'yi çalıştır**

```powershell
Start-Process "C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\bin\Release\net6.0-windows\DevBlox.exe"
```

Beklenen: DevBlox installer penceresi açılır; başlıkta "DevBlox" görünür.

- [ ] **Step 3: Kurulumu tamamla ve dosya sistemini doğrula**

Installer'da varsayılan konumla kur. Sonra:

```powershell
Test-Path "$env:LOCALAPPDATA\DevBlox\DevBlox.exe"
Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\DevBlox" | Select-Object DisplayName, DisplayVersion, Publisher
```

Beklenen: exe var; `DisplayName = DevBlox`, `DisplayVersion = 0.1.0`, `Publisher = DevBlox`.

- [ ] **Step 4: Uygulamayı aç ve ayarları kontrol et**

```powershell
Start-Process "$env:LOCALAPPDATA\DevBlox\DevBlox.exe" -ArgumentList "-settings"
```

Beklenen: Ayarlar penceresi açılır, başlık "DevBlox Settings". "Check for updates" ve analytics seçenekleri **kapalı** gelir (yeni kurulumda `Settings.json` içinde `false`).

- [ ] **Step 5: Ağ hedefini doğrula (loglar)**

```powershell
Get-ChildItem "$env:TEMP\DevBlox\Logs" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 | Get-Content -Tail 60
```

Beklenen: `selvoxel/corestrap` veya `services.corestrap.app` hedefli istek yok. (Roblox API çağrıları normaldir.)

- [ ] **Step 6: Sonucu kaydet (commit yok)**

Bu görev kod değiştirmez. `git status` temiz olmalı; değilse çalışma zamanı dosyalarının repoya girmesini engelle (`.gitignore` kapsamı).

---

### Task 6: Temiz geçmişle GitHub'a yayınla

**Files:**
- Git metadatası; kaynak değişikliği yok.

**Interfaces:**
- Consumes: Task 5 doğrulanmış build
- Produces: `origin` = `https://github.com/kisamedevv/devblox`, tek ilk commit'lik `main`.

- [ ] **Step 1: GitHub CLI'yı kur ve giriş yap**

```powershell
winget install GitHub.cli --silent --accept-source-agreements --accept-package-agreements
gh auth login
```

`gh auth login` interaktif: GitHub.com → HTTPS → browser ile giriş. (Alternatif: PAT.)

- [ ] **Step 2: Tek commit'lik orphan dal oluştur**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox checkout --orphan devblox-main
git -C C:\Users\oxy4f\Desktop\Desk\devblox add -A
git -C C:\Users\oxy4f\Desktop\Desk\devblox commit -m "DevBlox 0.1.0: Corestrap-based Roblox bootstrapper"
```

Beklenen: `git log --oneline` tek satır gösterir; `git submodule status` `wpfui` gitlink'ini korur.

- [ ] **Step 3: Dalı main yap ve remote'u ayarla**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox branch -M main
git -C C:\Users\oxy4f\Desktop\Desk\devblox remote set-url origin https://github.com/kisamedevv/devblox.git
```

- [ ] **Step 4: Boş repo oluştur ve push et**

```powershell
gh repo create kisamedevv/devblox --public --source C:\Users\oxy4f\Desktop\Desk\devblox --remote origin --push
```

Repo zaten varsa: `git -C C:\Users\oxy4f\Desktop\Desk\devblox push -u origin main`.

- [ ] **Step 5: Yayını doğrula**

```powershell
git -C C:\Users\oxy4f\Desktop\Desk\devblox log --oneline
git -C C:\Users\oxy4f\Desktop\Desk\devblox remote -v
gh repo view kisamedevv/devblox --json name,visibility,url,defaultBranchRef
```

Beklenen: tek commit; `origin` doğru; repo public, varsayılan dal `main`.

- [ ] **Step 6: İlk release notunu hazırla (opsiyonel, sonraki adım)**

Otomatik güncelleme kapalı olduğu için ilk release zorunlu değil. İleride:

```powershell
gh release create v0.1.0 C:\Users\oxy4f\Desktop\Desk\devblox\Bloxstrap\bin\Release\net6.0-windows\DevBlox.exe --title "DevBlox 0.1.0" --notes "İlk sürüm."
```

---

## Self-Review Notları

- **Spec kapsaması:** §7.1 → Task 4; §7.2 → Task 2; §7.3 → Task 3; §7.4 → Task 3; §7.5 → Task 1/5; §7.6 → Task 4; §10 → Task 2/3/5.
- **Tip tutarlılığı:** Sabit adları (`ProjectName`, `ProjectRepository`, `UninstallKey`) Task 2'de tanımlanıp Task 3/5'te aynı adlarla kullanılıyor.
- **Test yaklaşımı:** Unit test projesi yok; her görev derleme + grep/dosya sistemi + çalışma anı smoke ile doğrulanıyor. Bu, bir UI marka değişikliği için gerçekçi doğrulama.
