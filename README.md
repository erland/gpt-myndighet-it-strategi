# IT-strategen för myndigheter

GPT för källspårbara och myndighetsanpassade IT-strategier för svenska myndigheter.

**Projektversion 0.2.0 · GPT Byggaren 1.7.1.** Version 0.1.0 är föregående stabila domänbaslinje. Den strategiska metoden, de 15 arbetsfaserna och den kanoniska instruktionen har inte ändrats.

## Metod och struktur

Styrning och uppdrag → verksamhetsmål → evidens och nuläge → förändringstryck → strategiska IT-frågor → mål → vägval och principer → förflyttningar → konsekvenser → färdplan och uppföljning.

- `src/instructions/system.md` – enda kanoniska beteendekällan.
- `knowledge/` – metodkunskap, `schemas/` – strukturerade kontrakt, `tests/` och `evals/` – testunderlag.
- `gpt-project.yaml` – projektmodell och distributionskontrakt.
- `project-status.yaml` – auktoritativ utvecklingsstatus; läs även `STATUS.md` och `docs/development-plan.md`.

## Distributioner

Sex paket byggs från samma källa: Chat ZIP, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode. Custom GPT är ett historiskt distributionsformat och byggs inte längre. Projekt-ZIP levereras separat.

Alla paket är strukturellt testbara. Full funktion kräver aktuell webbresearch, läsbar och skrivbar arbetsyta samt persistent status; utan dessa måste assistenten redovisa begränsningar. Nya Claude- och OpenCode-paket är kandidater för värdtest, inte verifierad runtimeparitet. Ingen separat projekt-Engine krävs eftersom Python-skripten enbart används till bygg och test.

## Bygg och verifiering

Installera Python-beroenden från `requirements-ci.txt`. Den oförändrade kanoniska distributionsmotorn från GPT Byggaren 1.7.1 är installerad i källträdet; ingen hämtning av latest/main behövs.

```bash
export PYTHONDONTWRITEBYTECODE=1
python scripts/validate-project.py
python scripts/validate-hygiene.py
python scripts/validate-schemas.py
python scripts/run-research-source-tests.py
python scripts/run-strategic-derivation-tests.py
python scripts/run-end-to-end-tests.py
python scripts/lint_gpt_project.py
python scripts/build_distributions.py --version "$(cat VERSION)"
python scripts/validate_distributions.py
python scripts/validate_generated_delivery.py --project-root . --dist-dir dist --version "$(cat VERSION)" --require-current-targets
python scripts/validate-migrated-parity.py
(cd dist && sha256sum -c SHA256SUMS.txt)
```

CI kör samma kontroller. Release-workflowet använder taggen som versionskälla och publicerar sex runtime-ZIP, projekt-ZIP, checksummor och leveransmanifest. `dist/` och `build/` är genererade. De tidigare distributionskällorna och byggskripten finns kvar som historisk baslinje, inte som aktiv byggväg.

## Nästa steg

Granska migrationsrapporten i `docs/migration-1.7.1.md`, kör PR-CI och testa faktisk research, state och rapportleverans i respektive värd. Först därefter bedöms release. Historisk pilot och release finns i `docs/pilot-review-step-31.md` och `docs/stable-release-report-0.1.0.md`.
