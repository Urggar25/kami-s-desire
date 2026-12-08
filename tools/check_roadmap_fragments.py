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

def allowed(node, dlc=True, secret=True):
    if node.get("dev_only") or (node.get("hidden_until_discovered") and not secret):
        return False
    label = node.get("label") or ""
    if not dlc and (label == "kd_dlc_la_peau_des_autres" or re.match(r"^_(?:2[1-9]|30)_0_1_1", label) or re.match(r"^_20_0_1_1_(?:LACHER|KAEL_|IRIS_QTE_ECHEC)", label)):
        return False
    return True

env = dict(ROADMAP_NODES=nodes, ROADMAP_NODE_BY_ID=by_id, roadmap_is_day=is_day,
           roadmap_is_timeline_node=is_timeline, roadmap_should_show=lambda n: True)
engine = (folder / "roadmap_fragments.rpy").read_text(encoding="utf-8")
exec(compile(textwrap.dedent(engine.split("init -1 python:\n", 1)[1]), "roadmap_fragments.rpy", "exec"), env)
for dlc, secret in ((False, False), (True, False), (True, True)):
    env["roadmap_should_show"] = lambda n: allowed(n, dlc, secret)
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
        assert all(allowed(by_id[k], dlc, secret) for k in model["nodes"])
        assert all(p in model["nodes"] and k in model["nodes"] for p, k in model["edges"])
        all_nodes.update(model["nodes"])
        pending.extend(model["frontiers"])
    first = fragments["day_0"]
    assert set(first["frontiers"]) == {"day_5_statu_quo", "day_5_trade"}
    assert "day_6_price_of_yes" not in fragments["day_5_statu_quo"]["nodes"]
    assert "day_6_incident" not in fragments["day_5_trade"]["nodes"]
    assert "ending_day1_asphyxia" in all_nodes
    assert "ending_doppelganger_revelation" in all_nodes
    assert ("ending_tomas_princesse" in all_nodes) == (dlc and secret)
    assert ("ending_j30_julian_return" in all_nodes) == dlc
    print("DLC=%s secret=%s: %d fragments, max %d nodes, %d distinct nodes" % (dlc, secret, len(fragments), max(len(f["nodes"]) for f in fragments.values()), len(all_nodes)))
print("OK — local graph contracts")
