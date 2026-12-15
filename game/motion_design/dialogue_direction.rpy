# Regroupement de modules d'une même fonctionnalité. Les noms publics sont conservés.

# --- kd_character_motion ---
# One-shot additive sprite movements. No camera shake or blocking pause.
default kd_pending_character_motion = None

transform kd_motion_arc(dx, dy, rise, settle):
    subpixel True
    xoffset 0
    yoffset 0
    easeout rise xoffset dx yoffset dy
    ease settle xoffset 0 yoffset 0

transform kd_motion_shiver(dx, t):
    subpixel True
    xoffset 0
    linear t xoffset dx
    linear t xoffset (-dx)
    linear t xoffset (dx / 2)
    easeout t xoffset 0

transform kd_motion_laugh:
    subpixel True
    yoffset 0
    easeout .09 yoffset -9
    easein .09 yoffset 0
    easeout .09 yoffset -5
    easein .18 yoffset 0

transform kd_motion_idle:
    xoffset 0
    yoffset 0

init python:
    # Durations and amplitudes are deliberately small at 1920x1080.
    KD_CHARACTER_MOTIONS = {
        "sigh": (0, 9, .28, .37),
        "surprise": (0, -16, .09, .16),
        "exasperation": (5, 6, .16, .28),
        "embarrassed": (10, 5, .15, .28),
        "interest": (0, -7, .18, .27),
        "suspicion": (-5, 0, .22, .28),
        "step_back": (18, 5, .14, .21),
        "recoil": (18, 5, .14, .21),
        "approach": (0, -10, .20, .30),
        "lean_forward": (0, -11, .16, .24),
        "exhausted": (0, 15, .28, .42),
        "shock": (0, -20, .10, .20),
        "emphasis": (0, -6, .08, .17),
        "enter": (18, 0, .12, .23),
        "exit": (-18, 0, .16, .24),
    }

    def kd_character_motion(name):
        if name == "anger":
            return kd_motion_shiver(9, .045)
        if name == "nervous":
            return kd_motion_shiver(5, .125)
        if name == "hesitate":
            return kd_motion_shiver(4, .125)
        if name == "laugh":
            return kd_motion_laugh
        if name in KD_CHARACTER_MOTIONS:
            return kd_motion_arc(*KD_CHARACTER_MOTIONS[name])
        return kd_motion_idle

    def kd_queue_character_motion(tag, name):
        # Applied after the line's normal camera/lighting callback.
        store.kd_pending_character_motion = (tag, name)

    def kd_play_queued_character_motion(speaker):
        pending = store.kd_pending_character_motion
        if pending is None:
            return
        store.kd_pending_character_motion = None
        tag, name = pending
        if speaker != tag or renpy.is_skipping() or not persistent.kd_dialogue_direction:
            return
        if scene_has_no_character_sprites() or not renpy.showing(tag, layer="master"):
            return
        if renpy.get_screen("kami_broadcast_ui") or renpy.get_screen("kd_news_broadcast"):
            return
        if store.kd_direction_active and tag in kd_direct_visible():
            kd_direct_draw(tag, reaction=name)
            return
        st = store.char_state.get(tag)
        if not st:
            return
        expr = kd_direct_expression(tag)
        x, y = st.get("x", .5), st.get("y", 1.0)
        scale = st.get("group_scale", 1.0)
        mode = st.get("mode")
        z = st.get("zorder", 0)
        if st.get("group_conclave"):
            if mode == "focus":
                x,y,scale,opacity = kd_conclave_frame_pose(tag, (tag,), "medium")
                renpy.show(tag+" "+expr, tag=tag, layer="master", at_list=[kd_conclave_group_pose(x,y,scale,.025,True),kd_character_motion(name)], zorder=st.get("zorder",z))
            return
        base = [Position(xalign=x, ypos=y, yanchor=min(1.0, y))]
        if mode == "focus":
            base.append(char_focus(scale))
            if not st.get("group_conclave"):
                z = 500
        elif mode == "dim":
            base.append(char_dim(.35, scale, st.get("group_conclave", False)))
        else:
            base.append(char_restore_scaled(scale))
        renpy.show(tag + " " + expr, tag=tag, layer="master",
                   at_list=base + [kd_character_motion(name)], zorder=z)


