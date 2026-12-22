# Haczyki na ubrania na paski 3M Command

Cztery jednoczęściowe haczyki na pojedyncze paski wymienne do haczyków. Materiał spoczywa w zagłębieniu za uniesionym czubkiem. Czubek zwęża się w przekroju bocznym i kończy obłym łukiem. Boczne krawędzie mają fazę 0,6 mm.

![Cztery haczyki w rozmiarach Mini, S, M i L](../images/command-clothes-hooks.png)

![Profile boczne czterech haczyków z wymiarami płytki i zasięgiem](profile-preview.svg)

| Pasek wymienny | Typowy wymiar paska z języczkiem, szer. × dł. | Płytka, szer. × wys. | Odstęp od ściany do przodu | Plik |
| --- | ---: | ---: | ---: | --- |
| Mini 17020 | 13 × 30 mm | 17 × 24 mm | 21 mm | [STL](command-hook-mini.stl) |
| S 17022 | ok. 13–16 × 44–46 mm | 20 × 37 mm | 25 mm | [STL](command-hook-small.stl) |
| M 17021 | ok. 19 × 70 mm | 23 × 58 mm | 29 mm | [STL](command-hook-medium.stl) |
| L 17023 | ok. 19 × 92 mm | 23 × 79 mm | 31 mm | [STL](command-hook-large.stl) |

[Projekt Bambu Lab A1](command-hooks-A1.3mf) · [Podgląd profili](profile-preview.svg) · [Generator Python](generate.py)

## Druk i montaż

Płyta 1 zawiera cztery rozmiary. Płyty 2–5 zawierają po jednym haczyku w kolejności Mini, S, M i L. Projekt ma ustawione 4 obrysy na wszystkich płytach.

- W Bambu Studio zostaw modele na boku, tak jak w plikach. Zalecane PETG, dysza 0,4 mm, warstwa 0,2 mm, 4 obrysy, bez podpór.
- Przyłóż pasek do płaskiego tyłu płytki przed odklejeniem folii. Języczek skieruj w dół i zostaw go dostępnego poniżej płytki. Montuj według instrukcji na opakowaniu swojego paska.
- Mini i S przeznacz na lekkie rzeczy. Do spodni zacznij od M albo L. Po wydruku sprawdź czubek dłonią i wygładź ewentualne zadziory przed użyciem. Przyczepność do wydruku i działanie z ubraniami wymagają próby fizycznej.

Wymiary pasków według [PBS Connect Polska](https://katalog.pbspolska.eu/en/presentation/hooks/adhesive-strips-command-17020-replaceable-mini-40-pcs-transparent-590521.html), [Uline](https://www.uline.com/BL_6596/3M-Command-Hooks-and-Strips) i [RBoxes](https://www.rboxes.com/shop/product/CHS17022?cat=2541). Zakres S uwzględnia różne wymiary podawane dla 17022.

Aby odtworzyć STL i podgląd, uruchom `python3 command-clothes-hooks/generate.py` z głównego katalogu repozytorium.
