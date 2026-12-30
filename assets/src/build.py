#!/usr/bin/env python3
"""Render the README images from this file with headless Chrome: python3 assets/src/build.py"""
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

T = {
    "en": dict(
        title="Create prompts that<br>get <b>real results.</b>",
        sub="It asks the right questions.<br>You get a prompt that works.",
        ask="“Write me a prompt for an agent that cleans up my Downloads folder.”",
        without="Without PromptMe", with_="With PromptMe",
        bad_head="The AI guesses", good_head="The AI asks",
        bad=[("Sets a 30-day limit for files", "You never said that"),
             ("Tells the agent to act without asking", "You never said that")],
        bad_end="You find out after your files have moved.",
        q="Should the agent delete files, or only move them?",
        s="I suggest: only move them. A deleted file is gone, a moved one you can put back.",
        ok="ok", good_end="“Never delete anything. Only move files into folders by type.”",
        steps=[("Say what you need", "One messy sentence is enough."),
               ("Answer a few questions", "Each comes with a suggestion. Agree? Type “ok”."),
               ("Paste your prompt", "Built on the framework that fits your task.")]),
    "pl": dict(
        title="Twórz prompty,<br>które dają<br><b>realny efekt.</b>",
        sub="PromptMe zada właściwe pytania.<br>Ty dostaniesz prompt, który działa.",
        ask="„Napisz mi prompt dla agenta, który posprząta mój folder Pobrane”.",
        without="Bez PromptMe", with_="Z PromptMe",
        bad_head="AI zgaduje", good_head="AI pyta",
        bad=[("Ustala limit 30 dni dla plików", "Tego nie było w prośbie"),
             ("Każe agentowi działać bez pytania", "Tego nie było w prośbie")],
        bad_end="Dowiadujesz się, gdy pliki już zmieniły miejsce.",
        q="Czy agent ma usuwać pliki, czy tylko je przenosić?",
        s="Proponuję: tylko przenosić. Usunięty plik przepada, przeniesiony można przywrócić.",
        ok="ok", good_end="„Niczego nie usuwaj. Tylko przenoś pliki do folderów według typu”.",
        steps=[("Powiedz, czego chcesz", "Wystarczy jedno nieskładne zdanie."),
               ("Odpowiedz na kilka pytań", "Każde ma podpowiedź. Pasuje? Piszesz „ok”."),
               ("Wklej gotowy prompt", "Ułożony we frameworku dobranym do zadania.")]),
}

CSS = """
*{box-sizing:border-box;margin:0}
html,body{background:transparent}
body{width:1280px;font-family:system-ui,sans-serif;color:#f4f1ec;-webkit-font-smoothing:antialiased}
.panel{background:#161b22;border-radius:28px;overflow:hidden;position:relative}
b{color:#ff8a3d;font-weight:inherit}
.hero{height:640px;background:#0f1216 url(scene.jpg) right center/cover}
.hero .t{position:absolute;left:64px;top:50%;transform:translateY(-50%);width:560px}
.name{font-size:34px;font-weight:800;margin-bottom:26px}
.hero h1{font-size:54px;line-height:1.08;font-weight:800;letter-spacing:-1.2px}
.hero p{font-size:26px;line-height:1.4;color:#b9b4ac;margin-top:26px}
.diff{padding:44px}
.ask{font-size:29px;font-weight:600;text-align:center;margin-bottom:34px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.card{border-radius:22px;padding:32px;background:#0f1216;display:flex;flex-direction:column}
.card.good{background:#241a12;box-shadow:inset 0 0 0 2px #ff8a3d}
.tag{font-size:20px;color:#a29d95;font-weight:600}.good .tag{color:#ff8a3d}.good .row{background:#38271a}
.card h2{font-size:38px;font-weight:800;margin:4px 0 22px;letter-spacing:-.5px}
.row{background:#1c222b;border-radius:14px;padding:16px 20px;margin-bottom:12px;font-size:23px;line-height:1.35}
.row span{display:block;color:#ff7b6b;font-size:20px;margin-top:3px}
.row i{display:block;font-style:normal;color:#c9b9a9;font-size:20px;margin-top:6px}
.me{align-self:flex-end;background:#ff8a3d;color:#1a1008;font-weight:700;border-radius:14px;padding:8px 22px;font-size:23px;margin-bottom:14px}
.end{margin-top:auto;padding-top:14px;font-size:22px;line-height:1.4;color:#a29d95}.good .end{color:#f4f1ec;font-weight:600}
.steps{padding:44px;display:grid;grid-template-columns:repeat(3,1fr);gap:44px}
.n{width:56px;height:56px;border-radius:50%;background:#ff8a3d;color:#1a1008;font-size:30px;font-weight:800;display:grid;place-items:center;margin-bottom:20px}
.steps h3{font-size:30px;font-weight:800;line-height:1.15;margin-bottom:10px;letter-spacing:-.3px}
.steps p{font-size:23px;line-height:1.4;color:#b9b4ac}
"""


def pages(t):
    rows = "".join(f"<div class=row>{a}<span>{b}</span></div>" for a, b in t["bad"])
    steps = "".join(f"<div><div class=n>{i}</div><h3>{a}</h3><p>{b}</p></div>"
                    for i, (a, b) in enumerate(t["steps"], 1))
    return {
        "hero": (640, f"<div class='panel hero'><div class=t><div class=name>Prompt<b>Me</b></div>"
                      f"<h1>{t['title']}</h1><p>{t['sub']}</p></div></div>"),
        "difference": (606, f"<div class='panel diff'><div class=ask>{t['ask']}</div><div class=cols>"
                       f"<div class=card><div class=tag>{t['without']}</div><h2>{t['bad_head']}</h2>{rows}"
                       f"<div class=end>{t['bad_end']}</div></div>"
                       f"<div class='card good'><div class=tag>{t['with_']}</div><h2>{t['good_head']}</h2>"
                       f"<div class=row>{t['q']}<i>{t['s']}</i></div><div class=me>{t['ok']}</div>"
                       f"<div class=end>{t['good_end']}</div></div></div></div>"),
        "steps": (290, f"<div class='panel steps'>{steps}</div>"),
    }


def main():
    for lang, t in T.items():
        for name, (height, body) in pages(t).items():
            page = HERE / f".{name}-{lang}.html"
            page.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}.panel{{height:{height}px}}"
                            f"</style>{body}", encoding="utf-8")
            with tempfile.TemporaryDirectory() as profile:
                subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                                f"--user-data-dir={profile}", "--force-device-scale-factor=1.5",
                                "--default-background-color=00000000", f"--window-size=1280,{height}",
                                f"--screenshot={OUT / f'{name}-{lang}.png'}", page.as_uri()],
                               check=True, capture_output=True)
            page.unlink()


if __name__ == "__main__":
    main()
