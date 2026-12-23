<div align="center">

# GCam LMC XML

**Google Camera 8.4 APK and XML config for Android.**

A tuned camera setup with 12 built-in profiles for daylight, portraits, macro shots, and night photos.

[![Download Android APK](https://img.shields.io/badge/DOWNLOAD-ANDROID%20APK-2ea44f?style=for-the-badge&logo=android&logoColor=white)](https://github.com/Manjiman-xml/Gcam-lmc-xml-file/blob/main/%23%20%F0%9D%97%9A%F0%9D%97%96%F0%9D%97%AE%F0%9D%97%BA%20%F0%9D%97%9F%F0%9D%97%A0%F0%9D%97%96%20%F0%9D%97%A5%F0%9D%9F%AD%F0%9D%9F%B4%20%E2%80%94%20Download.txt)

[Report a bug](https://github.com/Manjiman-xml/Gcam-lmc-xml-file/issues) · [View source](https://github.com/Manjiman-xml/Gcam-lmc-xml-file)

<sub>APK mirrors (<b># GCam LMC R18</b>): <a href="https://www.dropbox.com/scl/fi/f1wtfoid7thw4v8f2kqsx/gcam.apk?rlkey=rxy3ykbwqs0dgyoconww1pgh9&st=w42evwqr&dl=0">Dropbox</a> · <a href="https://1024terabox.com/s/1qttcHxqijaDtQycByjes2g">TeraBox</a></sub>

</div>

---

## Features

| Image | Night & Video | Controls |
| :--- | :--- | :--- |
| Full-res 100% JPEG with P3 color | Night Sight stacking (up to 20 frames) | 12 switchable color profiles |
| Adjusted sharpness, contrast, and saturation | Forced Astrophotography mode | Separate tuning for front and back cameras |
| Noise reduction and highlight fix turned on | 1080p 30 FPS video and 4K timelapse | Manual focus slider with quick presets |
| Custom AWB and color transform settings | Audio zoom and OIS enabled | Hexagon DSP enabled for processing |

### Profiles

- `MOONLIT NIGHT` — For dark scenes when you want balanced exposure without blowing out lights.
- `SUPER NIGHT` — Brighter night photos with more shadow detail and stronger colors.
- `SUNSET & NATURE` — Warmer tones and richer contrast for golden hour and outdoor shots.
- `MACRO LENS` — Extra sharpening for close-up photos.
- `SKY BLUE` — Brings out blue skies and green foliage.
- `DSLR MAX` — Sharper everyday and portrait shots with custom color settings.
- `AQUA SKY` — Stronger blues and crisp edges for outdoor photos.
- `HD COLOR` — Higher saturation for bright daylight and street photos.
- `GREEN PARK` / `BEAUTY SELFIE` — Natural greens on the back camera, softer look on the selfie camera.
- `PIXEL COLOR` — Closer to standard Pixel colors with balanced white balance.
- `RED APPLE` — Pushes reds a bit more while keeping contrast deep and noise low.
- `BLACK STYLE` — Darker contrast with a light vignette.

### How to install

1. Download **`gcam.apk`** from **`# 𝗚𝗖𝗮𝗺 𝗟𝗠𝗖 𝗥𝟭𝟴 — Download.txt`** (clicking the green button above takes you straight there) using either mirror:
   - [Dropbox](https://www.dropbox.com/scl/fi/f1wtfoid7thw4v8f2kqsx/gcam.apk?rlkey=rxy3ykbwqs0dgyoconww1pgh9&st=w42evwqr&dl=0)
   - [TeraBox](https://1024terabox.com/s/1qttcHxqijaDtQycByjes2g)
2. Download **`riyan-agc84.xml`** from the [latest release](https://github.com/Manjiman-xml/Gcam-lmc-xml-file/releases/latest) or [`configs/riyan-agc84.xml`](./configs/riyan-agc84.xml).
3. Install **`gcam.apk`** on your phone (allow *Install unknown apps* if Android asks).
4. Move **`riyan-agc84.xml`** into this folder:
   ```text
   /Internal Storage/Download/AGC.8.4/configs/
   ```
5. Open the camera app, double-tap the dark space next to the shutter button, pick **`riyan-agc84.xml`**, and tap **Load**.

### Notes

- Built on **AGC 8.4** (`V9.8` — `37fa00e33e`, `2023-08-18`).
- Originally tuned on a **Realme 3 Pro** (`RMX1851` / `sdm710`, Android 11).
- Saves photos at `4000×3000` (back) and `2880×2156` (front), and video at `1080p 30 FPS`.
- Works on other phones that support AGC 8.4, though you might need to tweak white balance or lens IDs depending on your camera sensors.
