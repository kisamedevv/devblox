<p align="center">
  <img src="branding/devblox-icon.png" width="96" alt="DevBlox logo">
</p>

<h1 align="center">DevBlox</h1>

Roblox için alternatif bir bootstrapper. [Corestrap](https://github.com/selvoxel/corestrap)
(eski adıyla Bloxstrap) temel alınmıştır ve MIT lisansı altındadır.

> **Roblox Corporation ile bağlantılı değildir.** "Roblox" ilgili sahiplerinin
> ticari markasıdır. Bu proje topluluk tarafından geliştirilen bir çataldır (fork).

## Özellikler

- Roblox Player ve Studio için alternatif başlatıcı
- Fast Flags yönetimi
- Özel temalar, yazı tipleri ve entegrasyonlar
- Sunucu konumu, Rich Presence ve daha fazlası

## Kurulum

1. [Releases](https://github.com/kisamedevv/devblox/releases) sayfasından en son
   `DevBlox.exe` dosyasını indir.
2. Çalıştır ve kurulum sihirbazını takip et.
3. Roblox'u her zamanki gibi başlat — DevBlox devreye girer.

> İlk sürümler **imzasız** olduğu için Windows SmartScreen uyarısı gösterebilir.
> "Daha fazla bilgi" → "Yine de çalıştır" ile devam edebilirsin.

## Geliştirme

Gereksinimler: **.NET 6 SDK** (6.0.428) ve Git.

```powershell
git clone --recursive https://github.com/kisamedevv/devblox.git
cd devblox
dotnet build Bloxstrap.sln -c Release
```

Çıktı: `Bloxstrap/bin/Release/net6.0-windows/DevBlox.exe`

## Lisans ve atıf

MIT lisansı altındadır. Orijinal proje Corestrap/Bloxstrap'e ait telif hakkı
korunmuştur; ayrıntılar için [LICENSE](LICENSE) ve [NOTICE](NOTICE) dosyalarına bak.
