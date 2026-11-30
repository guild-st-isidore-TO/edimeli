source_abbrevs = {
    "Liber antiphonarius, 1960": "L.Ant '60",
    "The Liber Usualis, 1961": "L.Usu '61",
    "Chants of the Church, 1956": "Ch.otC '56",
    "Graduale Romanum, 1908": "G.Rom '08",
    "Graduale Romanum, 1961": "G.Rom '61",
    "Graduale Romanum, 1974": "G.Rom '74",
    "Graduale simplex, 1975": "G.Smp '75",
    "Gregorian Missal, 1990": "Gr.Mis '90",
    "Liber cantualis, 1983": "L.Cant '83",
}

meta_prop_keywords = [
    "name",
    "office",
    "mode",
    "book",
    "transcriber",
    "publisher",
]

bracket_delim_blocks = [
    "header",
    "paper",
    "musiquetheme",
    "paroles",
    "score",
    "lyrics",
    "layout",
    "voice",
    "context",
]

dbl_ang_bracket_delim_blocks = ["staffgroup", "staff"]

script_features_declarations_map = {
    "\\version": "version",
    "\\midi{}": "midi",
    "\\header": "header",
    "\\paper": "paper",
    "\\key": "key",
}

script_features_variables_map = {
    "MusiqueTheme =": "musiquetheme",
    "Paroles =": "paroles",
}

script_features_score_map = {
    "\\score": "score",
    "  <<": "staffgroup",
    "\\new Staff <<": "staff",
    "\\new Voice": "voice",
    "\\new Lyrics": "lyrics",
    "\\layout": "layout",
    "\\context": "context",
    "\\transpose": "transpose",
}
