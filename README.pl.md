<p align="center">
  <img src="assets/banner.svg" alt="/prompt-me: Stop prompting. Let it prompt you." width="100%">
</p>

# Skills

[English](README.md)

Skille dla agentów, autor: Maurycy Woźnica. Pierwszy to **prompt-me**: prosisz agenta o prompt,
a on zamiast zgadywać przeprowadza z Tobą wywiad.

**Nie Ty piszesz prompt. To prompt wyciąga go z Ciebie.**

## Instalacja

```bash
npx skills@latest add maurycywoznica/skills
```

Potem wpisz `/prompt-me` albo poproś jak zwykle: „napisz mi prompt, który…”.

## Co się dzieje

1. Wybiera jeden z 10 frameworków i mówi dlaczego.
2. Pyta po jednym, z podpowiedzią. Wystarczy „ok”.
3. Pisze prompt i zapisuje go w `.prompt-me/`.
4. Daje go do sprawdzenia recenzentowi, który nie widział waszej rozmowy. Recenzent musi
   cytować prompt, a skrypt weryfikuje każdy cytat.
5. Dostajesz prompt, przyjęte założenia i to, czego jeszcze brakuje.

Spieszysz się? I tak padnie jedno pytanie, to, przy którym zły strzał kosztuje najwięcej.

## Warto wiedzieć

- Potrzebny agent, który uruchamia polecenia i podagentów. Python 3.9+ dokłada skrypt sprawdzający
  odpowiedź recenzenta; bez niego ocena dalej jest niezależna. Bez podagentów skill mówi wprost,
  że ocena nie była niezależna.
- Przetestowany na razie na kilku przebiegach z Claude Haiku 5.5 w Claude Code.
- Skill to instrukcja i skrypt, nie kłódka: model nadal może pominąć krok.

Pełna dokumentacja po angielsku: [instrukcja](docs/productivity/prompt-me.md) i
[frameworki oraz warunki jakości](docs/productivity/prompt-me-reference.md).

## Licencja

[MIT](LICENSE)
