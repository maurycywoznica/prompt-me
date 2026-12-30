<p align="center">
  <img src="assets/cover.png" alt="PromptMe: uniksowy terminal uczy białego ludzika, jak promptować" width="480">
</p>

<h1 align="center">Nie pisz promptów. Odpowiadaj na pytania.</h1>

<p align="center">
  Powiedz, czego potrzebujesz. Prompt Me dopyta o to, co ważne, po jednym pytaniu,<br>
  i odda gotowy prompt do wklejenia w dowolne AI.
</p>

<p align="center">
  <a href="#zacznij-w-minutę"><b>Zacznij</b></a> ·
  <a href="docs/guide.md">Instrukcja (EN)</a> ·
  <a href="README.md">English</a>
</p>

## Piszesz prompty, a wyniki dalej nie takie?

Poprawiasz jedno zdanie, potem drugie, zaczynasz od nowa. Praca z AI miała oszczędzać czas,
a zabiera go coraz więcej.

Zwykle nie chodzi o to, że źle piszesz. AI nie dostało wszystkiego, czego potrzebuje, i resztę
zgadło: dla kogo to jest, co nie może się wydarzyć, co zrobić, gdy brakuje danych.

**Odpowiedzią jest Prompt Me.** Mówisz, co chcesz zrobić, a on:

1. **Zbiera od Ciebie to, co potrzebne do zadania.** Pyta po kolei i od razu podpowiada odpowiedź.
2. **Dobiera framework, który najlepiej do niego pasuje.** Inny do maila, inny do scenariusza, inny
   dla agenta, który działa na Twoich plikach. Wybiera z [gotowego zestawu](docs/reference.md).
3. **Oddaje gotowy prompt.** Wklejasz go i wracasz do swojej pracy.

Ty znasz swoje zadanie. Prompt Me wie, o co zapytać.

## Co zyskujesz

- **Koniec z pustą kartką.** Wystarczy jedno nieskładne zdanie. Resztę wyciągną pytania.
- **Odpowiadasz jednym słowem.** Każde pytanie ma podpowiedź i powód, dla którego pada.
  Zgadzasz się? Piszesz „ok”.
- **Mniej przykrych niespodzianek.** Gdy prompt dotyka plików, kont albo pieniędzy, ustalacie, co AI
  może zrobić samo, a gdzie ma się zatrzymać.
- **Zero teorii promptowania.** Nie musisz znać żadnego frameworka ani wiedzieć, który wybrać.
- **Prompt po kontroli.** Tekst jest czytany jeszcze raz, jak przez kogoś obcego. W agentach, które
  umieją uruchomić drugiego, robi to niezależny recenzent.
- **Gotowe do wklejenia.** Cały prompt w jednym bloku, w Twoim języku, z nazwanymi brakami.

## Zobacz różnicę

Piszesz: *„Napisz mi prompt, który zamieni moje chaotyczne notatki ze spotkania w mail do klienta”.*

| Bez Prompt Me | Z Prompt Me |
|---|---|
| Od razu dostajesz prompt z `[lukami]` albo cichymi domysłami | Dostajesz jedno pytanie, które ma znaczenie |
| Lukę odkrywasz po wysłaniu maila | Decydujesz wcześniej: brak terminu to „do potwierdzenia” |
| Poprawiasz i próbujesz od nowa | Wklejasz i działasz |

Fragment przebiegu testowego, skrócony i przetłumaczony:

> **Prompt Me:** Co zrobić, gdy w notatkach nie ma osoby odpowiedzialnej albo terminu?
> *Proponuję:* mail pokazuje „do potwierdzenia” i nie podaje nazwisk ani dat, których nie ma w notatkach.
> *Dlaczego to ważne:* zgadnięty termin wysłany klientowi staje się zobowiązaniem, z którego trzeba
> się wywiązać albo wycofać.
>
> **Ty:** ok

W naszych trzech zadaniach testowych ten sam model bez Prompt Me nie zapytał o nic. Dwa razy zostawił
luki, a raz wymyślił regułę 30 dni i kazał agentowi nie pytać.

## Do czego się przyda

- **Maile i dokumenty** dla klientów, gdzie błędna obietnica kosztuje
- **Agenci**, którzy przenoszą pliki, zmieniają ustawienia albo pracują, gdy Cię nie ma
- **Treści**: scenariusze, posty i briefy, w których o wyniku decydują odbiorca i ton
- **Prompty dla zespołu**, które mają działać bez Twoich wyjaśnień

## Zacznij w minutę

Za darmo i open source. Bez dodatkowego konta i bez doinstalowywania czegokolwiek.

### W przeglądarce: claude.ai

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

W przeglądarce model dobiera strukturę według własnej oceny, sam sprawdza swój prompt i mówi
o tym wprost. Gotowy zestaw frameworków działa w agencie. Niezależną recenzję daje
agent, który potrafi uruchomić osobnego recenzenta.

### W Claude Code i innych agentach

```bash
npx skills@latest add maurycywoznica/prompt-me
```

Potem wpisz `/prompt-me` albo poproś jak zwykle: „napisz mi prompt, który…”.

## Warto wiedzieć

- Python nie jest konieczny. W czacie nic się nie uruchamia. W agencie z podagentami ocena jest
  niezależna, a Python 3.9+ dokłada skrypt sprawdzający odpowiedź recenzenta.
- Przetestowany na razie na kilku przebiegach z Claude Haiku 5.5 w Claude Code.
- Skill to instrukcja i skrypt, nie kłódka: model nadal może pominąć krok.

Pełna dokumentacja po angielsku: [instrukcja](docs/guide.md) i
[frameworki oraz warunki jakości](docs/reference.md).

## Licencja

[MIT](LICENSE)
