# Rikenas Vakt — vilka skills och agenter varje arbetsström använder

Studions skills är verktyg, inte en process vi måste följa från början. Inga
epics, sprintar eller fas-grindar just nu. Använd raden för din ström.

| Ström (tråd, work-mapp) | Skills | Agenter |
|---|---|---|
| Mekanik och ekonomi (`ue-mechanics`) | `/quick-design` för varje ny regel från Olof, `/balance-check` på `RVSimData` (ClassBalance, priser, folkbalans) | systems-designer, economy-designer, game-designer |
| Murar och belägring (`ue-walls`) | `/quick-design`, `/balance-check` (murskada per sort, tornnivåer) | systems-designer, level-designer |
| Motståndar-AI (`ue-ai`) | `/balance-check` för AI-nivåer, `/quick-design` | ai-programmer |
| HUD (`ue-ui`) | `/ux-design`, `/ux-review` (bottenrad, krafter, tooltips med resurser) | ux-designer, ui-programmer |
| Modeller och stad (`ue-models`, `ue-city`) | `/art-bible` (en BFME-stil för fyra folk), `/asset-spec`, `/asset-audit` (`SM_<FOLK>_<TYP>_01`) | art-director, technical-artist |
| Soldater (`rv-soldiers`) | `/asset-spec`, `/asset-audit` | art-director, technical-artist |
| Effekter och animation (`ue-fx`) | `/perf-profile` (4 ms-budget) | technical-artist, performance-analyst |
| Karta och vegetation (`ue-map-megascans`) | `/perf-profile` (3 ms-budget) | level-designer, world-builder |
| Integratör (RikenasVakt_UE) | `/smoke-check`, `/code-review`, `/bug-report`, `/playtest-report`, `/tech-debt` | unreal-specialist, ue-replication-specialist, lead-programmer, qa-lead |
| Helheten (koordinatorn) | `/reverse-document` (designdokument ur RVSim-koden), `/scope-check`, senare `/review-all-gdds` | producer, creative-director |

## Används inte nu

`/prototype`, `/start`, `/brainstorm` (webbspel), Godot- och Unity-agenter,
ue-gas-specialist, ue-umg-specialist och ue-blueprint-specialist (RVSim är
motorfri C++, HUD är canvas, inga Blueprints), live-ops, release och lokalisering.

## Regler som går före studions

- Leveranser till `Gamedevlopment\work\<tråd>\`, bara integratören kopierar in.
- Unreal-låset i `.rv-coordination\` gäller även kopiering av källkod.
- Olof godkänner riktning; trådar frågar honom via sina egna trådar, inte via
  studions frågeformulär.
