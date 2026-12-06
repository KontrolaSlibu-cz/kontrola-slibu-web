# KontrolaSlibů – sjednocená verze (1. prosince 2026)

Tento ZIP nahrazuje předchozí dílčí aktualizace. Obsahuje celý web, všechny dříve lokálně připravené datové zdroje, lokální archiv hlasů i monitorovací skripty.

## Nahrání na GitHub

1. V repozitáři `KontrolaSlibu-cz/kontrola-slibu-web` si nejdřív stáhněte záložní ZIP aktuální větve `main` (Code → Download ZIP).
2. Rozbalte tento nový archiv a nahrajte **jeho obsah do kořenové složky repozitáře**; zachovejte strukturu `assets/`, `data/`, `clanky/`, `scripts/`, `.github/`. Samotný ZIP na GitHub Pages nestačí.
3. Nahraďte existující `index.html`, `assets/app.js`, `assets/style.css` a příslušné datové soubory. Nový `hlasovani.html` zajistí funkčnost starších odkazů.
4. **Nepřepisujte stávající** `monitor_state.json` a `data/check_status.json`, pokud na GitHubu existují. Tyto živé soubory s historií kontrol nejsou součástí tohoto ZIPu.
5. Pokud jste po 1. 12. 2026 samostatně upravili jiný článek nebo databázi, změny před nahráním sloučte. Nahrání kompletního ZIPu by jinak mohlo vrátit novější úpravu.
6. Potvrďte Commit changes. Otevřete `https://kontrolaslibu-cz.github.io/kontrola-slibu-web/` a načtěte Ctrl+F5.
7. Ověřte všechny záložky; v Hlasování otevřete okno Andreje Babiše, vyhledejte jméno a změňte filtr hlasu. U Okamury je zatím lokální seznam jmen prázdný – otevření okna přesto funguje a neúplnost je zřejmá.

## Redakční model

- `data/promises.json`: 514 **pracovních kandidátů**, z nichž 10 je obsahově kontrolovaných; stav a důkazy aktualizujte s odůvodněním.
- `data/billboard-prices.json`: billboardové ceny; sazba 4,48 % je za **listopad 2025**, sazba 5,24 % za **říjen 2026**. Listopad 2026 nebyl k datu uzávěrky zveřejněn.
- `data/rollcalls.json`: lokálně uložené *neúplné* individuální hlasy, bez neověřených fotografií.
- `clanky/data/articles.json`: rozbory v testovací redakční verzi.
- `data/weekly-monitoring.json`: poslední týdenní podklad, automaticky nepublikuje právní závěry.

## Kontrola před ostrým vydáním

Projekt je stále testovací. Nepovažujte nevydání poslance za rozhodnutí o vině nebo nevině; nevydávejte neúplnou jmennou evidenci za úplnou; nevytvářejte hodnotící závěry o slibech bez individuálních důkazů. Datum redakční kontroly článku není datum prvního publikování.
