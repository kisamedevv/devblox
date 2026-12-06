# DevBlox — Corestrap (eski Bloxstrap) fork & rebrand tasarımı

- **Tarih:** 2026-12-06
- **Durum:** Onay bekliyor
- **Seçilen yaklaşım:** C — Katmanlı rebrand

## 1. Neden / amaç

Roblox için alternatif bir bootstrapper'ı (Bloxstrap, artık **Corestrap**) fork'layıp
**DevBlox** adıyla kendi markamız altında GitHub'da halka açık paylaşmak.

Hedef, sıfırdan bir launcher yazmak değil; olgun, çalışan bir tabanı alıp
kullanıcının gördüğü her yüzeyi tutarlı biçimde DevBlox yapmak ve projenin
upstream'e bağımlı kalmadan kendi sürümleriyle yaşamasını sağlamak.

## 2. Hedefler

- Kullanıcının gördüğü her yüzey (isim, pencere başlıkları, ikon, Hakkında,
  README, release notları) **DevBlox**.
- Uygulama kendi GitHub releases'inden güncellenir; upstream'e asla güncellenmez.
- Repo GitHub'da public, temiz geçmişle, yerelde `dotnet build` ile derlenebilir.
- MIT lisansına tam uyum: orijinal telif ve `LICENSE` korunur, atıf eklenir.
- Roblox ile bağlantılı olmadığına dair net disclaimer.

## 3. Kapsam dışı (non-goals)

- İlk sürümde yeni özellik geliştirmek (upstream davranışı korunur).
- Kod imzalama sertifikası (ilk fazda yok; SmartScreen uyarısı kabul).
- FFlag istismarı, anti-cheat atlatma, client injection gibi riskli değişiklikler.
- macOS/Linux desteği (upstream WPF, Windows-only).

## 4. Başarısızlık tanımı (anti-goals)

- Kullanıcıların yanlışlıkla upstream Corestrap/Bloxstrap'e güncellenmesi.
- Markanın yarım kalması (bir yerde hâlâ "Corestrap" veya "Bloxstrap" görünmesi).
- Lisans/telif ihlali.
- Build veya release'in kırık olması.

## 5. Kısıtlar

- **.NET 6** (`global.json` → SDK 6.0.428), WPF + WinForms, Windows-only.
- `wpfui` bir **git submodule**; build öncesi init gerekir.
- Mevcut assembly adı `Corestrap`, sürüm `2.12.0`.
- Lisans **MIT** (telif bildirimi korunmalı).
- Roblox ticari markası: resmi olmadığımızı belirtmeliyiz.
- Bu makinede **.NET SDK kurulu değil**; kurulacak. Git mevcut.

## 6. Değerlendirilen yaklaşımlar

| # | Yaklaşım | Artı | Eksi |
|---|----------|------|------|
| A | Sadece görünen yüz | Hızlı, düşük risk | AppData/registry/eski isimler kalır, yarım iş hissi |
| B | Tam kimlik (tek seferde) | "Gerçek ürün" hissi | Çok dosya, XAML/resource/registry riski, geri alması zor |
| **C** | **Katmanlı rebrand (seçilen)** | Dengeli, kırılırsa geri alınabilir, temiz görünür | Biraz daha plan ister |

C seçildi: public bir projede yarım marka kötü durur; ama her şeyi tek commit'te
çevirmek gereksiz risk. Katmanlı ilerleyip her katmanı ayrı doğrularız.

## 7. Seçilen tasarım (C)

### 7.1 Kullanıcı yüzeyi (1. katman)

- `AssemblyName` / exe adı: `DevBlox`.
- Pencere başlıkları, `Resources/Strings.resx` metinleri, "Hakkında" ekranı.
- `App.ico` ve wordmark: ilk fazda placeholder (mevcut ikon + DevBlox yazısı),
  özel logo sonraki faz.
- README, repo açıklaması, release notları.
- Başlat menüsü kısayolu ve kaldırma (uninstall) görünen adı.

### 7.2 İç kimlik (2. katman, ayrı commit'ler)

1. Exe/assembly adı, `AppData` klasör adı (`%LOCALAPPDATA%\DevBlox`),
   uninstall registry anahtarı
   (`HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\DevBlox`),
   updater URL'leri.
2. Namespace'ler (`Bloxstrap.*` → `DevBlox.*`) — ayrı ve geri alınabilir commit.
3. Eski ayarları taşıma (gerekirse) — `Corestrap`/`Bloxstrap` klasöründen
   tek seferlik göç; ilk sürümde zorunlu değil.

### 7.3 Updater (kritik)

- Güncelleme kontrolü kendi repo'muzun GitHub Releases API'sine bakar.
- Upstream `selvoxel/corestrap` asla güncelleme hedefi olmaz.
- **İlk public sürümde otomatik güncelleme kapalı**: upstream hedefi nötrlenir,
  güncelleme kontrolü gizlenir/devre dışı bırakılır. İleride kendi Releases'e
  bağlanarak açılır.

### 7.4 Dış URL'ler / telemetri

- `corestrap.app`, Discord, Crowdin vb. bizim olmayan bağlantılar gözden geçirilir;
  kaldırılır veya nötrlenir.
- Varsa analytics/telemetri kapatılır.
- Roblox'a ait API endpoint'leri korunur (işlev için gerekli).

### 7.5 Build & release

- .NET 6 SDK kurulumu, `git submodule update --init`, `dotnet build`.
- Mevcut GitHub Actions CI'ı uyarlanır; tag'de release artifact üretir.
- İmzasız .exe (SmartScreen uyarısı bilinçli kabul).

### 7.6 Yasal / atıf

- `LICENSE` (MIT) korunur; `NOTICE` eklenir:
  "Based on Corestrap (formerly Bloxstrap), © pizzaboxer/selvoxel contributors, MIT."
- README'de "Roblox Corporation ile bağlantılı değildir" disclaimer'ı.

## 8. Builder'a bırakılan kararlar (benim çağrılarım)

- Proje konumu: `C:\Users\oxy4f\Desktop\Desk\devblox`.
- İlk fazda placeholder marka görselleri; özel logo sonra.
- Namespace rename ayrı faz.
- Updater kendi repoya yönlendirilir, imzasız release.

## 9. Karara bağlananlar ve kalan

**Karara bağlandı:**

- Taban: `selvoxel/corestrap` (eski Bloxstrap), `main` dalı; başlangıç commit'i
  clone sırasında sabitlenip dokümante edilir.
- Repo sahibi: `kisamedevv` (GitHub hesabı); repo: `devblox`
  → `https://github.com/kisamedevv/devblox`.
- Repo geçmişi: **temiz tek ilk commit** (upstream git geçmişi taşınmaz;
  MIT atıfı `NOTICE`/README'de korunur).
- İlk public sürümde otomatik güncelleme: **kapalı**.

**Kalan:**

- Logo/ikon hazır mı, yoksa placeholder ile mi başlayalım? (Varsayılan: placeholder)
- Tasarım dokümanı onayı.

## 10. Kabul kriterleri

- `dotnet build` hatasız tamamlanır.
- Uygulama açılır; başlık ve Hakkında "DevBlox" gösterir.
- `%LOCALAPPDATA%\DevBlox` oluşur; uninstall anahtarı
  `HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\DevBlox`.
- Güncelleme kontrolü kod düzeyinde kendi repo'yu hedefler (kanıt: ilgili sabit/URL).
- README + LICENSE + NOTICE doğru; disclaimer mevcut.
- Public repoda temiz bir ilk commit ve release artifact.
