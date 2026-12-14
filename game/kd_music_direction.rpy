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
