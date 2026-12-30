<p align="center">
  <img src="assets/banner.svg" alt="/prompt-me: Stop prompting. Let it prompt you." width="100%">
</p>

# Prompt Me

[English](README.md)

**Prompt Me** autorstwa Maurycego Woźnicy — prosisz agenta o prompt,
a on zamiast zgadywać przeprowadza z Tobą wywiad.

**Nie Ty piszesz prompt. To prompt wyciąga go z Ciebie.**

## W przeglądarce: claude.ai

1. Pobierz [prompt-me.zip](https://github.com/maurycywoznica/prompt-me/releases/latest/download/prompt-me.zip).
   Nie rozpakowuj go.
2. W claude.ai otwórz **Plugins**, wybierz **Add**, a potem **Upload plugin**. W starszym układzie:
   **Customize > Skills > + > Create skill > Upload a skill**.
3. Włącz skill i poproś jak zwykle: „napisz mi prompt, który…”.

Skille w claude.ai wymagają włączonego wykonywania kodu (**Settings > Capabilities**), ale sam
Prompt Me nie potrzebuje tam Pythona. ChatGPT przyjmuje skille w planach Business, Enterprise,
Healthcare i Edu, jeśli pozwala na to administrator.

**Każdy inny czat:** wklej [instrukcję startową](browser/prompt-me.txt) i dopisz zadanie.
[Rozszerzenie do Chrome](browser) skopiuje ją za Ciebie: otwórz `chrome://extensions`, włącz tryb
programisty, wybierz „Załaduj rozpakowane” i wskaż folder `browser`.

W przeglądarce model sam sprawdza swój prompt i mówi o tym wprost. Niezależną recenzję daje
agent, który potrafi uruchomić osobnego recenzenta.

## Instalacja w agencie

```bash
npx skills@latest add maurycywoznica/prompt-me
```

Potem wpisz `/prompt-me` albo poproś jak zwykle: „napisz mi prompt, który…”.

## Co się dzieje w agencie

1. Dobiera strukturę do zadania.
2. Pyta po jednym, z podpowiedzią. Wystarczy „ok”.
3. Zapisuje tekst do skopiowania w `.prompt-me/<nazwa>/prompt.txt`.
4. Daje go do sprawdzenia recenzentowi, który nie widział waszej rozmowy. Recenzent musi
   cytować prompt, a skrypt weryfikuje każdy cytat.
5. Dostajesz cały prompt w jednym bloku na czacie i link do TXT.

Jeśli brakuje istotnej decyzji, najpierw padnie pytanie o najdroższy w skutkach błąd.

## Warto wiedzieć

- Python nie jest konieczny. W czacie nic się nie uruchamia. W agencie z podagentami ocena jest
  niezależna, a Python 3.9+ dokłada skrypt sprawdzający odpowiedź recenzenta.
- Przetestowany na razie na kilku przebiegach z Claude Haiku 5.5 w Claude Code.
- Skill to instrukcja i skrypt, nie kłódka: model nadal może pominąć krok.

Pełna dokumentacja po angielsku: [instrukcja](docs/guide.md) i
[frameworki oraz warunki jakości](docs/reference.md).

## Licencja

[MIT](LICENSE)