# --- kd_direction_camera ---
# Existing camera coordinates, but deterministic ATL transitions instead of mouse tracking.
transform kd_direct_cam_ease(dx0, dy0, z0, dx1, dy1, z1, t):
    subpixel True
    xalign 0.5
    yalign 0.5
    xoffset dx0
    yoffset dy0
    zoom z0
    ease t xoffset dx1 yoffset dy1 zoom z1

transform kd_direct_cam_linear(dx0, dy0, z0, dx1, dy1, z1, t):
    subpixel True
    xalign 0.5
    yalign 0.5
    xoffset dx0
    yoffset dy0
    zoom z0
    linear t xoffset dx1 yoffset dy1 zoom z1

transform kd_direct_cam_out(dx0, dy0, z0, dx1, dy1, z1, t):
    subpixel True
    xalign 0.5
    yalign 0.5
    xoffset dx0
    yoffset dy0
    zoom z0
    easeout t xoffset dx1 yoffset dy1 zoom z1

transform kd_direct_cam_in(dx0, dy0, z0, dx1, dy1, z1, t):
    subpixel True
    xalign 0.5
    yalign 0.5
    xoffset dx0
    yoffset dy0
    zoom z0
    easein t xoffset dx1 yoffset dy1 zoom z1

init python:
    def kd_direct_clamp(v, lo=0.0, hi=1.0):
        return max(lo, min(hi, float(v)))

    def kd_direct_center_for(x, zoom):
        return 0.5 if zoom <= 1.001 else kd_direct_clamp(0.5+(x-0.5)*zoom/(zoom-1))

    def kd_direct_cam_apply(x, y, z, duration=.4, easing="ease"):
        x, y, z = kd_direct_clamp(x), kd_direct_clamp(y), kd_direct_clamp(z, 1, 1.67)
        t = kd_direct_clamp(duration, 0, 2)
        if renpy.is_skipping() or not persistent.kd_dialogue_direction:
            t = 0
        factory = {"ease": kd_direct_cam_ease, "linear": kd_direct_cam_linear,
                   "easein": kd_direct_cam_in, "easeout": kd_direct_cam_out}.get(easing, kd_direct_cam_ease)
        for layer in ("bgcam", "master"):
            x0, y0, z0 = kd_camera_pose(*cam_current(layer))
            w, h = config.screen_width, config.screen_height
            dx0, dy0 = kd_camera_offsets(x0, y0, z0, w, h)
            dx1, dy1 = kd_camera_offsets(x, y, z, w, h)
            if not t:
                dx0, dy0, z0 = dx1, dy1, z
            if not t and z == 1.0:
                renpy.show_layer_at([], layer=layer)
            else:
                renpy.show_layer_at([factory(dx0,dy0,z0,dx1,dy1,z,t)], layer=layer)
            if layer == "bgcam":
                store.bg_cam_x_cur, store.bg_cam_y_cur, store.bg_cam_z_cur = x,y,z
            else:
                store.cam_x_cur, store.cam_y_cur, store.cam_z_cur = x,y,z


# --- kd_direction_cast ---
# Existing sprites only. No facial or skeletal asset is synthesized.
transform kd_direct_pose(x, y, scale=1.0, facing=1, dim=0.0, dx=0, dy=0, t=.22, active=False, opacity=1.0):
    subpixel True
    xalign x
    ypos y
    yanchor min(1.0, y)
    zoom scale
    xzoom facing
    alpha opacity
    matrixcolor (TintMatrix("#ced8e8") * BrightnessMatrix(dim) * SaturationMatrix(0.80) if -0.20 < dim < 0 else TintMatrix("#8d97b8") * BrightnessMatrix(dim) * SaturationMatrix(0.55) if dim < 0 else TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0))
    xoffset 0
    yoffset (10 if active else 0)
    easeout t xoffset dx yoffset dy
    ease t xoffset 0 yoffset 0

