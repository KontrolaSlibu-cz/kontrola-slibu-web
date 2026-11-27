# KontrolaSlibů – testovací webový portál (27. 11. 2026)

### Co obsahuje
- 38 pracovních evidenčních případů, 20 profilů firem, 5 ministerstev, legislativní případy, finance a refundace.
- Osm předpublikačních případových článků ve složce `clanky/`.
- Veškerá data hlavního webu jsou v jediném souboru `data/portal.json` – úprava dat nevyžaduje přepis HTML.
- GitHub Actions kontroluje změny zdrojových stránek a vytváří upozornění **Issues**, nikdy automaticky neupravuje články.

### GitHub Pages
Obsah balíčku nahraj do **kořene** větve `main` existujícího repozitáře. Rozbal vše; nesmí vzniknout podadresář navíc. Veřejný repozitář nemá obsahovat `tools/` – tato složka je jen v odděleném interním balíčku.

Po commitu zkontroluj Settings → Pages, že zdroj je `main` / `(root)`. Zkontroluj Actions, povolené workflows a oprávnění obsahu i Issues. Před publikací ověř, že neexistují nechtěné staré soubory a interní redakční podklady ve veřejném repozitáři.

### Důležité omezení
Toto není samostatně hostované CMS. GitHub Actions detekuje změny zdrojů, ale nezaručuje jejich interpretaci ani úplný obsahový monitoring. Neexistuje automatická aktualizace bez provozu GitHub Actions a redakčního kroku potvrzení / commit JSON. Přehled musí být redakčně ověřen.

### Lokální náhled
Z rozbaleného adresáře spusť `python -m http.server 8000` a otevři `http://localhost:8000`. Dvojklik na `index.html` nemusí fungovat, protože prohlížeče obvykle blokují `fetch` souborů přes `file://`.
