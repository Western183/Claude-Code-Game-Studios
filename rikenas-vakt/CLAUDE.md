# Rikenas Vakt — Unreal 5.8 RTS med Claude Code Game Studios

Medeltida fantasy-RTS i stil med BFME: fyra folk (människor, alver, dvärgar,
demoner) som alla är spelbara och fritt kan allieras. Allt i C++, inga Blueprints.
Studions skills och agenter används som verktygslåda per arbetsström, se
`.claude/docs/rikenas-vakt-arbetsstrommar.md` (källa: forken, `rikenas-vakt/ARBETSSTROMMAR.md`).

## Teknik

- **Motor**: Unreal Engine 5.8 i `A:\Unreal\UE_5.8` (se `project.yaml`, `engine.path`)
- **Kod**: `Source/RikenasVaktUE/`. Regelkärnan `Sim/` (RVSim) är motorfri C++17,
  deterministisk, 10 Hz, i meter. UE-lagret speglar den (ARVSimDirector,
  ARVBattalion, ARVBuilding). HUD är en C++-canvas-HUD via `IRVHudSource`.
- **Bygg**: `Tools\Build.ps1` (`-SetupWorld`, `-Package`). Tester: `RV.Sim.*` i
  Unreal, `Tools/SimTests/run_sim_checks.sh` i molnet (ingen g++ på denna PC).
- **Nätverk**: listen-server för två spelare.

## Rikenas Vakt-regler (går före studions regler)

1. **Leveranser**: varje tråd levererar källkod till
   `Gamedevlopment\work\<tråd>\<steg>\` med `HANDOFF_<steg>.md`. Bara
   integratören ("Provbygga Rikenas Vakt i Unreal") kopierar in i RikenasVakt_UE.
2. **Unreal-låset**: håll en låsfil i `Gamedevlopment\.rv-coordination\`
   (`unreal_lock_<tråd>.txt`) när Unreal körs eller källkod kopieras in.
   Vänta medan någon annans lås finns (`Tools\with_lock.ps1` visar mönstret).
3. **CRLF** behålls i `RVSimDirector.cpp`, `RVPlayerController.*`, `RVBattalion.*`.
4. **Allt modulärt och datadrivet**: ett gemensamt förmåge- och projektilsystem
   med data per klass. Priser, balans och tider i data, inte hårdkodade.
5. **Fråga Olof** före betalda tillgångar och före allt som inte går att ångra.
6. **MSVC**: undvik C4458 (skuggade medlemmar). Bash-heredocs gör `\\n` till
   riktiga radbrytningar i C++-strängar.

## Studions arbetssätt

- `project.yaml` styr skillsen (`modes.rigor: standard`, `modes.automation: guided`).
- Designdokument hamnar i `design/gdd/`, ADR:er i `docs/architecture/`
  (Windows: samma mapp som `Docs/`). Motorreferens: `docs/engine-reference/unreal/`.
- Hjälpskript i `.claude/scripts/` ger observationer, aldrig domar.
- Speltester och skärmbilder sparas i `production/qa/evidence/`.

## Studions regler som gäller här

@.claude/docs/coordination-rules.md

@.claude/docs/coding-standards.md