# Composition permanente : contraste et léger accent vertical, sans
# téléportation, changement de profondeur ou disparition.
transform kd_conclave_group_pose(x, y, scale=1.0, dim=0.0, active=False):
    subpixel True
    xalign x
    ypos y
    yanchor 1.0
    zoom scale
    xzoom 1.0
    alpha 1.0
    xoffset 0
    yoffset (-5 if active else 0)
    matrixcolor BrightnessMatrix(dim) * SaturationMatrix(1.0 if dim >= 0.0 else .96)

transform kd_direct_move(x0, x, y, scale=1.0, facing=1, t=.35, dim=0.0):
    subpixel True
    xalign x0
    ypos y
    yanchor min(1.0, y)
    zoom scale
    xzoom facing
    alpha 1.0
    matrixcolor (TintMatrix("#ced8e8") * BrightnessMatrix(dim) * SaturationMatrix(0.80) if -0.20 < dim < 0 else TintMatrix("#8d97b8") * BrightnessMatrix(dim) * SaturationMatrix(0.55) if dim < 0 else TintMatrix("#ffffff") * BrightnessMatrix(0.0) * SaturationMatrix(1.0))
    ease t xalign x

transform kd_direct_arrive(x, y, scale=1.0, facing=1, dx=90, t=.3):
    subpixel True
    xalign x
    ypos y
    yanchor min(1.0, y)
    zoom scale
    xzoom facing
    alpha 0.0
    xoffset dx
    easeout t alpha 1.0 xoffset 0

transform kd_direct_depart(x, y, scale=1.0, facing=1, dx=160, t=.3):
    subpixel True
    xalign x
    ypos y
    yanchor min(1.0, y)
    zoom scale
    xzoom facing
    alpha 1.0
    easein t alpha 0.0 xoffset dx

