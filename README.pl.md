<p align="center">
  <img src="assets/hero-pl.png" width="100%" alt="PromptMe. Twórz prompty, które dają realny efekt. Przyjazny terminal uczy białego ludzika.">
</p>

<p align="center">
  <a href="https://github.com/maurycywoznica/prompt-me/releases/latest"><img src="https://img.shields.io/github/v/release/maurycywoznica/prompt-me?style=flat-square&color=ff8a3d&label=wersja" alt="Wersja"></a>
  <img src="https://img.shields.io/badge/dzia%C5%82a_w-Claude_%C2%B7_ChatGPT_%C2%B7_agentach-ff8a3d?style=flat-square" alt="Działa w Claude, ChatGPT i agentach">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencja-MIT-ff8a3d?style=flat-square" alt="Licencja MIT"></a>
</p>

<p align="center">
  <a href="#instalacja"><b>Instalacja</b></a> &nbsp;·&nbsp;
  <a href="#framework-dobrany-do-zadania">Frameworki</a> &nbsp;·&nbsp;
  <a href="docs/guide.md">Przewodnik (EN)</a> &nbsp;·&nbsp;
  <a href="README.md">English</a>
</p>

<br>

## Twoje prompty stać na lepsze wyniki

Poprawiasz ten sam prompt trzeci raz? AI nie wie czegoś, co wiesz tylko Ty, więc zgaduje.

**PromptMe najpierw Cię o to zapyta.** Potem ułoży prompt we frameworku stworzonym do takich zadań.

<br>

<img src="assets/difference-pl.png" width="100%" alt="Ta sama prośba dwa razy. Bez PromptMe AI dopisuje limit 30 dni i każe agentowi działać bez pytania. Z PromptMe pyta, czy wolno usuwać pliki, proponuje samo przenoszenie, a prompt mówi: niczego nie usuwaj.">

<p align="center"><sub>Na podstawie naszych <a href="evals/results.md">testów</a>, w skrócie.</sub></p>

## Trzy kroki do dobrego prompta

<img src="assets/steps-pl.png" width="100%" alt="1. Powiedz, czego chcesz. 2. Odpowiedz na kilka pytań z podpowiedziami. 3. Wklej gotowy prompt.">

## Instalacja

### Claude.ai

1. **[Pobierz prompt-me.zip](https://github.com/maurycywoznica/prompt-me/releases/latest/download/prompt-me.zip)** i nie rozpakowuj go.
2. Wejdź w **Plugins → Add → Upload plugin** i wybierz plik.
3. Włącz skill i napisz: *„Napisz mi prompt, który…”*

### Claude Code i inne agenty

```bash
npx skills@latest add maurycywoznica/prompt-me
```

<details>
<summary><b>ChatGPT, Gemini i każdy inny czat</b></summary>
<br>

Wklej do czatu [tę instrukcję](browser/prompt-me.txt) i dopisz swoje zadanie. Bez instalacji.

Używasz często? [Rozszerzenie do Chrome](browser) skopiuje ją za Ciebie: otwórz `chrome://extensions`, włącz tryb programisty, wybierz **Załaduj rozpakowane** i wskaż folder `browser`.

ChatGPT w planach Business, Enterprise, Healthcare i Edu przyjmuje też wgrane skille, jeśli pozwala na to administrator.

</details>

<details>
<summary><b>Wtyczka do Claude Code</b></summary>
<br>

```bash
claude plugin marketplace add maurycywoznica/prompt-me
claude plugin install prompt-me@maurycywoznica
```

</details>

<details>
<summary><b>Nie widzisz go w Claude.ai?</b></summary>
<br>

Włącz wykonywanie kodu w **Settings → Capabilities**. Claude.ai wymaga tego dla skilli. W starszym układzie wgraj plik przez **Customize → Skills → + → Create skill → Upload a skill**.

</details>

## Framework dobrany do zadania

Nie musisz żadnego znać ani wybierać. PromptMe dopasuje go do zadania.

| Czego potrzebujesz | Po co sięga PromptMe |
|:---|:---|
| Posty, artykuły, treści dla konkretnego odbiorcy | **CO-STAR** |
| Maile i dokumenty | **CRAFT** |
| Briefy treści z przykładami | **CREATE** |
| Kilka wariantów do wyboru | **CRISPE** |
| Redakcja i praca według stałych zasad | **CARE** |
| Praca według wzoru, który już lubisz | **RODES** |
| Zadania wykonywane etapami | **RISEN** |
| Agenci pracujący na plikach, kontach i narzędziach | **ROCKET** |
| Krótkie briefy z jasnym poleceniem | **RACE** |
| Szybkie, proste zadania | **RTF** |

[Zobacz, co jest w każdym frameworku →](docs/reference.md)

## Warto wiedzieć

<details>
<summary><b>Kto sprawdza prompt?</b></summary>
<br>

W czacie przeglądarkowym model sam czyta swój tekst jeszcze raz i mówi o tym wprost. W Claude Code i innych agentach, które umieją uruchomić drugiego, prompt musi zatwierdzić osobny recenzent, który nie widział Waszej rozmowy.

</details>

<details>
<summary><b>Czy potrzebuję Pythona?</b></summary>
<br>

Nie. W agentach Python 3.9+ dodatkowo sprawdza pracę recenzenta.

</details>

<details>
<summary><b>Jak dobrze jest przetestowany?</b></summary>
<br>

Na niewielkiej liczbie prób z Claude Haiku 5.5 w Claude Code. [Wszystkie wyniki są jawne](evals/results.md), także nieudane. Model nadal może pominąć krok.

</details>

<br>

<p align="center">
  <b>Oszczędził Ci poprawek?</b> Zostaw ⭐, żeby trafili na niego inni.
</p>

<p align="center">
  <sub>Autor: <a href="https://github.com/maurycywoznica">Maurycy Woźnica</a> · <a href="LICENSE">MIT</a> · <a href="CONTRIBUTING.md">Współtwórz</a> · <a href="https://github.com/maurycywoznica/prompt-me/issues">Zgłoś problem</a></sub>
</p>
