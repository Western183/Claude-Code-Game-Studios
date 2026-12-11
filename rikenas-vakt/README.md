# Rikenas Vakt-kit för Claude Code Game Studios

Det här kitet installerar studions skills, agenter, regler och hooks i
Unreal-projektet `RikenasVakt_UE`, anpassade för Rikenas Vakt.

| Fil | Blir i RikenasVakt_UE |
|---|---|
| `project.yaml` | `project.yaml` (Unreal 5.8, kodrot `Source/RikenasVaktUE`, `rigor: standard`, `automation: guided`) |
| `CLAUDE.md` | `CLAUDE.md` (våra regler: work-mappar, Unreal-låset, CRLF, datadrivet) |
| `ARBETSSTROMMAR.md` | `.claude/docs/rikenas-vakt-arbetsstrommar.md` (skills och agenter per tråd) |
| forkens `.claude/` | `.claude/` (utan `permissions.defaultMode`, så sessionens eget läge gäller) |
| forkens `docs/engine-reference/unreal/` | `docs/engine-reference/unreal/` (samma mapp som `Docs/` på Windows) |

## Installera (integratören)

1. Ta Unreal-låset i `Gamedevlopment\.rv-coordination\` som vid kopiering av källkod.
2. Prova först:
   `python <kit>\install_rv.py C:\Users\olofw\OneDrive\Skrivbord\Gamedevlopment\RikenasVakt_UE --dry-run`
3. Installera: samma rad utan `--dry-run`. Skriptet stannar om `.claude/`,
   `CLAUDE.md` eller `project.yaml` redan finns; `--force` flyttar dem först till
   `_ccgs_backup_<tid>\`.
4. Släpp låset. Starta om Claude Code-sessionen i RikenasVakt_UE så att hooks
   och regler laddas, och kör `/project-settings` för att se inställningarna.

`<kit>` är mappen `rikenas-vakt` i en utcheckning av forken, eller i
`Gamedevlopment\work\game-studios\` efter att `game-studios-kit.zip` packats upp
där (zippen innehåller `rikenas-vakt/`, `.claude/` och `docs/engine-reference/`).

## Krav och kända effekter

- **Git Bash och Python** behövs för hooks. Utan Git Bash stänger hooks av sig
  och sessionen säger det vid start; skills fungerar ändå.
- **Spärrar** i `.claude/settings.json`: bland annat `rm -rf`,
  `Remove-Item -Recurse` och force-push nekas när de skrivs som ett eget
  kommando. Skript som `Tools\Build.ps1` påverkas inte.
- Ingen påverkan på Unreal-bygget: inget läggs i `Source/` eller `Content/`.
- Ångra: ta bort `.claude\`, `CLAUDE.md`, `project.yaml` och
  `docs\engine-reference\` (eller flytta tillbaka säkerhetskopian).
