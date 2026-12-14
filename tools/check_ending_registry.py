"""Static contract for the ending archive; run from repository root with Python 3."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
game = root / "game"
registry_paths = [game / "ui/ending_registry.rpy", game / "dlc/doppelganger_routes/endings.rpy", game / "dlc/devoures_routes/endings.rpy"]
registered = {}
for path in registry_paths:
    if not path.exists():
        continue
    for m in re.finditer(r'^\s+kd_ending_register\("([^"]+)",\s*(\d+),\s*(\d+),.*?,\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)"(?:, pack="([^"]+)")?\)\s*$', path.read_text(encoding="utf-8"), re.M):
        key, number, day, node, art, choice, pack = m.groups()
        assert key not in registered, key
        registered[key] = (int(number), node, art, choice, pack)
assert {key for key, entry in registered.items() if not entry[-1]} == {"free_asphyxia", "free_grille", "devoures_free"}
assert sorted(entry[0] for entry in registered.values() if not entry[-1]) == [1, 2, 3]
paid = [entry for entry in registered.values() if entry[-1] == "doppelganger_routes"]
if (game / "dlc/doppelganger_routes/endings.rpy").exists():
    assert sorted(e[0] for e in paid) == list(range(1, 15))
if (game / "dlc/devoures_routes/endings.rpy").exists():
    assert sorted(e[0] for e in registered.values() if e[-1] == "devoures_routes") == [1, 2, 3]
sources = "\n".join(p.read_text(encoding="utf-8") for p in list((game / "scenario").rglob("*.rpy")) + list((game / "dlc").rglob("*.rpy")))
roadmap = (game / "roadmap/roadmap_menu.rpy").read_text(encoding="utf-8")
for key, (_, node, art, choice, pack) in registered.items():
    assert f'"id": "{node}"' in roadmap, (key, node)
    assert f'kd_ending_checkpoint("replay_{key}")' in sources, key
    assert f'kd_ending_checkpoint("{choice}")' in sources, choice
    if key.startswith("devoures_"):
        assert f'call devoures_finish("{key}")' in sources, key
        assert 'call screen kd_ending_reached(ending_id=ending_id)' in sources
        assert 'kd_ending_record(ending_id)' in sources
        continue
    assert f'ending_id="{key}"' in sources, key
    assert f'kd_ending_record("{key}")' in sources or (key in ("bouc", "princesse", "keyper") and "kd_ending_record(ending_id)" in sources), key
print(f"OK: {len(registered)} registered endings, roadmap, records and checkpoint call sites.")
