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


# Cohérence du nouveau J16 : crise collective, route manuelle et inventaires.
j16 = (game / "scenario/16_devoures.rpy").read_text()
j17 = (game / "scenario/17_devoures.rpy").read_text()
j18 = (game / "scenario/18_devoures.rpy").read_text()
route_map = (game / "scenario/map.rpy").read_text()
refutations = (game / "minijeu/devoures_refutations.rpy").read_text()
assert "_DEV16_CONCLAVE" in j16 and "_DEV16_CONCLAVE" in route_map
assert "CORRIDOR_NAVIGATION(\"sas\")" in j16
assert "trial_session_resume(KDTS_RING[:12])" in j16
assert 'devoures_j16_refute("elen")' in j16 and 'devoures_j16_refute("vol")' in j16
assert "portions adaptées" in refutations and "Kami calculait les portions" in j16
assert "Tu as de la nourriture cachée" in j16 and "Moi, je lui fais confiance" in j16
assert "devoures_public_stock = devoures_provisions" in j16
assert "if devoures_public_stock > 0:" in j17 and "devoures_public_stock = 0" in j17
assert "if devoures_provisions > 0:" in j17 and "if devoures_provisions > 0:" in j18
assert "douze petites portions" not in j18.lower()
print("J16 Les Dévorés : continuité structurelle OK")

print("Direction Les Dévorés : contrôles OK")
