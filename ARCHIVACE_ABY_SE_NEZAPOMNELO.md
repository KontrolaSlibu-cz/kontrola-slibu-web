# Archivace projektu „Aby se nezapomnělo“

## Umístění
- Veřejná, verzovaná data pro náhled: `nahled/data/events.json`.
- Redakční kopie a přílohy: Dropbox, složka `/Aby se nezapomnělo`.
- Historické materiály projektu „SLIBY POD KONTROLOU“ zůstávají na původním místě.

## Struktura Dropboxu
- `01_Archiv_udalosti/YYYY/MM_Mesic`: události a redakční evidence zdrojů.
- `02_Verejne_vyroky`: doslovné, zdrojově ověřené výroky; časové značky audiovizuálních záznamů.
- `03_Volebni_sliby`: programové a ústní závazky.
- `04_Hlasovani`: hlasovací záznamy a odkazy na oficiální protokoly.
- `05_Metodika_a_zalohy`: metodika, exporty, bezpečné zálohy.

## Povinná metadata události
- stabilní `id` (např. `2026-12-16-nato-rutte`),
- `date` skutečné události nebo označení neověřeného data,
- `topic`, `label`, `headline`, `summary`,
- `source`, `url`, `editorial_status`,
- datum kontroly, důkazní materiál a případné opravy v redakčním archivu.

## Pravidla zveřejnění a zálohování
1. Před publikací zkontrolovat existenci a datum primárního zdroje, přesnost citace a kontext.
2. Oddělit doslovnou citaci od redakčního shrnutí a od hodnotícího komentáře.
3. Přidat nový záznam do JSON v GitHubu (veřejná prezentace) a kopii metadat do odpovídající složky Dropboxu.
4. Při opravách zachovat historii změn (GitHub commit, poznámka v Dropboxu).
5. Nepřebírat celé články chráněné autorským právem bez licence; zachovat URL, metadata, vlastní shrnutí a nezbytné krátké citace.
6. Záznam na webu není důkaz trvalé dostupnosti externího článku.
7. Periodicky exportovat veřejná data a odděleně kontrolovat odkazy a stav záloh.

## Stav zavedení k 17. 12. 2026
- Přímé redakční ukládání do obou úložišť je připravené.
- První záznam: `2026-12-16-nato-rutte`, uložen v `nahled/data/events.json` a v Dropbox Paper archivu prosince 2026.
- **Denní automatická záloha je naplánována v ChatGPT** (každý den v 07:00 Europe/Prague od 18. 12. 2026). Úloha načítá `nahled/data/events.json` a přes připojené GitHub/Dropbox nástroje vytváří nebo aktualizuje Dropbox Paper archivní záznamy. Nejde o okamžitý webhook ani synchronizaci všech souborů; první plánovaný běh ještě nebyl ověřen. GitHub Actions/Dropbox API token se nepoužívají.
- Zatím jde o testovací náhled, nikoliv finální veřejně schválenou databázi.
