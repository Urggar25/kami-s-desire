# Music direction — preserve playback across consecutive cues.
init python:
    def kd_ost(primary, fallback):
        path = getattr(audio, primary)
        if renpy.loadable(path):
            return path
        return getattr(audio, fallback)

    def kd_music_cue(track, fadein=1.0, fadeout=0.6):
        if not renpy.loadable(track):
            renpy.log("KD missing OST: " + track)
            return
        renpy.music.play(track, channel="music", loop=True, fadein=fadein,
                         fadeout=fadeout, if_changed=True)

# Store the previous score in rollback-aware Ren'Py state.
default kd_secondary_music_stack = []

init python:
    def kd_secondary_music_begin():
        store.kd_secondary_music_stack = store.kd_secondary_music_stack + [renpy.music.get_playing(channel="music")]

    def kd_secondary_music_end():
        if not store.kd_secondary_music_stack:
            return
        previous = store.kd_secondary_music_stack[-1]
        store.kd_secondary_music_stack = store.kd_secondary_music_stack[:-1]
        if previous:
            kd_music_cue(previous, fadein=1.2, fadeout=0.8)
        else:
            renpy.music.stop(channel="music", fadeout=0.8)

    def kd_exploration_music():
        # One continuous score for navigation, never restart at every door.
        day = getattr(store, "current_day", 1)
        if day >= 25:
            track = audio.music_anxiety
        elif day >= 10:
            track = audio.music_mystery_01
        else:
            track = audio.music_daily_02
        kd_music_cue(track, fadein=1.5, fadeout=0.8)
