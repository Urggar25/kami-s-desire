"""Tests de géométrie du viewport et de caméra, sans SDK Ren'Py.

Lancez aussi le lint Ren'Py et les tests visuels documentés dans MECANIQUES_JEU.md.
"""
import ast
import math
import random
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "game" / "visuals" / "camera_geometry.rpy"
raw = SOURCE.read_text(encoding="utf-8-sig")
block = textwrap.dedent(raw.split("init -3 python:\n", 1)[1])
tree = ast.parse(block)
# Charger les fonctions pures originales, sans importer Ren'Py.
helpers = [node for node in tree.body if isinstance(node, ast.FunctionDef)
           and node.name.startswith("kd_")]
ns = {}
exec(compile(ast.Module(body=helpers, type_ignores=[]), str(SOURCE), "exec"), ns)
cover = ns["kd_cover_geometry"]
pose = ns["kd_camera_pose"]
offsets = ns["kd_camera_offsets"]
frame = ns["kd_camera_frame"]
center = ns["kd_actor_center_from_align"]
project = ns["kd_camera_project_x"]
positions = ns["kd_safe_group_positions"]
scale_cap = ns["kd_group_scale_cap"]


class CameraGeometryTests(unittest.TestCase):
    def test_native_3_2_background(self):
        scale, x, y = cover(1536, 1024, 1920, 1080)
        self.assertAlmostEqual(scale, 1.25)
        self.assertAlmostEqual(x, 0)
        self.assertAlmostEqual(y, 100)

    def test_cover_mixed_sizes(self):
        for sw, sh in [(1536, 1024), (1920, 1080), (1024, 1536), (2560, 1080), (3840, 2160), (1280, 720)]:
            for w, h in [(1920, 1080), (1280, 720), (1600, 900), (1024, 768)]:
                with self.subTest(source=(sw, sh), viewport=(w, h)):
                    k, x, y = cover(sw, sh, w, h)
                    self.assertGreaterEqual(sw*k + 1e-8, w)
                    self.assertGreaterEqual(sh*k + 1e-8, h)
                    self.assertAlmostEqual(2*x+w, sw*k)
                    self.assertAlmostEqual(2*y+h, sh*k)
                    self.assertAlmostEqual(((w/2+x)/k), sw/2)
                    self.assertAlmostEqual(((h/2+y)/k), sh/2)

    def test_camera_zoomout_and_pan(self):
        rng = random.Random(42)
        for _ in range(500):
            w, h = 1920, 1080
            x0,y0,z0 = pose(rng.uniform(-0.2,1.2),rng.uniform(-0.2,1.2),rng.uniform(0.8,2.4))
            x1,y1,z1 = pose(rng.uniform(-0.2,1.2),rng.uniform(-0.2,1.2),rng.uniform(0.8,2.4))
            dx0,dy0 = offsets(x0,y0,z0,w,h)
            dx1,dy1 = offsets(x1,y1,z1,w,h)
            for i in range(31):
                dx,dy,z = frame(dx0,dy0,z0,dx1,dy1,z1,i/30,w,h)
                self.assertGreaterEqual(z,1.0)
                self.assertLessEqual(abs(dx),w*(z-1)/2+1e-8)
                self.assertLessEqual(abs(dy),h*(z-1)/2+1e-8)
            self.assertAlmostEqual(z,z1)
            self.assertAlmostEqual(dx,dx1)
            self.assertAlmostEqual(dy,dy1)

    def test_reset(self):
        self.assertEqual(frame(600,-200,1.85,0,0,1.0,1,1920,1080),(0.0,0.0,1.0))
        self.assertEqual(pose(-0.1,1.4,0.8),(0.0,1.0,1.0))

    def test_group_j2_and_actor_centers(self):
        old = (-.11,.13,.49,.60,.72,.96,1.08,1.20)
        safe = positions(old)
        self.assertEqual(len(old),len(safe))
        self.assertTrue(all(0 <= x <= 1 for x in safe))
        self.assertTrue(all(a < b for a,b in zip(safe,safe[1:])))
        self.assertEqual(positions((0.2,0.5,0.8)),(0.2,0.5,0.8))
        self.assertAlmostEqual(center(0,1,1920),0.16)
        self.assertAlmostEqual(center(1,1,1920),0.84)
        self.assertAlmostEqual(center(.5,.82,1920),.5)
        self.assertAlmostEqual(project(.5,.5,1.67),.5)
        self.assertTrue(all(scale_cap(n) == 1.0 for n in range(1,13)))
        for x in safe:
            actor = center(x, 1.0, 1920)
            z = 1.67
            target = max(0.0, min(1.0, .5 + (actor-.5)*z/(z-1)))
            self.assertTrue(.25 <= project(actor, target, z) <= .75)


if __name__ == "__main__":
    unittest.main()
