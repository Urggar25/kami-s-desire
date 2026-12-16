# Les Dévorés — état de partie et raccords de distribution.
# Variables propres à la route, sans impact sur L'Origine.
default devoures_provisions = 0
default devoures_reported_provisions = False
default devoures_requisition_choice = "cacher"
default devoures_public_stock = 0
default devoures_j16_refutations = 0
default devoures_choice = "refuser"
default devoures_policy = "collectif"

label devoures_day_end(day):
    stop devoures_ambience fadeout .25
    $ roadmap_complete("day_devoures_%d" % day)
    $ hideGroup()
    $ current_period = "Nuit"
    call end_day(str(day+1), sleeping=True) from _call_devoures_next_day
    return

label devoures_dlc_entry:
    if not kd_dlc_unlocked("devoures_routes"):
        jump devoures_ending_free
    $ roadmap_complete("devoures_choice_j22")
    call devoures_day_end(22) from _call_devoures_day_end22
    jump expression "devoures_j23"

label devoures_finish(ending_id):
    stop devoures_ambience fadeout .25
    $ roadmap_complete("day_devoures_%d" % int(current_day))
    $ hideGroup()
    stop music fadeout 2.0
    scene black with fade
    $ kd_ending_record(ending_id)
    call screen kd_ending_reached(ending_id=ending_id)
    return
