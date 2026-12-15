"""Contrôle structurel de la réalisation des Dévorés."""
from pathlib import Path
import struct
root = Path(__file__).resolve().parents[1]
game = root / "game"
direction = (game / "scenario/devoures_direction.rpy").read_text()
files = list((game / "scenario").glob("[0-9]*_devoures.rpy")) + list((game / "dlc/devoures_routes/scenario").glob("*_devoures.rpy"))
scripts = "\n".join(f.read_text() for f in files)
for name in ("devoures_stockage", "devoures_cafeteria_locked", "bg_cg078", "bg_cg079", "bg_cg080"):
    folder = "cg" if name.startswith("bg_cg") else "scene"
    img = game / "images/background" / folder / (name + ".png")
    with img.open("rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", img
    w, h = struct.unpack(">II", header[16:24])
    assert w >= 1280 and h >= 720, (img, w, h)
    label = name if name.startswith("bg_") else "bg_" + name
    assert "image " + label in direction and "scene " + label in scripts
    if name.startswith("bg_cg"):
        assert f'unlock_gallery_image("{name}")' in scripts
assert "sensitive calendar_seen and reception_seen" in direction
assert "Return(first_panel)" in direction
assert "JOUR 20  •  22:14" in direction and "Révision validée : jour 18" in direction
assert (game / "scenario/devoures_common.rpy").read_text().count("stop devoures_ambience") == 2
for f in files:
    for line in f.read_text().splitlines():
        if "$ showGroup(" in line:
            assert "instant=True" in line, (f, line)
print("Direction Les Dévorés : contrôles OK")
