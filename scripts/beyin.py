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
ZAMAN_ASIMI = 120  # tek bir cevap için en fazla bekleme (saniye)
TOPLAM_SURE = 12 * 60  # bütün iş için en fazla süre (saniye)
BASLANGIC = time.time()

# Her aileden en fazla bir ücretsiz model seçilir, bu sırayla.
AILELER = ["deepseek", "qwen", "llama", "gemma", "glm", "gpt-oss", "mistral", "nemotron", "kimi"]

SISTEM = (
    "Sen bir beyin fırtınası ekibinin üyesisin. Türkçe cevap ver. "
    "Somut, uygulanabilir fikirler ver; her fikir için ilk adımı, gereken parayı ve "
    "riskini kısaca yaz. Genel geçer tavsiye verme."
)


def istek(url, veri, basliklar, deneme=2):
    govde = json.dumps(veri).encode()
    for i in range(deneme):
        req = urllib.request.Request(url, data=govde, headers=basliklar, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=ZAMAN_ASIMI) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            mesaj = e.read().decode(errors="replace")[:300]
            if e.code in (429, 502, 503) and i < deneme - 1:
                time.sleep(30)
                continue
            raise RuntimeError(f"HTTP {e.code}: {mesaj}")
    raise RuntimeError("cevap alınamadı")


ATLA = ["rerank", "toolcall", "decider", "embed", "guard", "1.7b", "nano", "lite", "omni"]


def ucretsiz_modeller():
    """Denenecek ücretsiz modeller: önce sevilen aileler, sonra diğerleri, en sonda OpenRouter'ın ücretsiz yönlendiricisi."""
    req = urllib.request.Request("https://openrouter.ai/api/v1/models")
    with urllib.request.urlopen(req, timeout=60) as r:
        veri = json.loads(r.read().decode())["data"]
    ucretsiz = [m["id"] for m in veri if m["id"].endswith(":free")]
    ucretsiz = [m for m in ucretsiz if not any(a in m.lower() for a in ATLA)]
    print("Ücretsiz modeller:", ", ".join(ucretsiz) or "yok", flush=True)

    def sayi(s):
        return [int(x) for x in re.findall(r"\d+", s)] or [0]

    sirali = []
    for aile in AILELER:
        sirali += sorted([m for m in ucretsiz if aile in m.lower() and m not in sirali], key=sayi, reverse=True)
    sirali += [m for m in ucretsiz if m not in sirali]
    sirali += ["openrouter/free", "openrouter/free", "openrouter/free"]
    return sirali


def aile_adi(model):
    for aile in AILELER:
        if aile in model.lower():
            return aile
    return model.split("/")[0]


def openrouter_sor(model, mesajlar):
    c = istek(
        "https://openrouter.ai/api/v1/chat/completions",
        {"model": model, "messages": mesajlar, "max_tokens": 3000, "reasoning": {"effort": "low"}},
        {"Authorization": f"Bearer {OR_KEY}", "Content-Type": "application/json",
         "X-Title": "beyin-firtinasi"},
    )
    metin = c["choices"][0]["message"]["content"] or ""
    if not metin.strip():
        raise RuntimeError("boş cevap")
    return metin, c.get("model") or model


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

    an = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d_%H%M")
    klasor = pathlib.Path("cevaplar") / an
    klasor.mkdir(parents=True, exist_ok=True)
    ozet = [f"# Soru\n\n{SORU}\n"]
    if BAGLAM:
        ozet.append(f"## Bağlam\n\n{BAGLAM}\n")
    sonuc = {"soru": SORU, "baglam": BAGLAM, "zaman": an, "cevaplar": [], "denemeler": []}

    def kaydet():
        (klasor / "cevaplar.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2))
        (klasor / "cevaplar.md").write_text("".join(ozet))

    def ekle(ad, cevap):
        sonuc["cevaplar"].append({"model": ad, "durum": "ok", "cevap": cevap})
        ozet.append(f"\n---\n\n## {ad}\n\n{cevap}\n")
        kaydet()

    kaydet()

    # OpenRouter: MAKS farklı aileden cevap gelene kadar dene (günlük 50 istek sınırını korumak için en fazla 14 deneme)
    alinan_aileler = set()
    deneme = 0
    for model in ucretsiz_modeller():
        if len(alinan_aileler) >= MAKS or deneme >= 14:
            break
        if time.time() - BASLANGIC > TOPLAM_SURE:
            print("Süre doldu, eldeki cevaplarla bitiriliyor.", flush=True)
            break
        if model != "openrouter/free" and aile_adi(model) in alinan_aileler:
            continue
        deneme += 1
        print(f"-> {model}", flush=True)
        try:
            cevap, gercek = openrouter_sor(model, mesajlar)
            aile = aile_adi(gercek)
            if aile in alinan_aileler:
                print(f"   {gercek} zaten var, atlandı", flush=True)
                continue
            alinan_aileler.add(aile)
            ekle(gercek, cevap.strip())
            print(f"   ok ({gercek}), {len(cevap)} karakter", flush=True)
        except Exception as e:
            sonuc["denemeler"].append({"model": model, "hata": str(e)[:300]})
            kaydet()
            print(f"   hata: {str(e)[:150]}", flush=True)
        time.sleep(4)

    for ad, fn in ([("google/gemini (Gemini API)", lambda: gemini_sor(mesajlar))] if GEMINI_KEY else []) + \
                  ([("groq/llama-3.3-70b", lambda: groq_sor(mesajlar))] if GROQ_KEY else []):
        print(f"-> {ad}", flush=True)
        try:
            ekle(ad, fn().strip())
        except Exception as e:
            sonuc["denemeler"].append({"model": ad, "hata": str(e)[:300]})

    if not sonuc["cevaplar"]:
        print("Hiçbir modelden cevap alınamadı.", flush=True)
    (klasor / "cevaplar.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2))
    (klasor / "cevaplar.md").write_text("".join(ozet))
    print(f"Kaydedildi: {klasor}")


if __name__ == "__main__":
    main()
