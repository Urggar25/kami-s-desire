# Compteurs de partie.
default succes_ch5_encounters = []
default succes_ch5_rewinds = 0
default succes_ch5_kael_j15 = False

init python:
    def succes_ch5_encounter(key):
        if key not in store.succes_ch5_encounters:
            store.succes_ch5_encounters = store.succes_ch5_encounters + [key]
        if set(("j14_tomas", "j14_lysa", "j15_elen", "j16_julian", "j16_nyra")).issubset(store.succes_ch5_encounters):
            unlock_succes("succes037")

    def succes_ch5_rewind(frame_index):
        if frame_index > 0:
            store.succes_ch5_rewinds += 1
            if store.succes_ch5_rewinds >= 10:
                unlock_succes("succes033")

    def succes_ch5_video_check():
        findings = store.investigation_video_findings
        if set(("photo", "grip", "camera", "lips")).issubset(findings.get("kael_photo", [])) and set(("entry", "drawing", "look")).issubset(findings.get("noam_room", [])):
            unlock_succes("succes032")
