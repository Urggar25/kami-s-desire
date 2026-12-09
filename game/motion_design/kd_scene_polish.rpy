# Polissage J4-J6 : aucun asset, aucun menu.
default kd_light_override = None
default kd_sensory_override = None
default kd_kami_glitch_level = 0
default kd_kami_glitch_day = None
default kd_bc_motion = None
default kd_bc_motion_started = 0.0
default kd_silent_reaction = None

transform kd_cg_frame(x=.5, y=.5, start_zoom=1.0, end_zoom=1.08, duration=2.4):
    subpixel True
    xalign x
    yalign y
    zoom (max(1.0, start_zoom))
    ease duration zoom (max(1.0, end_zoom))

transform kd_sensory_focus(radius=5.0, duration=1.3):
    blur radius
    easeout duration blur 0.0

transform kd_sensory_drift(amplitude=0.65, duration=2.2):
    subpixel True
    xalign .5
    yalign .5
    zoom (max(1.045, 1.0 + 2.0 * abs(amplitude) * 0.017453293 * max(float(config.screen_width)/config.screen_height,float(config.screen_height)/config.screen_width)))
    rotate_pad False
    rotate 0.0
    ease duration rotate amplitude
    ease duration rotate (-amplitude)
    ease duration rotate 0.0
    repeat

transform kd_sensory_pain:
    subpixel True
    xalign .5
    yalign .5
    zoom 1.035
    blur 4.0
    easeout 1.1 blur 0.0 zoom 1.0

transform kd_night_cg:
    matrixcolor (TintMatrix("#aeb8cf") * SaturationMatrix(.80) * BrightnessMatrix(-.20))

transform kd_emergency_cg:
    matrixcolor (TintMatrix("#ffb8ae") * BrightnessMatrix(-.07))

init python:
    def kd_set_light(mode=None):
        store.kd_light_override = None if mode is None else (
            mode, getattr(store, "current_day", None), getattr(store, "current_period", None))

    def kd_light_mode():
        value = getattr(store, "kd_light_override", None)
        if value and value[1:] == (getattr(store, "current_day", None), getattr(store, "current_period", None)):
            return value[0]
        return None

    def kd_light_matrix(st=0.0):
        mode = kd_light_mode()
        if mode == "night":
            return TintMatrix("#aeb8cf") * SaturationMatrix(.80) * BrightnessMatrix(-.20)
        if mode == "party":
            return TintMatrix("#fff0d4") * SaturationMatrix(1.04) * BrightnessMatrix(-.035)
        if mode == "emergency":
            import math
            wave = .5 + .5 * math.sin(float(st) * 2.2)
            return TintMatrix("#ffaaa3") * BrightnessMatrix(-.14 + .09 * wave)
        if mode == "backup":
            return TintMatrix("#ffe1ac") * BrightnessMatrix(-.08)
        return None

    def kd_set_sensory(mode=None):
        store.kd_sensory_override = None if mode is None else (
            mode, getattr(store, "current_day", None), getattr(store, "current_period", None))

    def kd_sensory_mode():
        v = getattr(store, "kd_sensory_override", None)
        if v and v[1:] == (getattr(store, "current_day", None), getattr(store, "current_period", None)):
            return v[0]
        return None

    def kd_door_timing():
        if renpy.is_skipping():
            return (0.0, 0.0, 0.0, .0)
        if kd_light_mode() == "emergency":
            return (.10, .10, .20, .9)
        if kd_light_mode() == "night" or str(getattr(store, "current_period", "")).lower() == "nuit":
            return (.18, .18, .42, .45)
        if kd_sensory_mode() in ("fatigue", "drunk", "pain"):
            return (.18, .18, .42, .65)
        return (.18, .18, .42, 1.0)

    def kd_set_kami_glitch(level=0):
        store.kd_kami_glitch_level = max(0, min(4, int(level)))
        store.kd_kami_glitch_day = getattr(store, "current_day", None)

    def kd_kami_glitch_pose(st):
        if renpy.is_skipping() or getattr(store, "kd_kami_glitch_day", None) != getattr(store, "current_day", None):
            return (0, 0, 1.0)
        level = getattr(store, "kd_kami_glitch_level", 0)
        if level <= 0:
            return (0, 0, 1.0)
        period = (0, 4.0, 2.7, 1.8, 1.25)[level]
        phase = st % period
        if phase < .12:
            return (3 * level, -level, .83)
        if phase < .22 and level >= 2:
            return (-4 * level, level, .72)
        if phase < .36 and level >= 3:
            return (2 * level, 0, .50 if level == 4 else .78)
        return (0, 0, 1.0)

    def kd_bc_react(reaction):
        import time
        if not store.broadcast_char or renpy.is_skipping():
            return
        store.kd_bc_motion = reaction
        store.kd_bc_motion_started = time.time()

    def kd_bc_offset():
        import time
        import math
        age = time.time() - getattr(store, "kd_bc_motion_started", 0.0)
        if renpy.is_skipping() or not (0 <= age < .48) or not getattr(store, "kd_bc_motion", None):
            return (0, 0, 0.0)
        decay = max(0.0, 1.0-age/.48)
        reaction = store.kd_bc_motion
        if reaction in ("anger", "nervous", "hesitate"):
            return (int(6 * decay * math.sin(age*38)), 0, 0.0)
        if reaction in ("shock", "surprise", "recoil", "step_back"):
            return (int(8*decay), int(-9*decay), .025*decay)
        return (0, int(5*decay), 0.0)

    def kd_listen(speaker, listener, reaction="interest"):
        store.kd_silent_reaction = (speaker, listener, reaction, cinema_scene_signature())

    def kd_listener_on_line(tag):
        cue = getattr(store, "kd_silent_reaction", None)
        if cue is None:
            return
        store.kd_silent_reaction = None
        if (tag != cue[0] or renpy.is_skipping() or not persistent.kd_dialogue_direction
                or cue[3] != cinema_scene_signature()
                or not store.kd_direction_active or cue[1] not in kd_direct_visible()
                or cue[0] == cue[1]):
            return
        kd_direct.react(cue[1], cue[2])

    def kd_polish_reset():
        if renpy.get_screen("j50_emergency_lighting") is not None:
            renpy.hide_screen("j50_emergency_lighting")
        if renpy.get_screen("j601_kami_glitch") is not None:
            renpy.hide_screen("j601_kami_glitch")
        kd_set_light()
        kd_set_sensory()
        kd_set_kami_glitch()
        store.kd_silent_reaction = None
        store.kd_bc_motion = None
