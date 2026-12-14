"""Test the actual Ren'Py fragment topology with Python, without rendering.
Run: python tools/check_roadmap_fragments.py
"""
import ast
import re
import textwrap
from pathlib import Path

root = Path(__file__).resolve().parents[1]
folder = root / "game" / "roadmap"
source = (folder / "roadmap_menu.rpy").read_text(encoding="utf-8")
data_part = source.split("init -2 python:\n", 1)[1].split("\ntransform roadmap_scan_sweep:", 1)[0]
parsed = ast.parse(textwrap.dedent(data_part))
node_assignment = next(n for n in parsed.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "ROADMAP_NODES" for t in n.targets))
nodes = ast.literal_eval(node_assignment.value)
by_id = {n["id"]: n for n in nodes}
assert len(by_id) == len(nodes), "Duplicate roadmap ID"
assert all(p in by_id for n in nodes for p in n.get("requires", [])), "Missing parent"

def is_day(node):
    return node.get("kind") == "day" or node.get("category") == "day"

def is_timeline(node):
    return is_day(node) or node.get("kind") in ("ending", "divergence", "vote", "route", "event", "scene")

def allowed(node, dlc=True, secret=True, devoures=True):
    if node.get("pack") == "devoures_routes" and not devoures:
        return False
    if node.get("dev_only") or (node.get("hidden_until_discovered") and not secret):
        return False
    label = node.get("label") or ""
    if not dlc and (label == "kd_dlc_la_peau_des_autres" or re.match(r"^_(?:2[1-9]|30)_0_1_1", label) or re.match(r"^_20_0_1_1_(?:LACHER|KAEL_|IRIS_QTE_ECHEC)", label)):
        return False
    return True

env = dict(ROADMAP_NODES=nodes, ROADMAP_NODE_BY_ID=by_id, roadmap_is_day=is_day,
           roadmap_is_timeline_node=is_timeline, roadmap_should_show=lambda n: True)
engine = (folder / "roadmap_fragments.rpy").read_text(encoding="utf-8")
exec(compile(textwrap.dedent(engine.split("init -1 python:\n", 1)[1].split("\n# Ren'Py 8.3 uses", 1)[0].split("\ninit 100 python:", 1)[0]), "roadmap_fragments.rpy", "exec"), env)
for dlc, secret, devoures in ((False, False, False), (True, False, False), (False, False, True), (True, True, True)):
    env["roadmap_should_show"] = lambda n: allowed(n, dlc, secret, devoures)
    pending = ["day_0"]
    fragments = {}
    all_nodes = set()
    while pending:
        anchor = pending.pop()
        if anchor in fragments:
            continue
        model = env["kd_rm_fragment"](anchor)
        fragments[anchor] = model
        assert model["start"] <= model["end"] <= model["start"] + 5
        assert anchor in model["nodes"]
        assert anchor not in model["frontiers"]
        assert len(model["positions"]) == len(set(model["positions"].values()))
        assert all(allowed(by_id[k], dlc, secret, devoures) for k in model["nodes"])
        assert all(p in model["nodes"] and k in model["nodes"] for p, k in model["edges"])
        all_nodes.update(model["nodes"])
        pending.extend(model["frontiers"])
    first = fragments["day_0"]
    assert set(first["frontiers"]) == {"day_5_statu_quo", "day_5_trade"}
    assert "day_6_price_of_yes" not in fragments["day_5_statu_quo"]["nodes"]
    assert "day_6_incident" not in fragments["day_5_trade"]["nodes"]
    assert "ending_day1_asphyxia" in all_nodes
    assert "ending_doppelganger_revelation" in all_nodes
    assert ("ending_tomas_princesse" in all_nodes) == (dlc)
    assert ("ending_j30_julian_return" in all_nodes) == dlc
    assert all(f"day_devoures_{d}" in all_nodes for d in range(16, 23))
    assert "ending_devoures_free" in all_nodes
    assert all((f"day_devoures_{d}" in all_nodes) == devoures for d in range(23, 31))
    assert all((f"ending_devoures_{k}" in all_nodes) == devoures for k in ("collectif", "autorite", "rupture"))
    print("Origine=%s secret=%s Devoures=%s: %d fragments, max %d nodes, %d distinct nodes" % (dlc, secret, devoures, len(fragments), max(len(f["nodes"]) for f in fragments.values()), len(all_nodes)))
print("OK — local graph contracts")

# UI entry contracts: active day rather than previously seen labels, exact boundary navigation.
from types import SimpleNamespace
env["roadmap_should_show"] = lambda n: allowed(n, True, True)
env["kd_evolution_pending"] = lambda n: False
env["store"] = SimpleNamespace(main_menu=True, current_day=24,
    kd_rm_active_day_node="day_24_0_1_1_0_0", roadmap_current_node=None,
    roadmap_unlocked_nodes=[])
assert env["kd_rm_open"]()["selected"] == "day_0"
env["store"].main_menu = False
assert env["kd_rm_open"]()["selected"] == "day_24_0_1_1_0_0"
for day, key in [(5,"day_5_trade"),(10,"day_10_0_1_1"),(15,"day_15_0_1_1_0"),(20,"day_20_0_1_1_0"),(25,"day_25_0_1_1_0_1")]:
    env["store"].current_day = day
    env["store"].kd_rm_active_day_node = key
    nav = env["kd_rm_open"]()
    assert nav["selected"] == key, (day, nav["selected"])
    assert nav["fragment"]["anchor"] == key, (day, nav["fragment"]["anchor"])
    assert nav["trail"][-1][1] == key
env["store"].current_day = 27
for key in ("day_tomas_nyra_27", "day_27_0_1_1_0_1", "day_27_secret_0_1_1_0_0_1"):
    env["store"].kd_rm_active_day_node = key
    assert env["kd_rm_open"]()["selected"] == key
print("OK — main menu, HUD day and boundary history")