init python:
    KD_DIRECT_REACTIONS = {
        "sigh": (0,8,.27), "surprise": (-9,-14,.13), "exasperation": (4,7,.24),
        "embarrassed": (12,5,.25), "interest": (0,-8,.28), "laugh": (0,-9,.14),
        "suspicion": (-5,0,.25), "silence": (0,0,.3),
        "step_back": (18,6,.28), "approach": (-12,-8,.28),
        "recoil": (18,6,.175), "anger": (9,0,.09), "hesitate": (5,3,.25),
        "lean_forward": (0,-11,.20), "exhausted": (0,15,.35),
        "nervous": (5,0,.25), "shock": (0,-16,.15), "emphasis": (0,-6,.125),
    }

    def kd_direct_visible():
        return tuple(a for a in store.kd_direction_actors
                     if a in store.char_state and renpy.showing(a, layer="master"))

    def kd_direct_expression(tag):
        attrs = renpy.get_attributes(tag, layer="master") or ()
        if attrs and renpy.has_image(tag+" "+attrs[0]):
            return attrs[0]
        return store.char_state.get(tag, {}).get("expr","neutre")

    def kd_conclave_frame_pose(tag, targets=(), kind="wide"):
        # Invariant : aucun plan de parole ne peut masquer ou déplacer un
        # représentant. Les cibles sont des indications de mise en scène,
        # et non une liste des sprites autorisés à l'écran.
        st = kd_conclave_restore_geometry(tag)
        return st.get("x", .5), st.get("y", 1.0), st.get("group_scale", 1.0), 1.0

    def kd_conclave_camera_pose(tag=None, tight=False):
        if tag not in store.char_state or not store.char_state[tag].get("group_conclave"):
            return .5, .5, 1.0
        st = kd_conclave_restore_geometry(tag)
        ratio = (1024.0 * .60 * st.get("group_scale", 1.0)) / config.screen_width
        center = st.get("x", .5) * (1.0-ratio) + ratio/2.0
        # The outermost faces stay within the frame. Never center-crop a row.
        return .5 + (center-.5)*.8, .45, (1.045 if tight else 1.025)

    def kd_conclave_camera(tag=None, tight=False, duration=.24):
        pose = kd_conclave_camera_pose(tag, tight)
        if any(abs(a-b) > .0001 for a,b in zip(cam_current("master"), pose)):
            kd_direct_cam_apply(*pose, duration=duration)

    def kd_direct_refresh_focus():
        for actor in kd_direct_visible():
            kd_direct_draw(actor)

    def kd_direct_draw(tag, reaction=None, dim=None, old_x=None, entry=None):
        if tag not in kd_direct_visible():
            return
        st = store.char_state[tag]
        x,y = st.get("x",.5),st.get("y",1.0)
        expr = kd_direct_expression(tag)
        st["expr"],st["mode"] = expr,None
        scale,facing,depth = store.kd_direction_poses.get(tag,(st.get("group_scale",1.0),1,0))
        speaker = store.kd_direction_speaker
        active = speaker == tag
        if dim is None:
            dim = (-0.12 if st.get("group_conclave") else -0.28) if speaker is not None and not active else 0.0
        if st.get("group_conclave"):
            x, y, scale, opacity = kd_conclave_frame_pose(tag, store.kd_direction_targets, store.kd_direction_plan)
            # Contraste discret, sans désaturer fortement les autres.
            dim = -.16 if speaker and not active else (.025 if active else 0.0)
            skip = renpy.is_skipping() or not persistent.kd_dialogue_direction
            tr = [kd_conclave_group_pose(x,y,scale,dim,active)]
            if reaction and not skip:
                tr.append(kd_character_motion(reaction))
            renpy.show(tag+" "+expr, tag=tag, layer="master", at_list=tr, zorder=st.get("zorder",0))
            return
        if active and not st.get("group_conclave") and len(kd_direct_visible()) < 4 and store.kd_direction_profile != "casual":
            scale = max(scale, .98)
        # Match historical speaker contrast and foreground ordering.
        # Keep the authored composition and camera untouched.
        skip = renpy.is_skipping() or not persistent.kd_dialogue_direction
        if reaction:
            dx,dy,t = KD_DIRECT_REACTIONS.get(reaction,(0,0,.2))
            tr = kd_direct_pose(x,y,scale,facing,dim,0,0,0)
            if not skip:
                tr = [tr, kd_character_motion(reaction)]
        elif entry is not None:
            tr = kd_direct_arrive(x,y,scale,facing,entry,0 if skip else .3)
        elif old_x is not None:
            tr = kd_direct_move(x if skip else old_x,x,y,scale,facing,0 if skip else .22,dim)
        else:
            tr = kd_direct_pose(x,y,scale,facing,dim,0,0,0 if skip else .13,active and not skip)
        # Un locuteur ne doit pas traverser les personnages du premier rang.
        z = st.get("zorder", 0) + depth
        if active and not st.get("group_conclave"):
            z = 500
        renpy.show(tag+" "+expr,tag=tag,layer="master",at_list=(tr if isinstance(tr,list) else [tr]),zorder=z)


# --- kd_direction_core ---
# Opt-in: legacy autofocus remains active everywhere outside begin/end.
default persistent.kd_dialogue_direction = True
default kd_direction_active = False
default kd_direction_mode = "assisted"
default kd_direction_profile = "casual"
default kd_direction_actors = ()
default kd_direction_signature = None
default kd_direction_history = ()
default kd_direction_age = 0
default kd_direction_plan = "wide"
default kd_direction_targets = ()
default kd_direction_locked = False
default kd_direction_poses = {}
default kd_direction_original = {}
default kd_direction_camera_original = None
default kd_direction_hold = 0
default kd_direction_speaker = None

