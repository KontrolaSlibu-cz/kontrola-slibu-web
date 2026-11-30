# Nasazení v3 do GitHub Pages

1. Před aktualizací stáhněte kopii současného `data/promises.json`, pokud existuje, a zaznamenejte poslední commit. Neslučujte bez rozmyslu již provedené redakční změny.
2. Z veřejného ZIPu nahrajte strukturu souborů do kořene repozitáře `KontrolaSlibu-cz/kontrola-slibu-web`. Zachovejte `assets/`, `data/`, `scripts/` a `.github/workflows/`.
3. **Nepřepisujte** živé soubory `monitor_state.json` a `data/check_status.json` starými hodnotami z archivu. V publikačním ZIPu jsou proto záměrně vynechány.
4. V nastavení GitHub Pages nadále ponechte větev `main` a `/(root)`. Po commitu otevřete web, karta **Sliby a výroky**: filtrovat ANO/Motoristé, dále stav, textové hledání, stránkování, odkaz na stránku PDF.
5. V GitHub Actions spusťte `Kontrola změn primárních zdrojů` a ověřte `data/check_status.json`. Nový seznam má 15 URL, tedy 9 dalších oproti předchozím 6. Některé nové URL se mohou ukázat jako nestabilní; chyby vyřešte upravením `data/watch_sources.json` a znovu otestujte. Zelený běh s nenulovým seznamem `errors` neznamená, že je monitoring kompletní.
6. Místní redakční editor otevřete na počítači, načtěte `data/promises.json`, vyberte slib, přidejte důkaz a odůvodnění, stáhněte nový JSON a nahrajte jej na GitHub na stejnou cestu. Redakční editor na GitHub nenahrávejte.

Stále nejde o automatické redakční rozhodování ani plně autonomní publikování. Periodický chod je nutné ověřit po dalším naplánovaném běhu GitHub Actions.
