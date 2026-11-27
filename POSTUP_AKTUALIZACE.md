# Jak udržovat portál aktuální

## A. Redakční změna, bez přestavby HTML
1. Z GitHubu stáhněte `data/portal.json`.
2. V počítači otevřete *lokální* `editor_local.html` z odděleného redakčního balíčku. Načtěte portal.json a upravte záznam.
3. Ověřte původní pramen, datum, procesní stav, případnou reakci dotčených stran. Změnu uložte a exportujte JSON.
4. Na GitHubu otevřete `data/portal.json` → Edit, případně Upload a nahraďte soubor. Změnu potvrďte s komentářem.
5. Web načítá JSON bez cache, po publikaci se aktualizuje bez nového HTML balíčku. Pro každé nové zjištění přidejte objekt s novým stabilním ID a datovanými zdroji.

## B. Sledování změn zdrojů
GitHub Actions → workflow `Kontrola změn primárních zdrojů` → Run workflow. S plánem se spouští v pracovní dny cca 06:15 UTC (čas se v ČR mění letním/zimním časem). První běh vytvoří výchozí otisky, nemusí otevřít Issue. Po změně zdroje automaticky vytvoří issue pro redaktorskou kontrolu. Výpadky webů se neevidují jako právní změna. GitHub může naplánované úlohy zpozdit či zneaktivnit podle vlastních podmínek.

V Settings → Actions → General musí být workflow povolené; pro commit kontrolních stavů a vytváření Issues musí být správná oprávnění tokenu a Issues musí být povoleny v repozitáři. **Dokud workflow na GitHubu neproběhne úspěšně, automatické aktualizace nejsou ověřené.**

## C. Bezpečnost
Nikdy nedávejte lokální editor, pracovní Excel, nepoužité fotografie ani osobní údaje do veřejného repozitáře. Pracovní data jsou v Dropboxu; GitHub Pages slouží jen k testovacímu či schválenému veřejnému exportu. Staré soubory mohou v historii GitHubu zůstat i po smazání.

## D. Redakční pracovní režim
Nové zdrojové upozornění → otevřít původní dokument → ověřit význam → přiřadit firmy a zákon → textová a právní revize → případně zveřejnit. Žádná automatizace neopravuje právní nebo politická tvrzení bez kontroly.
