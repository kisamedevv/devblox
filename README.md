<p align="center">
  <img src="branding/banner.png" alt="DevBlox" width="100%">
</p>

<p align="center">
  <a href="https://github.com/kisamedevv/devblox/releases/latest"><img src="https://img.shields.io/github/v/release/kisamedevv/devblox?style=for-the-badge&color=6E56CF&labelColor=0A0F1E" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/kisamedevv/devblox?style=for-the-badge&color=22D3EE&labelColor=0A0F1E" alt="Lisans"></a>
  <img src="https://img.shields.io/badge/platform-Windows%2010%2F11-3D74E0?style=for-the-badge&labelColor=0A0F1E" alt="Platform">
  <img src="https://img.shields.io/badge/.NET-6.0-512BD4?style=for-the-badge&labelColor=0A0F1E" alt=".NET 6">
  <a href="https://github.com/kisamedevv/devblox/releases"><img src="https://img.shields.io/github/downloads/kisamedevv/devblox/total?style=for-the-badge&color=8B5CF6&labelColor=0A0F1E" alt="İndirmeler"></a>
</p>

<p align="center">
  <b>Roblox için modern, hafif ve özelleştirilebilir bir bootstrapper.</b><br>
  <sub><a href="https://github.com/selvoxel/corestrap">Corestrap</a> (eski adıyla Bloxstrap) tabanlı, topluluk yapımı bir fork.</sub>
</p>

<p align="center">
  <a href="https://github.com/kisamedevv/devblox/releases/latest"><img src="https://img.shields.io/badge/%E2%AC%87%20DevBlox%20indir-6E56CF?style=for-the-badge&labelColor=0A0F1E" alt="İndir"></a>
</p>

---

## ✨ Özellikler

| | |
|---|---|
| 🚀 **Alternatif başlatıcı** | Roblox Player ve Studio'yu DevBlox üzerinden başlatır. |
| ⚙️ **Motor ayarları** | Fast Flags ile MSAA, doku kalitesi, render modu ve daha fazlası. |
| 🎨 **Görünüm** | Tema, dil, bootstrapper stili, simge ve başlık. |
| 🧩 **Modlar** | Eski karakter sesleri, imleçler, avatar editörü, emoji ve özel yazı tipi. |
| 💬 **Discord Rich Presence** | Oyun, sunucu ve hesap bilgisini Discord profiline taşır. |
| 📍 **Sunucu bilgisi** | Sunucu tipi, ID ve konum; oyun geçmişinden tek tıkla yeniden katılma. |
| 🔗 **Kısayollar** | Masaüstü ve başlangıç menüsü kısayolları, Roblox ikonlarını çıkarma. |
| 🔒 **Sade ve kapalı** | Bu forkta otomatik güncelleme ve telemetri **kapalı**. |

## 🖼️ Ekran görüntüsü

<p align="center">
  <img src="branding/settings.png" alt="DevBlox ayarları" width="780">
</p>

## 📥 Kurulum

1. [**Releases**](https://github.com/kisamedevv/devblox/releases/latest) sayfasından `DevBlox.exe` dosyasını indir.
2. Çalıştır ve kurulum sihirbazını takip et.
3. Roblox'u her zamanki gibi başlat — DevBlox otomatik devreye girer.

> [!NOTE]
> İlk sürümler **imzasız** olduğu için Windows SmartScreen uyarabilir.
> **Daha fazla bilgi → Yine de çalıştır** ile devam edebilirsin.

## 🎮 Nasıl çalışır?

DevBlox kurulduktan sonra Roblox'u normal şekilde başlatman yeterlidir. DevBlox araya girer,
motor ayarlarını ve modlarını uygular, ardından oyunu açar. Roblox'un dosyalarını kalıcı olarak
değiştirmez; modlar yalnızca başlatma anında uygulanır.

### Ayarlar

- **Görünüş** — global tema, dil, bootstrapper stili, simge ve başlık.
- **Bootstrapper** — davranış, onay isteme, arka plan güncellemeleri, yeniden kurma.
- **Motor Ayarları** — Fast Flags: MSAA, doku kalitesi, render modu, ölçeklendirme.
- **Entegrasyonlar** — Discord Rich Presence, sunucu konumu, masaüstü uygulaması.
- **Modlar** — karakter sesleri, imleçler, avatar editörü, emoji, özel yazı tipi.
- **Kısayollar** — masaüstü/başlangıç menüsü kısayolları ve ikon çıkarma.

## 🛠️ Geliştirme

Gereksinimler: **.NET 6 SDK** (`6.0.428`) ve Git.

```powershell
git clone --recursive https://github.com/kisamedevv/devblox.git
cd devblox
dotnet build Bloxstrap.sln -c Release
```

Tek dosya olarak yayınlamak için:

```powershell
dotnet publish -p:PublishSingleFile=true -r win-x64 -c Release --self-contained false .\Bloxstrap\Bloxstrap.csproj
```

Çıktı: `Bloxstrap/bin/Release/net6.0-windows/win-x64/publish/DevBlox.exe`

## ❓ SSS

**Roblox'u her seferinde DevBlox'tan mı açmam gerek?**
Hayır. Kurulumdan sonra Roblox'u normal şekilde başlatabilirsin; DevBlox otomatik devreye girer.

**Otomatik güncelleme var mı?**
Bu forkta kapalı. Yeni sürümleri [Releases](https://github.com/kisamedevv/devblox/releases) sayfasından takip edebilirsin.

**Veri topluyor mu?**
Hayır. Telemetri ve analitik varsayılan olarak kapalı.

**SmartScreen neden uyarıyor?**
Exe imzasız olduğu için. "Yine de çalıştır" ile devam edebilirsin.

**Nasıl kaldırırım?**
Windows Ayarlar → Uygulamalar → DevBlox, ya da `DevBlox.exe -uninstall`.

## 🙏 Atıf

DevBlox, [Corestrap](https://github.com/selvoxel/corestrap) (eski adıyla
[Bloxstrap](https://github.com/bloxstraplabs/bloxstrap)) üzerine kuruludur.
Orijinal proje **Selvoxel Software** ve katkıda bulunanlara aittir; MIT lisansı
altında dağıtılır. Ayrıntılar için [LICENSE](LICENSE) ve [NOTICE](NOTICE) dosyalarına bak.

Arayüz için [WPF UI](https://github.com/lepo-co/wpfui) kullanılır.

## ⚠️ Yasal uyarı

DevBlox, **Roblox Corporation** ile bağlantılı değildir. "Roblox" ve ilgili markalar
ilgili sahiplerine aittir. Bu proje topluluk tarafından geliştirilen bir çataldır (fork)
ve hiçbir garanti vermez.

<p align="center"><sub>DevBlox · MIT · Roblox ile bağlantılı değildir.</sub></p>
