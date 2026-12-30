from lysmaling import vis_lys

kilde = "raa"
kontroll = False
i, j = 4, 3         # kolonne og rad i nettet
prove = "steg1"

# For egne målinger
filer = {"sveip1": "", "sveip2": "", "nett": "", "steg": ""}
null = None     # Lysfølgeren med nullbryter bruker et eget nullpar per fil, se kapitlet
forhold = None  # motorgrader per grad med fortegn
maal = None     # f.eks. [(0, 0), (5, 0)]

resultat = vis_lys(kilde, i, j, kontroll, prove, filer, null, forhold, maal)
