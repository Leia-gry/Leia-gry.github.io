# HANDOFF – Etap 63 (29.11.2026)

**Gra:** https://leia-gry.github.io/ (repo Leia-gry/Leia-gry.github.io, gałąź main, commit „Etap 63…”, BUILD_ID `29.11 21:13`)
**Kopia testowa (Artifact):** 35eb8f3d-e85e-4eb2-be7f-112bf8621bbc, wersja 1795983301-59f2

## Zasady (bez zmian)
- Zawsze po polsku; Leia (Lei / Leię / z Leią).
- NIGDY nie kasować zapisu Lei (`catcondo_leia_save`); nie zmieniać kotów 1–57 (Leia je ma).
- Nowe koty odblokowane w Dev Mode. Bez rozpoznawalnych postaci z cudzych gier/bajek.

## Co zrobiono w Etapie 63
1. **Świąteczny pokój** (tło „Świąteczny pokój”, w święta zamiast domyślnego „Pokoju”): kremowa tapeta z ostrokrzewem, zielona boazeria, duże okno z zimowym wieczorem (księżyc, choinki, domek, padający śnieg ZA szybą, bałwanek w ogródku), czerwone zasłony, wianek na oknie, girlanda z jedliny z migającymi lampkami, podłoga z desek i świąteczny dywan. Tło rysuje się raz na płótno (`drawMainBg` + `canvasG`) – lżej dla telefonu.
2. **Ubrany drapak** (jak w Cat Condo 2 – każda półka inna): 7 świątecznych półek (śnieżna, Mikołaja, piernikowa, cukrowa laska, wianek, lodowa, z lampkami), 5 domków za kotem (domek z piernika, sweterkowy tunel, igloo, bombka, kominek), 3 poduszki, 4 pnie (laska cukrowa, brzoza, girlanda, piernik), wiszące ozdoby (skarpeta, bombki, laska, gwiazdka, dzwonek). Działa przez `effStyle(i)`: w święta tylko elementy w stylu domyślnym dostają wystrój z mapy `xmasSlot(i)`; to, co Leia sama wybrała, zostaje. Zapis (`shelfStyle`) się NIE zmienia. Nowe dekoracje są też do wyboru w Dekoracjach (darmowe na zawsze).
3. **Zimowa strona albumu – koty 73–84** (MAX_LEVEL 84, INCOME +12, secretRewardLevels +12): Renifer, Pingwinek, Aniołek, Bałwanek, Kolędniczka, Dziadek do Orzechów, Hokeistka, Kominiarz, Kakaowa Baristka, Lisek Polarny, Sylwestrowa Gwiazdka, Święty Mikołaj. Różne rasy/uszy/głowy/oczy, 6 przedmiotów + forma specjalna każdy. Generator: `_narzedzia/kawaii.py` + `_narzedzia/cats73.py` → `cats73.json` → wstawka `HERO[73..84]`.
4. **Weterynarz** – bot przeszedł wszystkie warianty (kolce/guma/rzepy/uszy/pazurki × maść/termometr/katar/brzuszek × przysmaki/chrupki/butelka/rybki) na różnych kotach, 0 błędów JS. Poprawki: syropek liczy też palec, suszarka suszy kropelki pod palcem, bandaż liczy kółka i rolki, i palca. Świąteczny gabinet (girlanda, choinka, czapka Mikołaja na szyldzie).

## Narzędzia (w repo `_narzedzia/`)
- `deploy.sh "opis"` – kopiuje z /home/claude/work do repo, podstawia ASSET_V i BUILD_ID, commit + push.
- `build_atlas.js` – po każdej zmianie grafik SVG: `node build_atlas.js /home/claude/work` (serwer testowy: `python3 -m http.server 8753` w /home/claude/work).
- `lib.js`, `smoke.js`, `vetbot.js` – testy Playwright (vetbot: `node vetbot.js '[["thorn","oint","treats",50]]'`).
- Praca: skopiuj index.html z repo do /home/claude/work i przywróć `/*ASSETV*/'dev'` oraz `/*BUILDID*/'dev'`.

