<p align="center">
  <img src="assets/banner.svg" alt="/prompt-me: Stop prompting. Let it prompt you." width="100%">
</p>

# Prompt Me

[English](README.md)

**Prompt Me** autorstwa Maurycego Woźnicy — prosisz agenta o prompt,
a on zamiast zgadywać przeprowadza z Tobą wywiad.

**Nie Ty piszesz prompt. To prompt wyciąga go z Ciebie.**

## Zwykły czat w przeglądarce

Skopiuj [instrukcję startową](browser/prompt-me.txt) do nowej rozmowy i dopisz zadanie.
Możesz też zainstalować [rozszerzenie Prompt Me](browser). Pobierz repozytorium i rozpakuj je.
W Chrome otwórz `chrome://extensions`, włącz tryb programisty i wybierz „Załaduj rozpakowane”.
Wskaż folder `browser` z plikiem `manifest.json`.

Otwórz rozszerzenie, wpisz zadanie i wybierz „Kopiuj do czatu”. Wklej tekst w wybranym
czacie AI. Model sam sprawdzi wynik i pokaże prompt w jednym bloku. Żeby pobrać TXT,
otwórz „Zapisz wynik” i wklej tam gotowy tekst. Rozszerzenie pracuje lokalnie.
Niezależna recenzja i walidacja w Pythonie są dostępne w wersji dla agentów.

## Instalacja w agencie

```bash
npx skills@latest add maurycywoznica/skills
```

Potem wpisz `/prompt-me` albo poproś jak zwykle: „napisz mi prompt, który…”.

## Co się dzieje

1. Dobiera strukturę do zadania.
2. Pyta po jednym, z podpowiedzią. Wystarczy „ok”.
3. Zapisuje tekst do skopiowania w `.prompt-me/<nazwa>/prompt.txt`.
4. Daje go do sprawdzenia recenzentowi, który nie widział waszej rozmowy. Recenzent musi
   cytować prompt, a skrypt weryfikuje każdy cytat.
5. Dostajesz cały prompt w jednym bloku na czacie i link do TXT.

Jeśli brakuje istotnej decyzji, najpierw padnie pytanie o najdroższy w skutkach błąd.

## Warto wiedzieć

- Potrzebny agent, który uruchamia polecenia i podagentów. Python 3.9+ dokłada skrypt sprawdzający
  odpowiedź recenzenta; bez niego ocena dalej jest niezależna. Bez podagentów skill mówi wprost,
  że ocena nie była niezależna.
- Przetestowany na razie na kilku przebiegach z Claude Haiku 5.5 w Claude Code.
- Skill to instrukcja i skrypt, nie kłódka: model nadal może pominąć krok.

Pełna dokumentacja po angielsku: [instrukcja](docs/guide.md) i
[frameworki oraz warunki jakości](docs/reference.md).

## Licencja

[MIT](LICENSE)
