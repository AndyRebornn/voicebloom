"""Generate the English and Slovak public landing pages."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESKTOP = "5.2.9"
ANDROID = "0.2.6"
BASE = "https://andyrebornn.github.io/voicebloom/"
RELEASES = "https://github.com/AndyRebornn/voicebloom/releases"
TEXT = {
    "en": {
        "file":"index.html", "other":"sk.html", "otherlang":"sk", "othername":"Slovenčina",
        "title":"Voice Bloom for Windows, macOS and Android",
        "description":"Download Voice Bloom for Windows, macOS and Android. Explore guided voice practice, a live pitch monitor and a private journal.",
        "nav":["Downloads","Practice","Installation","Privacy"],
        "eyebrow":"Voice practice · Windows, macOS & Android",
        "hero":"Your voice, <em>your pace.</em>",
        "lead":"Build a comfortable practice routine with short guided exercises, a live pitch monitor and a private voice journal.",
        "cta":"Choose your download", "notes":"Release notes", "current":"Desktop", "store":"Microsoft Store",
        "caption":"Voice Bloom training workspace",
        "downloadTitle":"Download Voice Bloom", "downloadIntro":"Choose the version for your device.",
        "platforms":[
            ("Windows","Windows 10/11 · x64","Run the installer","Voice-Bloom-Windows-Setup-x64.exe"),
            ("macOS","macOS 12+ · Apple Silicon","Download for Mac","Voice-Bloom-Mac.zip"),
            ("Android","Android 8+ · Preview","Download APK","VoiceBloom-Android-test.apk")
        ],
        "practiceTitle":"A clearer way to practice", "practiceIntro":"Move through a short path at your own pace.",
        "steps":[("01","Choose a focus","Pick comfort, pitch, voice color or everyday speech."),
                 ("02","Practice in steps","Follow the prompts, listen to examples and use the optional live pitch monitor."),
                 ("03","Reflect and return","Mark what felt comfortable, repeat a step or take a break. Your path can resume later.")],
        "installTitle":"Installation guide", "installIntro":"Open the guide for your device.",
        "guides":[
            ("Windows",["Download and open the Windows installer in your preferred browser.","Choose Install, then open Voice Bloom from the Start menu."]),
            ("macOS",["Download and unzip Voice-Bloom-Mac.zip.","Move Voice Bloom into Applications and open it. This build is not notarized by Apple and macOS may display a warning."]),
            ("Android",["Download the APK to your phone and open it from Files.","If Android asks, allow installation from that source and confirm. Use the same signed app for future updates."])
        ],
        "update":"On desktop, use Settings → App updates → Check for updates. Android preview also has an update check in Settings.",
        "community":"Community & contact","privacy":"Privacy policy","github":"GitHub releases",
        "footer":"Voice Bloom · Private practice, at your pace."
    },
    "sk": {
        "file":"sk.html", "other":"index.html", "otherlang":"en", "othername":"English",
        "title":"Voice Bloom pre Windows, macOS a Android",
        "description":"Stiahni si Voice Bloom pre Windows, macOS a Android. Vyskúšaj vedený hlasový tréning, živý monitor výšky a súkromný denník.",
        "nav":["Stiahnutie","Tréning","Inštalácia","Súkromie"],
        "eyebrow":"Hlasový tréning · Windows, macOS a Android",
        "hero":"Tvoj hlas, <em>tvoje tempo.</em>",
        "lead":"Vytvor si pohodlný tréning s krátkymi vedenými cvikmi, živým monitorom výšky a súkromným hlasovým denníkom.",
        "cta":"Vybrať verziu", "notes":"Poznámky k vydaniu", "current":"Počítač", "store":"Microsoft Store",
        "caption":"Tréningový priestor Voice Bloom",
        "downloadTitle":"Stiahnuť Voice Bloom", "downloadIntro":"Vyber si verziu pre svoje zariadenie.",
        "platforms":[
            ("Windows","Windows 10/11 · x64","Spustiť inštalátor","Voice-Bloom-Windows-Setup-x64.exe"),
            ("macOS","macOS 12+ · Apple Silicon","Stiahnuť pre Mac","Voice-Bloom-Mac.zip"),
            ("Android","Android 8+ · Náhľad","Stiahnuť APK","VoiceBloom-Android-test.apk")
        ],
        "practiceTitle":"Prehľadný hlasový tréning", "practiceIntro":"Prejdi krátkou tréningovou cestou vlastným tempom.",
        "steps":[("01","Vyber zameranie","Zvoľ pohodlie, výšku, farbu hlasu alebo bežnú reč."),
                 ("02","Cvič krok za krokom","Sleduj pokyny, vypočuj si ukážky a podľa potreby použi živý monitor výšky."),
                 ("03","Zhodnoť a pokračuj","Označ pohodlný krok, zopakuj ho alebo si oddýchni. Neskôr môžeš pokračovať.")],
        "installTitle":"Inštalačný návod", "installIntro":"Otvor návod pre svoje zariadenie.",
        "guides":[
            ("Windows",["Stiahni a otvor inštalátor Windows v ľubovoľnom prehliadači.","Vyber Inštalovať a potom otvor Voice Bloom z ponuky Štart."]),
            ("macOS",["Stiahni a rozbaľ Voice-Bloom-Mac.zip.","Presuň Voice Bloom do Aplikácií a otvor ho. Apple tento zostavený súbor nenotarizoval, preto sa môže zobraziť upozornenie."]),
            ("Android",["Stiahni APK do telefónu a otvor ho v Súboroch.","Ak sa zobrazí výzva, povoľ inštaláciu z tohto zdroja a potvrď ju. Pri aktualizáciách použi rovnako podpísanú aplikáciu."])
        ],
        "update":"Na počítači otvor Nastavenia → Aktualizácie aplikácie → Skontrolovať aktualizácie. Android má kontrolu aktualizácií tiež v nastaveniach.",
        "community":"Komunita a kontakt","privacy":"Zásady ochrany súkromia","github":"Vydania na GitHube",
        "footer":"Voice Bloom · Súkromný tréning vlastným tempom."
    }
}

def page(lang):
    t = TEXT[lang]
    e = escape
    canonical = BASE + ("" if lang == "en" else "sk.html")
    releases = f"{RELEASES}/tag/v{DESKTOP}"
    cards = []
    for i, (name, detail, action, asset) in enumerate(t["platforms"]):
        url = f"{RELEASES}/download/android-v{ANDROID}/{asset}" if i == 2 else f"{RELEASES}/download/v{DESKTOP}/{asset}"
        version = ANDROID if i == 2 else DESKTOP
        extra = f'<a class="store-link" href="https://apps.microsoft.com/detail/9P48KKDJ2CQ6">{e(t["store"])} ↗</a>' if i == 0 else ""
        cards.append(f'<article class="download-card"><span class="platform-icon" aria-hidden="true">{["⊞","◉","▣"][i]}</span><h3>{e(name)}</h3><p>{e(detail)}</p><span class="version">{version}</span><a class="button" href="{url}" download>{e(action)} <span aria-hidden="true">↓</span></a>{extra}</article>')
    steps = "".join(f'<article><span class="step-number">{n}</span><h3>{e(title)}</h3><p>{e(text)}</p></article>' for n,title,text in t["steps"])
    guides = "".join(f'<details><summary>{e(name)}</summary><ol>' + "".join(f'<li>{e(item)}</li>' for item in items) + '</ol></details>' for name,items in t["guides"])
    nav = "".join(f'<a href="{href}">{e(label)}</a>' for href,label in zip(["#downloads","#practice","#install","privacy.html"],t["nav"]))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["description"])}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="sk" href="{BASE}sk.html">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<link rel="icon" href="icon.png">
<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["description"])}">
<meta property="og:image" content="{BASE}training.png">
<link rel="stylesheet" href="style.css">
<script src="motion.js" defer></script>
</head>
<body>
<header class="site-header"><div class="header-inner">
<a class="brand" href="{e(t["file"])}"><img src="icon.png" alt=""> <span>Voice Bloom</span></a>
<nav aria-label="{e(t["nav"][0])}">{nav}</nav>
<a class="language" hreflang="{t["otherlang"]}" lang="{t["otherlang"]}" href="{t["other"]}">{e(t["othername"])}</a>
</div></header>
<main>
<section class="hero"><div class="hero-inner">
<div class="intro"><p class="eyebrow">{e(t["eyebrow"])}</p><h1>{t["hero"]}</h1>
<p class="lead">{e(t["lead"])}</p>
<div class="hero-actions"><a class="button" href="#downloads">{e(t["cta"])} ↓</a><a class="text-link" href="{releases}">{e(t["notes"])} ↗</a></div>
<p class="meta">{e(t["current"])} {DESKTOP} · Android {ANDROID}</p></div>
<figure><img src="training.png" alt="{e(t["caption"])}" width="1000" height="650"><figcaption>{e(t["caption"])}</figcaption></figure>
</div></section>
<section class="section" id="downloads"><div class="section-heading"><p class="eyebrow">Voice Bloom</p><h2>{e(t["downloadTitle"])}</h2><p>{e(t["downloadIntro"])}</p></div>
<div class="download-grid">{"".join(cards)}</div></section>
<section class="section practice-section" id="practice"><div class="section-heading"><h2>{e(t["practiceTitle"])}</h2><p>{e(t["practiceIntro"])}</p></div><div class="steps">{steps}</div></section>
<section class="section install-section" id="install"><div class="section-heading"><h2>{e(t["installTitle"])}</h2><p>{e(t["installIntro"])}</p></div>
<div class="guides">{guides}</div><p class="tip">{e(t["update"])}</p></section>
</main>
<footer><div class="footer-inner"><p>{e(t["footer"])}</p><nav aria-label="{e(t["community"])}">
<a href="https://discord.gg/yWVZrRBNWK" rel="noopener noreferrer">Discord</a>
<a href="https://www.instagram.com/myvoicebloom/" rel="noopener noreferrer">Instagram</a>
<a href="mailto:voicebloom.contact@gmail.com">Email</a>
<a href="{RELEASES}">{e(t["github"])}</a>
<a href="privacy.html">{e(t["privacy"])}</a></nav></div></footer>
</body></html>
'''

if __name__ == "__main__":
    for lang in TEXT:
        (ROOT / TEXT[lang]["file"]).write_text(page(lang))
