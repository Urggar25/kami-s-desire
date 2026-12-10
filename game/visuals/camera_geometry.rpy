# Géométrie du viewport commun, compatible Ren'Py 8.3.
# Un décor est d'abord rendu à sa taille réelle, puis couvert et recadré.
# Aucun fond opaque n'est ajouté : les fenêtres transparentes des portes
# et les masques de clic des couloirs restent transparents.

init -3 python:
    import math as _kd_geometry_math

    def kd_cover_geometry(source_w, source_h, viewport_w, viewport_h):
        if min(source_w, source_h, viewport_w, viewport_h) <= 0:
            return 1.0, 0.0, 0.0
        scale = max(float(viewport_w) / source_w, float(viewport_h) / source_h)
        return scale, max(0.0, (source_w * scale - viewport_w) / 2.0), max(0.0, (source_h * scale - viewport_h) / 2.0)

    def kd_camera_pose(x, y, z):
        return max(0.0, min(1.0, float(x))), max(0.0, min(1.0, float(y))), max(1.0, float(z))

    def kd_camera_offsets(x, y, z, width, height):
        x, y, z = kd_camera_pose(x, y, z)
        return (0.5 - x) * width * (z - 1.0), (0.5 - y) * height * (z - 1.0)

    def kd_camera_frame(dx0, dy0, z0, dx1, dy1, z1, progress, width, height):
        p = max(0.0, min(1.0, float(progress)))
        p = p * p * (3.0 - 2.0 * p)
        zoom = max(1.0, z0 + (z1 - z0) * p)
        edge_x = width * (zoom - 1.0) / 2.0
        edge_y = height * (zoom - 1.0) / 2.0
        dx = max(-edge_x, min(edge_x, dx0 + (dx1 - dx0) * p))
        dy = max(-edge_y, min(edge_y, dy0 + (dy1 - dy0) * p))
        return dx, dy, zoom

    def kd_actor_center_from_align(x, scale, viewport_w, sprite_width=614.4):
        # xalign place un sprite dans la largeur RESTANTE, pas son centre
        # sur x * largeur_ecran. Les sprites standard font 1024 * 0.60.
        x = max(0.0, min(1.0, float(x)))
        ratio = max(0.0, min(1.0, sprite_width * float(scale) / float(viewport_w)))
        return x * (1.0 - ratio) + ratio / 2.0

    def kd_camera_project_x(center, x, zoom):
        return 0.5 + (center - 0.5) * zoom + (0.5 - x) * (zoom - 1.0)

    def kd_safe_group_positions(positions):
        values = tuple(float(x) for x in positions)
        if not values:
            return values
        lo, hi = min(0.0, min(values)), max(1.0, max(values))
        if lo == 0.0 and hi == 1.0:
            return values
        # Préserver l'ordre et les espacements relatifs des compositions
        # historiques qui débordent (ex. -0.11, 1.20), sans écraser les bords.
        return tuple(0.02 + 0.96 * (x - lo) / (hi - lo) for x in values)

    def kd_group_scale_cap(count):
        if count >= 10:
            return 0.76
        if count >= 8:
            return 0.82
        if count >= 6:
            return 0.88
        if count >= 4:
            return 0.95
        return 1.0

    class KDViewport(renpy.Displayable):
        """Un vrai canevas de la résolution virtuelle, pas un ATL fit hérité."""
        def __init__(self, child, **kwargs):
            super(KDViewport, self).__init__(**kwargs)
            self.child = renpy.displayable(child)
            self._cover_geometry = (1.0, 0.0, 0.0)

        def visit(self):
            return [self.child]

        def per_interact(self):
            renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            w, h = int(config.screen_width), int(config.screen_height)
            source = renpy.render(self.child, w, h, st, at)
            sw, sh = source.get_size()
            if sw <= 0 or sh <= 0:
                return renpy.Render(w, h)
            scale, left, top = kd_cover_geometry(sw, sh, w, h)
            self._cover_geometry = (scale, left, top)
            if sw == w and sh == h:
                return source
            # Render.zoom et subsurface(focus=True) existent en Ren'Py 8.3.
            # Le zoom porte sur les enfants du nouveau Render, jamais sur
            # l'objet source en cache. Le résultat est exactement w × h.
            scaled = renpy.Render(int(_kd_geometry_math.ceil(sw * scale)),
                                  int(_kd_geometry_math.ceil(sh * scale)))
            scaled.blit(source, (0, 0))
            scaled.zoom(scale, scale)
            return scaled.subsurface((left, top, w, h), focus=True, subpixel=True)

        def event(self, ev, x, y, st):
            scale, left, top = self._cover_geometry
            return self.child.event(ev, (x + left) / scale, (y + top) / scale, st)

    def adaptive_fullscreen(child):
        return KDViewport(child, xalign=0.5, yalign=0.5)

    def cover_screen(child):
        return adaptive_fullscreen(child)