init python:
    class KDDialogueDirector(object):
        def begin(self, profile="casual", actors=None, auto=True, mode=None):
            if store.kd_direction_active:
                self.end()
            if profile not in KD_DIRECT_PROFILES:
                raise ValueError("Unknown direction profile")
            if not persistent.kd_dialogue_direction or scene_has_no_character_sprites():
                return
            store.kd_direction_mode = mode or ("assisted" if auto else "manual")
            if store.kd_direction_mode not in ("manual","assisted","automatic"):
                raise ValueError("Unknown direction mode")
            store.kd_direction_actors = tuple(actors or store.group_members)
            store.kd_direction_original = {a:dict(store.char_state[a]) for a in kd_direct_visible()}
            store.kd_direction_camera_original = (cam_current("bgcam"),cam_current("master"))
            store.kd_direction_signature = cinema_scene_signature()
            store.kd_direction_profile = profile
            store.kd_direction_active = True
            store.kd_direction_speaker = None
            store.kd_direction_history = ()
            store.kd_direction_age = 0
            store.kd_direction_locked = False
            store.kd_direction_hold = 0
            store.kd_direction_poses = {}
            self.recompose()
            self.shot("wide",duration=0,hold=0)

        def recompose(self):
            # Read the existing blocking; do not rearrange a scene on begin.
            for actor in kd_direct_visible():
                st = store.char_state[actor]
                if actor not in store.kd_direction_poses:
                    store.kd_direction_poses = dict(store.kd_direction_poses, **{actor:(st.get("group_scale",1.0),1,0)})

        def profile(self,name):
            if name not in KD_DIRECT_PROFILES:
                raise ValueError("Unknown direction profile")
            store.kd_direction_profile = name

        def lock(self):
            store.kd_direction_locked = True

        def unlock(self):
            store.kd_direction_locked = False

        def camera(self,x=.5,y=.5,zoom=1.0,duration=.4,easing="ease"):
            if store.kd_direction_active:
                kd_direct_cam_apply(x,y,zoom,duration,easing)

        def shot(self,kind,target=None,duration=None,hold=2):
            if not store.kd_direction_active:
                return
            visible = kd_direct_visible()
            targets = (target,) if isinstance(target,str) else tuple(target or ())
            targets = tuple(a for a in targets if a in visible)
            gap,solo,time = KD_DIRECT_PROFILES[store.kd_direction_profile]
            t = time if duration is None else duration
            if kind not in ("wide","medium","close","two","field","reverse","reaction","detail","subjective","split","isolate","retreat"):
                raise ValueError("Unknown direction shot")
            if kind not in ("wide","retreat","detail","subjective") and not targets:
                kind = "wide"
            renpy.hide_screen("kd_direction_split")
            if visible and all(store.char_state[a].get("group_conclave") for a in visible):
                # Micro-travelling collectif : les onze restent dans le cadre.
                store.kd_direction_plan, store.kd_direction_targets = kind, targets
                store.kd_direction_age = 0
                store.kd_direction_hold = max(0, int(hold))
                subject = targets[0] if len(targets) == 1 and kind not in ("wide","retreat","detail","subjective") else None
                kd_conclave_camera(subject, kind in ("close","reaction","isolate"), t)
                kd_direct_refresh_focus()
                return
            if kind == "split" and len(targets)>=2:
                if not renpy.is_skipping():
                    renpy.show_screen("kd_direction_split",targets=targets[:3])
                x,y,z = .5,.5,1.0
            elif kind in ("wide","retreat"):
                x,y,z = .5,.5,1.0
            elif kind=="detail":
                x,y,z = .5,.84,1.45
            elif kind=="subjective":
                x,y,z = .5,.46,1.12
            else:
                positions = [cinema_actor_center(a) for a in targets]
                mid = sum(positions)/len(positions)
                if kind=="two":
                    z = min(1.48,1.0/max(.68,max(positions)-min(positions)+.24))
                elif kind in ("close","reaction","isolate"):
                    z = min(1.78,solo+.18)
                elif kind=="field":
                    z = solo
                elif kind=="reverse":
                    z = max(1.32,solo-.14)
                else:
                    z = max(1.30,solo-.08)
                # Les plans ordinaires privilégient les interlocuteurs ciblés,
                # sans chercher à conserver tous les personnages à l'écran.
                if kind in ("two", "medium", "field", "reverse"):
                    z = min(1.67, max(z, cinema_focus_zoom()) if len(targets) == 1 else z)
                else:
                    z = min(z, 1.67)
                x,y = kd_direct_center_for(mid,z),(.34 if kind in ("close","reaction","isolate") else .40)
                if targets and all(store.char_state[a].get("group_conclave") for a in targets):
                    rows = [store.char_state[a].get("y", 1.0) for a in targets]
                    # Recentrer la hauteur sur la rangée effectivement filmée.
                    y = .24 if max(rows) < 1.14 else (.65 if min(rows) >= 1.14 else .44)
            kd_direct_cam_apply(x,y,z,t,"easeout" if kind=="reaction" else "ease")
            store.kd_direction_plan,store.kd_direction_targets = kind,targets
            store.kd_direction_age = 0
            store.kd_direction_hold = max(0,int(hold))
            # Camera changes do not reset sprite focus or ongoing reactions.

        def fixed_close(self, tag, duration=.35):
            self.shot("close", tag, duration=duration, hold=0)
            self.lock()

        def simultaneous(self, targets):
            self.shot("split", tuple(targets), duration=.18, hold=0)
            self.lock()

        def two_shot(self,a,b,duration=None):
            self.shot("two",(a,b),duration)

        def split(self,a,b):
            self.shot("split",(a,b))

        def detail(self,x=.5,y=.85,zoom=1.5,duration=.4):
            self.shot("detail",duration=0)
            self.camera(x,y,zoom,duration)

        def react(self,tag,reaction):
            if store.kd_direction_active:
                kd_direct_draw(tag,reaction=reaction)

        def interrupt(self,tag,intensity=.5):
            self.shot("reaction",tag,duration=max(.12,.34-.2*kd_direct_clamp(intensity)),hold=1)
            self.react(tag,"interest")

        def place(self,tag,x=None,depth=0,scale=1.0,facing=1):
            if not store.kd_direction_active or tag not in kd_direct_visible():
                return
            old_x = store.char_state[tag].get("x",.5)
            if x is not None:
                store.char_state[tag]["x"] = kd_direct_clamp(x)
                store.char_pos[tag] = store.char_state[tag]["x"]
            store.kd_direction_poses = dict(store.kd_direction_poses,**{tag:(kd_direct_clamp(scale,.85,1.12),-1 if facing<0 else 1,int(depth))})
            kd_direct_draw(tag,old_x=old_x)

        def enter(self,tag,expr="neutre",x=.5,fast=False):
            showP(tag,expr,x)
            store.group_members = list(dict.fromkeys(list(store.group_members)+[tag]))
            if not store.kd_direction_active:
                return
            store.kd_direction_actors = tuple(dict.fromkeys(store.kd_direction_actors+(tag,)))
            store.kd_direction_original = dict(store.kd_direction_original,**{tag:dict(store.char_state[tag])})
            self.shot("wide",hold=0)
            kd_direct_draw(tag,entry=(-1 if x<.5 else 1)*(160 if fast else 90))

        def leave(self,tag,fast=False):
            if not store.kd_direction_active or tag not in kd_direct_visible():
                if renpy.is_skipping():
                    renpy.hide(tag, layer="master")
                    store.char_pos.pop(tag, None)
                    store.char_state.pop(tag, None)
                else:
                    hideP(tag)
                store.group_members = [a for a in store.group_members if a != tag]
                store.kd_direction_actors = tuple(a for a in store.kd_direction_actors if a != tag)
                return
            st = store.char_state[tag]
            if st.get("group_conclave"):
                self.shot("wide", duration=0, hold=0)
            x,y = st.get("x",.5),st.get("y",1.0)
            scale,facing,depth = store.kd_direction_poses.get(tag,(1.0,1,0))
            t = 0 if renpy.is_skipping() else (.16 if fast else .30)
            renpy.show(tag+" "+kd_direct_expression(tag),tag=tag,layer="master",at_list=[kd_direct_depart(x,y,scale,facing,-160 if x<.5 else 160,t)],zorder=st.get("zorder",0)+depth)
            if t:
                renpy.pause(t)
            renpy.hide(tag,layer="master")
            store.group_members = [a for a in store.group_members if a!=tag]
            store.char_state.pop(tag,None)
            store.char_pos.pop(tag,None)
            store.kd_direction_actors = tuple(a for a in store.kd_direction_actors if a!=tag)
            self.shot("retreat",hold=0)

        def focus(self,tag):
            if store.kd_direction_active:
                store.kd_direction_speaker = tag if tag in kd_direct_visible() else None
                kd_direct_refresh_focus()

        def end(self,restore=True):
            store.kd_silent_reaction = None
            if not store.kd_direction_active:
                return
            same_scene = cinema_scene_signature()==store.kd_direction_signature
            renpy.hide_screen("kd_direction_split")
            if same_scene:
                for a in kd_direct_visible():
                    original = store.kd_direction_original.get(a,{})
                    st = store.char_state[a]
                    st["expr"],st["mode"] = kd_direct_expression(a),None
                    if restore:
                        st["x"] = original.get("x",st.get("x",.5))
                        st["y"] = original.get("y",st.get("y",1.0))
                        store.char_pos[a] = st["x"]
                    renpy.show(a+" "+st["expr"],tag=a,layer="master",at_list=[char_group_place(st.get("x",.5),st.get("y",1.0),st.get("group_scale",1.0))],zorder=st.get("zorder",0))
            store.kd_direction_active = False
            store.kd_direction_speaker = None
            store.kd_direction_actors = ()
            store.kd_direction_poses = {}
            store.kd_direction_original = {}
            store.kd_direction_locked = False
            store.kd_direction_hold = 0
            saved = store.kd_direction_camera_original
            store.kd_direction_camera_original = None
            if same_scene and restore and saved:
                for layer,pose in zip(("bgcam","master"),saved):
                    cam_apply(*pose,t=0.0,layers=(layer,))
            else:
                cam_reset(t=0.0)
            store._focus_last_params = dict(tag="__REGROUP__")

        def on_line(self,tag):
            if not store.kd_direction_active:
                return False
            if (not persistent.kd_dialogue_direction or scene_has_no_character_sprites()
                    or cinema_scene_signature()!=store.kd_direction_signature
                    or renpy.get_screen("kd_news_broadcast") is not None
                    or renpy.get_screen("kami_broadcast_ui") is not None):
                self.end(restore=False)
                return False
            visible = kd_direct_visible()
            if not visible:
                self.end(restore=False)
                return False
            if tag=="__NARRATOR__":
                if store.kd_direction_speaker is not None and any(store.char_state[a].get("group_conclave") for a in visible):
                    store.kd_direction_speaker = None
                    kd_direct_refresh_focus()
                    kd_conclave_camera()
                return True
            if tag not in visible:
                if store.kd_direction_speaker is not None:
                    store.kd_direction_speaker = None
                    kd_direct_refresh_focus()
                if not store.kd_direction_locked and store.kd_direction_mode!="manual" and store.kd_direction_plan!="wide":
                    self.shot("wide",duration=.20,hold=0)
                return True
            # Focus is independent of camera holds, locks and cut cadence.
            previous_speaker = store.kd_direction_speaker
            if previous_speaker != tag:
                if previous_speaker in visible and store.char_state[previous_speaker].get("group_conclave"):
                    old = store.char_state[previous_speaker]
                    if kd_direct_expression(previous_speaker) in ("colere", "colere_noire", "colere2", "rire", "rire_profond", "joie"):
                        # Revenir à une expression d'écoute plutôt que figer le cri.
                        old["expr"] = "neutre"
                        renpy.show(previous_speaker + " neutre", tag=previous_speaker, layer="master")
                store.kd_direction_speaker = tag
                kd_direct_refresh_focus()
            store.kd_direction_age += 1
            hist = (store.kd_direction_history+(tag,))[-6:]
            store.kd_direction_history = hist
            if store.char_state[tag].get("group_conclave"):
                # L'accent suit le locuteur sans isoler le reste du groupe.
                if previous_speaker == tag:
                    if any(store.char_state[a].get("conclave_seat_version") != KD_CONCLAVE_SEAT_VERSION for a in visible):
                        kd_direct_refresh_focus()
                    elif kd_direct_expression(tag) != store.char_state[tag].get("expr"):
                        kd_direct_draw(tag)
                else:
                    tight = tag in store.kd_direction_targets and store.kd_direction_plan in ("close","reaction","isolate")
                    kd_conclave_camera(tag, tight)
                if store.kd_direction_hold:
                    store.kd_direction_hold -= 1
                return True
            if store.kd_direction_hold:
                store.kd_direction_hold -= 1
                if store.kd_direction_locked or tag in store.kd_direction_targets or store.kd_direction_plan in ("wide","retreat","detail","subjective"):
                    return True
                store.kd_direction_hold = 0
            if store.kd_direction_locked:
                return True
            if store.kd_direction_mode == "manual":
                # Une coupe manuelle sur A/B ne doit pas laisser un nouveau
                # locuteur C hors du cadre. Ne pas toucher aux plans verrouillés,
                # réactions, plans subjectifs ni aux détails explicitement posés.
                if (store.kd_direction_plan in ("two", "medium", "field", "reverse")
                        and tag not in store.kd_direction_targets):
                    x, y, z = cam_current("master")
                    projected = kd_camera_project_x(cinema_actor_center(tag), x, z)
                    if projected < 0.23 or projected > 0.77:
                        self.shot("medium", tag, duration=CINEMA_FOCUS_TIME, hold=0)
                return True
            gap = KD_DIRECT_PROFILES[store.kd_direction_profile][0]
            if store.kd_direction_mode=="automatic":
                gap = max(1,gap-1)
            previous = hist[-2] if len(hist)>1 else None
            plan = store.kd_direction_plan
            targets = store.kd_direction_targets
            profile = store.kd_direction_profile
            age = store.kd_direction_age
            recent = tuple(dict.fromkeys(hist[-4:]))
            # Never let a dense cast remain a static wall of sprites.
            if len(visible)>=6:
                if previous != tag:
                    kind = "field" if plan in ("reverse","wide","retreat") else "reverse"
                    if age>=3 and len(recent)>=3 and plan not in ("wide","retreat"):
                        kind = "medium"
                    self.shot(kind,tag,hold=0)
                elif age>=3 and plan not in ("close","reaction"):
                    self.shot("close",tag,hold=0)
                return True
            # A sustained line can earn a push-in even without a speaker change.
            if previous == tag:
                if age>=gap+1 and plan in ("wide","two","medium","field","reverse"):
                    self.shot("close" if profile in ("comedy","confrontation") else "medium",tag,hold=0)
                return True
            if previous is None:
                self.shot("medium",tag,hold=0)
                return True
            # Two-shot is a temporary composition, not a permanent lock.
            alternating = len(hist)>=4 and hist[-1]==hist[-3] and hist[-2]==hist[-4]
            if alternating and previous in visible and plan!="two" and age>=gap:
                if abs(store.char_state[tag]["x"]-store.char_state[previous]["x"])<=.58:
                    self.shot("two",(previous,tag),hold=0)
                    return True
            if plan=="two" and tag in targets and age<gap+1:
                return True
            if plan=="two" and age>=gap+1:
                self.shot("reverse",tag,hold=0)
                return True
            if tag not in targets or age>=gap:
                kind = "reverse" if plan=="field" else "field"
                if profile in ("comedy","confrontation") and len(recent)<=2 and plan not in ("close","reaction"):
                    kind = "close"
                elif len(recent)>=3 and age>=gap+2 and plan!="wide":
                    kind = "wide"
                self.shot(kind, None if kind=="wide" else tag,hold=0)
            return True

define kd_direct = KDDialogueDirector()

# Face cutaway: below say and HUD; not two independent scene cameras.
screen kd_direction_split(targets):
    zorder -1
    modal False
    add Solid("#0b1725")
    $ panel_width = config.screen_width // len(targets)
    $ panel_height = int(config.screen_height * .70)
    for i, tag in enumerate(targets):
        fixed:
            xpos (i * panel_width)
            ypos 70
            xysize (panel_width, panel_height)
            clipping True
            add Solid(kd_char_color(tag), xysize=(panel_width, 6))
            add kd_face(tag, size=min(650, panel_width - 40)) xalign 0.5 ypos 35
            if i > 0:
                add Solid("#d6e5ed", xysize=(3, panel_height))


# --- kd_direction_profiles ---
# (minimum lines between cuts, solo zoom, move duration)
init -1 python:
    KD_DIRECT_PROFILES = {
        "casual": (2, 1.55, 0.26),
        "comedy": (1, 1.70, 0.17),
        "intimate": (3, 1.57, 0.45),
        "debate": (2, 1.58, 0.23),
        "confrontation": (1, 1.72, 0.16),
        "horror": (4, 1.54, 0.75),
    }
