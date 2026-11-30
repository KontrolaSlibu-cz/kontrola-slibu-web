# Evidence předvolebních slibů 2025 – redakční metodika

Zdrojem veřejného seznamu je původní pracovní evidence získaná z volebních programů ANO a Motoristé sobě. Obsahuje 362 tematických částí programů (233 ANO; 129 Motoristé sobě) a 512 **předběžných kandidátů** na samostatné sliby (347 ANO; 165 Motoristé sobě). Rozdělení je redakční pomůcka a nemusí přesně odpovídat počtu samostatných závazků. Původní znění, strana a dokument jsou uvedeny u každého kandidáta. Není pravdivé označovat 512 položek za individuálně schválený katalog závazků.

## Význam stavů

- **Splněno – zelená:** měřitelné jádro slibu bylo prokazatelně naplněno, případně s uvedením rozsahu a termínu. Je nutné rozlišit schválení zákona od jeho účinnosti a reálného dopadu.
- **Porušeno – červená:** existuje konkrétní, doložený čin nebo definitivní výsledek v rozporu s jednoznačným závazkem. Jen nezahájená práce před koncem období nestačí.
- **Zatím neřešeno – šedá:** byla ověřena absence relevantního kroku v definovaném rozsahu a období; nikoliv pouhá absence informace v monitoru.
- **V řešení – modrá:** existuje konkrétní návrh, jednání nebo rozhodnutí, ale slib není prokazatelně dovršen.
- **Nelze zatím vyhodnotit – žlutá:** nedostatečná redakční kontrola, neurčitý slib, nesrovnatelné údaje, nebo nedostatek aktuálních důkazů. Výchozí stav u všech 512 kandidátů.

## Pravidla

Ke každé změně stavu musí patřit datum redakční kontroly, důkaz (nejlépe primární), explicitní odůvodnění a jméno/iniciály kontrolujícího. Slib je při ověřování porovnáván *s doslovným zněním volebního programu*, ne s následným programovým prohlášením vlády. Není dovoleno vyvozovat porušení zákona či neoprávněné čerpání z obecné skupinové vazby.

Redakční editor `redakce_EDITOR_SLIBU_LOKALNE.html` se používá **pouze místně**, nikdy nepatří do veřejného GitHub Pages. Stáhne aktualizovaný JSON a CSV audit. Historie je navíc ukládána do pole `history` každého změněného slibu; samotný GitHub eviduje také historii commitů. U kontroverzního závěru ověřte i původní dokument a umožněte opravu v případě zjištění nové skutečnosti.

### Nezávislé automatické sledování

Monitor v `scripts/monitor_sources.py` pouze sleduje změny textu zvolených úředních stránek a vytváří redakční podněty v GitHub Issues. **Nikdy automaticky nepřepíná status splněno/porušeno.** Výpadek zdroje se hlásí jako chyba, nikoli změna. Nové adresy potřebují živé ověření dostupnosti a stabilní struktury. Zdrojové stránky mohou měnit menu a bannery – událost z monitoru není sama o sobě změna právního stavu.
