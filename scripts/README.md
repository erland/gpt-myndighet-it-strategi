# Scripts

Aktiv byggväg från 0.2.0: originalmotorn GPT Byggaren 1.7.1 (`build_distributions.py`, `validate_distributions.py`, `validate_generated_delivery.py`, `lint_gpt_project.py` och deras bibliotek). Se README i roten för kommandon. `validate-migrated-parity.py` kontrollerar att alla sex paketen bevarar domänbeteende, knowledge och kontrakt.

Domäntester som fortsatt körs i CI: `validate-project.py`, `validate-hygiene.py`, `validate-schemas.py`, `run-research-source-tests.py`, `run-strategic-derivation-tests.py` och `run-end-to-end-tests.py`.

Historiska 0.1.0-verktyg, bevarade byte-identiskt för spårbarhet och inte anropade av nuvarande CI/release: `build-chat-zip.py`, `build-custom-gpt.py`, `build-openai-plugin.py`, `build-release.py`, `validate-openai-plugin.py`, `validate-runtime-parity.py`, `validate-release-readiness.py` och `validate-workflow-parity.py`. Dessa förutsätter den gamla profilen och ska inte användas för 0.2.0; kör dem mot 0.1.0 vid historisk reproduktion. Ingen av Python-filerna är en deklarerad runtime-tool.
