# Keep the original illustrations and put clean, editable English labels on top.
# The same Composite bounds preserve scaling and button alignment in each screen.

init python:
    def kd_tablet_label_patch(width, height, caption, size=15, angle=8.5):
        badge = Fixed(
            Solid("#121c27"),
            Transform(
                Text(caption, font="fonts/Rajdhani-SemiBold.ttf", size=size, color="#eaf7ff"),
                xalign=0.5, yalign=0.5,
            ),
            xysize=(width, height),
        )
        return Transform(badge, rotate=angle, rotate_pad=False)

    def kd_phone_label_patch(width, height, caption, size, background, color="#dff8ff"):
        return Fixed(
            Solid(background),
            Transform(
                Text(caption, font="fonts/Rajdhani-SemiBold.ttf", size=size, color=color),
                xpos=3, yalign=0.5,
            ),
            xysize=(width, height),
        )

    def kd_tablet_home_art():
        art = "images/ui/tablette/tablette_4.png"
        if preferences.language != "english":
            return art
        return Composite(
            (1536, 1024),
            (0, 0), art,
            (414, 261), kd_tablet_label_patch(103, 23, "MESSAGES"),
            (578, 284), kd_tablet_label_patch(64, 23, "PROFILE"),
            (687, 300), kd_tablet_label_patch(141, 23, "VOTING DOSSIER"),
            (848, 323), kd_tablet_label_patch(117, 23, "STATS"),
            (566, 476), kd_tablet_label_patch(101, 23, "ACHIEVEMENTS"),
            (394, 626), kd_tablet_label_patch(272, 25, "CONCLAVE — PERSONAL TERMINAL", size=15, angle=11.0),
        )

    def kd_day3_phone_vote_art():
        art = "gui/day3/phone_screen_vote.png"
        if preferences.language != "english":
            return art
        return Composite(
            (430, 760),
            (0, 0), art,
            (24, 21), kd_phone_label_patch(335, 51, "NEXT VOTE", 36, "#081a25"),
            (24, 79), kd_phone_label_patch(260, 37, "2:00 PM | Conclave", 21, "#081a25", "#9bdcff"),
            (41, 171), kd_phone_label_patch(300, 49, "Voting in Progress", 26, "#102b3a"),
        )
