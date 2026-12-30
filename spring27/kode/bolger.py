from bolgemaling import vis_bolger

kilde = "raa"
kontroll = False
vis_modell = False
vis_knuter = False

# Fra videoen av pulsen
bilder_s = None
skala = None
lengde_m = None
utreise = []   # (bilde, sted, utslag)
retur = []

# Fra opptaket av stående bølger
knuter_px = []
knuteskala = None
telling = None  # (første bilde, siste bilde, bilder/s, veivrunder)
motorfil = ""
port = "A_deg"
veiv_per_runde = None
motortider = None  # (start_s, slutt_s)
bekreftet = False

resultat = vis_bolger(kilde, kontroll, vis_modell, vis_knuter, bilder_s, skala,
                      lengde_m, utreise, retur, knuter_px, knuteskala, telling,
                      motorfil, port, veiv_per_runde, motortider, bekreftet)
