# Voice Bloom website

Public landing page and downloads for Voice Bloom.

- [Website](https://andyrebornn.github.io/voicebloom/)
- [Slovenská stránka](https://andyrebornn.github.io/voicebloom/sk.html)
- [Microsoft Store listing](https://apps.microsoft.com/detail/9P48KKDJ2CQ6)
- [Downloads and release notes](https://github.com/AndyRebornn/voicebloom/releases)
- [Privacy policy](https://andyrebornn.github.io/voicebloom/privacy.html)

## Current versions

| Platform | Version | Download |
| --- | --- | --- |
| Windows x64 | 5.2.9 | [Installer](https://github.com/AndyRebornn/voicebloom/releases/download/v5.2.9/Voice-Bloom-Windows-Setup-x64.exe) |
| macOS Apple Silicon | 5.2.9 | [App ZIP](https://github.com/AndyRebornn/voicebloom/releases/download/v5.2.9/Voice-Bloom-Mac.zip) |
| Android preview | 0.2.6 | [APK](https://github.com/AndyRebornn/voicebloom/releases/download/android-v0.2.6/VoiceBloom-Android-test.apk) |

## Maintain the site

Edit `site/generate.py` and `style.css`, then run `python3 site/generate.py` to regenerate the English and Slovak pages. GitHub Pages serves the root of `main`.

Publish and verify release assets before changing `desktop.json`, `android.json` or the generated download links. The Windows installer workflow builds and tests the installer when the Windows ZIP changes. The desktop source is maintained separately in the private Voice Bloom repository.
