# Migrering till GPT Byggaren 1.7.1

## Inventering och beslut

Källa: erland/gpt-myndighet-it-strategi, main, Git tree `7bea6d2587331bf5b47a210e4dec721d7277d80a`. Samtliga 164 ursprungliga filer återskapade och verifierade mot Git blob-SHA-1. Version 0.1.0 → 0.2.0 (minor för distributionsutökning, ingen ändring av domänlogik).

Säker kopieringsmigrering stannade avsiktligt vid äldre OpenAI Plugin-mappning. Originalrapport: `migration-initial-discovery-1.7.1.json`. Granskning visade att Plugin hade canonical instruktion, alla Knowledge-filer, policy och schemas men inga runtime-skript. Mappning till `runtime.plugin`, sex canonical target-definitioner och en sammanhållen skill med explicita resurser. Ingen uppdelning av den sammanhängande 15-fasprocessen och ingen separat Engine. Custom GPT avaktiverad; tidigare konfiguration och distributioner behålls historiskt.

## Motor och paket

Originalmotorn 1.7.1 från installerad Skill: självtest PASS (63 filer, SHA-256, isolerad installation och sex runtimebyggen). Installerade originalfiler och mallar i källträdet utan egen paketerare. CI och release använder den versionslåsta kopian; release-taggen styr artefaktversionen. Chat, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin är byggmål. Claude och OpenCode är kandidatpaket i avvaktan på fullständiga värdtest. Projektnamn och ID bevarade (inget gpt-prefix).

## Dokumentation och filhygien

README, PROJECT, STATUS, utvecklingsplan, projektstatus, arkitektur, runtimeprofil och CI/release uppdaterade. Historiska distributionskällor, projektvaliderare och byggskript har behållits men märkts som gamla. Inga ursprungliga filer raderade. Nio canonical lint-varningar gäller avsiktligt kvarvarande identiska historiska Markdown-projektioner. Ingen kunskapsfil, domänschema, test eller kanonisk instruktion borttagen.

## Slutverifiering – lokala kontroller

- Källprojekt och källhygien: PASS
- Schema- och kontraktkontroller: PASS
- 7 research/källfall, 15 härledningstest och end-to-end-referensscenario: PASS
- Canonical GPT-lint: 0 fel, 9 varningar (historiska dubbletter)
- Bygg och canonical distributionsvalidering: PASS för sex runtimepaket och projekt-ZIP
- Leveransmanifest och SHA-256: PASS
- Paketeringsparitet (full instruktion, metodkunskap, skillresurser, state och capability-kontrakt): PASS

Begränsning: ingen faktisk livekörning av någon av de sex värdarna har gjorts. Claude Projects paketerar instruktion och metodkunskap men inte alla JSON Schemas som separata filer; kritiska kontrakt finns redan i instruktionen, och vid behov måste schemafiler tillföras från källprojektet. Knowledge-index utelämnas i projektioner enligt originalmotorn; Skill-paket har uttryckligen även indexet. Pröva webbresearch, källhänvisningar, tillgängliga filer, skrivning, resume och rapporter i varje värd. PR-CI samt releasekörning på GitHub återstår. Ingen releasegodkänd status.

Ren uppackning av projekt-ZIP: samtliga CI-kommandon passerade och ombyggnad gav identiska SHA-256 för alla sju ZIP-filer. Lokal release-taggsimulering `v0.2.0-rc.1` passerade med versionerade filer, distributionsvalidering och checksummor. GitHub Actions och publicering är inte faktiskt körda.

Filinventering mot originalet: 164 av 164 filer finns kvar, 16 uppdaterade (projektmetadata, dokumentation och workflows); canonical instruktion, knowledge, tester och evals byte-identiska.