## Do zrobienia później
- Po 6 stycznia wystrój świąteczny wyłącza się sam (XMAS); można testować `?xmas=0` / `?xmas=1`.
- Kolejne koty: nowa strona = 12 kotów (85–96) generatorem kawaii.

## Etap 63b (30.11.2026)
- Strona 73–84 to teraz **świąteczne postacie, nie koty** (styl chibi, różne rozmiary): Elfik, Mikołaj, Renifer, Bałwanek, Pierniczek, Pingwinek, Aniołek, Miś Polarny, Mikołajowa, Dziadek (do orzechów), Lisek (polarny), Choinka. Stałe imiona (FIXED_NAMES), 6 dodatków + forma specjalna każda. Generator: `_narzedzia/chibi.py` → `cats73.json` → `patch63c.py`.
- Wszystkie minigry świąteczne (gdy XMAS): menu „Świąteczne minigry”, Memory „Świąteczne pary” (🎅🦌⛄🎁🎄🍪), Labirynt do prezentu wśród ośnieżonych choinek, „Ciachanie słodyczy” nocą w śniegu, Taniec z dzwoneczkami, Śnieżne Bańki, świąteczny gabinet weterynarza; wszędzie padający śnieg (`xSnowFx`).

## Etap 63c (02.12.2026) – kalendarz z niespodziankami
- `ADV_PLAN`: 2 Elfik, 3 tęczowa skrzynka, 4 czapki Mikołaja dla wszystkich kotków (na cały dzień, `cc_xhats`), 5 Pingwinek, 6 Mikołaj (+100💎), 7 kula, 8 Bałwanek, 9 deszcz prezentów, 10 Pierniczek, 11 czapki, 12 Renifer, 13 tęczowa, 14 Aniołek, 15 deszcz, 16 Miś Polarny, 17 kula, 18 Lisek, 19 czapki, 20 Mikołajowa, 21 deszcz, 22 Dziadek, 23 tęczowa, 24 Choinka (+150💎, parada wszystkich gości).
- Goście (postacie 73–84) nie trafiają na drapak ani do albumu: przychodzą co ~35–70 s, chodzą po podłodze, stuknięcie = tekst + 3💎. Zapis w `cc_advent_2026` (localStorage). Każde okienko daje też 30💎.

## Etap 63d (02.12.2026) – elfik jak laleczka Lei
- Zamiast emoji-elfa: rysowany elfik z filcu (zielony strój, biały kołnierz i rękawiczki, czapka z pomponem, brązowe włoski, niebieskie oczy) – tekstury `xElfDoll` + `xElfArm` (machająca rączka).
- Pojawia się co 50–100 s przy lewej/prawej krawędzi, macha; dotknięty macha, podskakuje, serduszka i dymek: najpierw „Hej kochana Leia! 💚”, potem „Kocham Cię! ❤️”, dalej losowo (ELF_LINES). Pierwsze dotknięcie w wizycie = +5💎. Odchodzi z „Pa pa, Leia! 👋”.
- 63e: elfik przerysowany wg rysunku od taty (wysoka czapka z pomponem, kołnierz w gwiazdę, długie nogi); generator `_narzedzia/elf2.py`.

## Etap 63f (02.12.2026) – postacie mówią + minigry bardziej świąteczne
- `speak(tekst, pitch, rate)` – głos telefonu (Web Speech API, pl-PL), emoji i liczniki „3/5” są pomijane; nie mówi przy wyciszonych dźwiękach (`muted`).
- Mówią: elfik (wysoki głos 1.6), goście z kalendarza (Mikołaj niski), kalendarz, czapki, deszcz prezentów, menu minigier i wstęp każdej minigry, wszystkie „Brawo, Leia!” (`brawo()`), podpowiedzi weterynarza (każda nowa).
- Minigry: kotki w Tańcu, Labiryncie i Bańkach w czapkach Mikołaja (`xHatOn`), w Tańcu choinki i migające lampki, w Memory migające lampki na girlandzie, choinka i bałwanek.
