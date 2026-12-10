default succes_j22_nyra = False
default succes_j25_bonus = False
default succes_j25_retry = False
default succes_j26_error = False
default persistent.succes_j24_votes = []

init python:
    def succes_pack_available(sid):
        if sid in ["succes046","succes047","succes048","succes049","succes050","succes051","succes052","succes053","succes054","succes055","succes056","succes057","succes058","succes059","succes060","succes061","succes062","succes063","succes064","succes065","succes066","succes067","succes068","succes069"]:
            return kd_dlc_unlocked("doppelganger_routes")
        return True

    def succes_j24_vote_seen(result):
        if getattr(store, "_in_replay", None):
            return
        seen = list(persistent.succes_j24_votes or [])
        if result not in seen:
            persistent.succes_j24_votes = seen + [result]
            renpy.save_persistent()
        if set(("adoption", "rejet")).issubset(persistent.succes_j24_votes):
            unlock_succes("succes053")

    def succes_doppel_endings_check():
        ids = ("peau", "compte", "ma_place", "laisse", "destination", "depart", "liberer", "prix", "poids", "ta_place", "reus", "bouc", "princesse", "keyper")
        if kd_dlc_unlocked("doppelganger_routes") and all(kd_ending_known(eid) for eid in ids):
            unlock_succes("succes069")
