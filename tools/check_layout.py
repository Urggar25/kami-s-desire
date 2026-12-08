"""Vérifie les frontières du dépôt, sans démarrer Ren’Py."""
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
# Chemins historiques. Placer les nouveaux systèmes dans leur dossier
# plutôt que d’allonger cette liste.
ROOT_RPY = {
    'character_intro_hologram.rpy',
    'codex.rpy',
    'daily_exploration.rpy',
    'dlc_doppelganger_trailer.rpy',
    'gui.rpy',
    'impact_fx.rpy',
    'investigation_pa.rpy',
    'investigation_system.rpy',
    'kd_news_actors.rpy',
    'kd_news_audio.rpy',
    'kd_news_broadcast.rpy',
    'kd_staging.rpy',
    'kd_vn_video_motion.rpy',
    'messenger.rpy',
    'minigame_debat_phase1.rpy',
    'minigame_halteres.rpy',
    'noam_interupt.rpy',
    'options.rpy',
    'screens.rpy',
    'script.rpy',
    'stat_dialogues.rpy',
    'stat_dialogues_11_20.rpy',
    'story_pack_origine_teaser.rpy',
    'transform.rpy',
    'version_2_1_trailer.rpy',
    'version_3_0_trailer.rpy',
    'vote_phase3_final.rpy',
}


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    issues = []
    for value in tracked:
        path = PurePosixPath(value)
        if not path.parts or path.parts[0] != "game":
            continue
        if path.name.endswith(".bak") or path.name == "_delete_rpyc.bat":
            issues.append(f"Archive ou outil à sortir du jeu : {path}")
        if len(path.parts) == 2 and path.suffix == ".rpy" and path.name not in ROOT_RPY:
            issues.append(f"Script à classer par système : {path}")
    if issues:
        print("\n".join(sorted(issues)))
        return 1
    print("Rangement du dépôt : OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
