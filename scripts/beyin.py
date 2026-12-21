"""Aynı soruyu birkaç ücretsiz yapay zekâya sorar, cevapları cevaplar/ klasörüne yazar.

Anahtarlar GitHub secret olarak gelir:
  OPENROUTER_API_KEY  (zorunlu)  - DeepSeek, Qwen, Llama, Gemma vb. ücretsiz modeller
  GEMINI_API_KEY      (isteğe bağlı) - Google'ın kendi ücretsiz Gemini API'si
  GROQ_API_KEY        (isteğe bağlı) - Groq'un ücretsiz Llama vb. modelleri
"""
import datetime
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

SORU = (os.environ.get("SORU") or "").strip()
BAGLAM = (os.environ.get("BAGLAM") or "").strip()
MAKS = int(os.environ.get("MODEL_SAYISI") or "5")
OR_KEY = (os.environ.get("OPENROUTER_API_KEY") or "").strip()
GEMINI_KEY = (os.environ.get("GEMINI_API_KEY") or "").strip()
GROQ_KEY = (os.environ.get("GROQ_API_KEY") or "").strip()

# Her aileden en fazla bir ücretsiz model seçilir, bu sırayla.
AILELER = ["deepseek", "qwen", "llama", "gemma", "glm", "gpt-oss", "mistral", "nemotron", "kimi"]

SISTEM = (
    "Sen bir beyin fırtınası ekibinin üyesisin. Türkçe cevap ver. "
    "Somut, uygulanabilir fikirler ver; her fikir için ilk adımı, gereken parayı ve "
    "riskini kısaca yaz. Genel geçer tavsiye verme."
)


def istek(url, veri, basliklar, deneme=3):
    govde = json.dumps(veri).encode()
    for i in range(deneme):
        req = urllib.request.Request(url, data=govde, headers=basliklar, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            mesaj = e.read().decode(errors="replace")[:300]
            if e.code in (429, 502, 503) and i < deneme - 1:
                time.sleep(20 * (i + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {mesaj}")
    raise RuntimeError("cevap alınamadı")


def ucretsiz_modeller():
    req = urllib.request.Request("https://openrouter.ai/api/v1/models")
    with urllib.request.urlopen(req, timeout=60) as r:
        veri = json.loads(r.read().decode())["data"]
    ucretsiz = [m["id"] for m in veri if m["id"].endswith(":free")]
    secilen = []
    for aile in AILELER:
        adaylar = [m for m in ucretsiz if aile in m.lower()]
        if adaylar:
            # En büyük/yeni olanı kabaca seç: isimde en yüksek sayı
            adaylar.sort(key=lambda s: [int(x) for x in re.findall(r"\d+", s)] or [0], reverse=True)
            secilen.append(adaylar[0])
        if len(secilen) >= MAKS:
            break
    if not secilen:
        secilen = ["openrouter/free"]
    return secilen


def openrouter_sor(model, mesajlar):
    c = istek(
        "https://openrouter.ai/api/v1/chat/completions",
        {"model": model, "messages": mesajlar},
        {"Authorization": f"Bearer {OR_KEY}", "Content-Type": "application/json",
         "X-Title": "beyin-firtinasi"},
    )
    return c["choices"][0]["message"]["content"]


def gemini_sor(mesajlar):
    metin = "\n\n".join(m["content"] for m in mesajlar)
    c = istek(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
        {"contents": [{"parts": [{"text": metin}]}]},
        {"x-goog-api-key": GEMINI_KEY, "Content-Type": "application/json"},
    )
    return c["candidates"][0]["content"]["parts"][0]["text"]


def groq_sor(mesajlar):
    c = istek(
        "https://api.groq.com/openai/v1/chat/completions",
        {"model": "llama-3.3-70b-versatile", "messages": mesajlar},
        {"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"},
    )
    return c["choices"][0]["message"]["content"]


def main():
    if not SORU:
        sys.exit("Soru boş.")
    if not OR_KEY:
        sys.exit("OPENROUTER_API_KEY secret'ı eklenmemiş.")
    kullanici = SORU + (f"\n\nBağlam:\n{BAGLAM}" if BAGLAM else "")
    mesajlar = [{"role": "system", "content": SISTEM}, {"role": "user", "content": kullanici}]

    gorevler = [(m, lambda m=m: openrouter_sor(m, mesajlar)) for m in ucretsiz_modeller()]
    if GEMINI_KEY:
        gorevler.append(("google/gemini-2.5-flash (Gemini API)", lambda: gemini_sor(mesajlar)))
    if GROQ_KEY:
        gorevler.append(("groq/llama-3.3-70b", lambda: groq_sor(mesajlar)))

    an = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d_%H%M")
    klasor = pathlib.Path("cevaplar") / an
    klasor.mkdir(parents=True, exist_ok=True)
    ozet = [f"# Soru\n\n{SORU}\n"]
    if BAGLAM:
        ozet.append(f"## Bağlam\n\n{BAGLAM}\n")
    sonuc = {"soru": SORU, "baglam": BAGLAM, "zaman": an, "cevaplar": []}
    for ad, fn in gorevler:
        print(f"-> {ad}", flush=True)
        try:
            cevap = fn().strip()
            durum = "ok"
        except Exception as e:  # bir model düşerse diğerleri devam eder
            cevap, durum = f"(hata: {e})", "hata"
        print(f"   {durum}, {len(cevap)} karakter", flush=True)
        sonuc["cevaplar"].append({"model": ad, "durum": durum, "cevap": cevap})
        ozet.append(f"\n---\n\n## {ad}\n\n{cevap}\n")
        time.sleep(4)  # ücretsiz dakika sınırına takılmamak için
    (klasor / "cevaplar.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2))
    (klasor / "cevaplar.md").write_text("".join(ozet))
    print(f"Kaydedildi: {klasor}")


if __name__ == "__main__":
    main()
