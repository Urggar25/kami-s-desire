# Introduction narrative — Les Sept Questions de Kami.

label seven_questions_kami_intro:

    stop music fadeout 0.5
    play sound sfx_gresillement
    pause 0.35

    voix "Diffusion centrale active."

    play music "music/bgm_system_override.mp3" fadein 0.6
    kami taquin "[sq_intro_line(0)]" id seven_questions_kami_intro_54437ede (diffusion="noir_hud")
    kami "[sq_intro_line(1)]"
    kami "[sq_intro_line(2)]"

    kami professeur "[sq_intro_line(3)]" id seven_questions_kami_intro_f5c23103

    kami colere "[sq_intro_line(4)]" id seven_questions_kami_intro_6e37671f

    kami professeur "[sq_intro_line(5)]" id seven_questions_kami_intro_4e6f3680

    kami triste "[sq_intro_line(6)]" id seven_questions_kami_intro_a7732f35

    kami einstein "[sq_intro_line(7)]" id seven_questions_kami_intro_53059453
    kami "[sq_intro_line(8)]"

    kami fier "[sq_intro_line(9)]" id seven_questions_kami_intro_f2689c18

    kami desespoir "[sq_intro_line(10)]" id seven_questions_kami_intro_dfdd88ff

    kami champagne "[sq_intro_line(11)]" id seven_questions_kami_intro_f474ac3a

    kami fier "[sq_intro_line(12)]" id seven_questions_kami_intro_89cded21

    kami colere "[sq_intro_line(13)]" id seven_questions_kami_intro_5a8f01dd

    kami zen "[sq_intro_line(14)]" id seven_questions_kami_intro_96234e17

    pause 0.4
    hide screen kami_broadcast_ui
    stop music fadeout 0.8
    scene black with fade

    $ sq_complete_intro()
    return

