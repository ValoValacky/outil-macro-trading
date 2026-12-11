# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("A", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("AB", r"C:\Windows\Fonts\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("AI", r"C:\Windows\Fonts\ariali.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("A", 0, 0, "A"); addMapping("A", 1, 0, "AB"); addMapping("A", 0, 1, "AI"); addMapping("A", 1, 1, "AB")

BLEU = colors.HexColor("#1F3B5C"); GRIS = colors.HexColor("#EEF1F4"); VERT = colors.HexColor("#E3F4E8")
ORANGE = colors.HexColor("#FFF1DC"); ROUGE = colors.HexColor("#FBE3E1"); CODE = colors.HexColor("#F2F2F2")

H1 = ParagraphStyle("h1", fontName="AB", fontSize=20, leading=24, textColor=BLEU, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="AB", fontSize=14, leading=18, textColor=BLEU, spaceBefore=12, spaceAfter=6)
H3 = ParagraphStyle("h3", fontName="AB", fontSize=11.5, leading=15, textColor=BLEU, spaceBefore=8, spaceAfter=4)
P = ParagraphStyle("p", fontName="A", fontSize=10.5, leading=14.5, spaceAfter=5)
PS = ParagraphStyle("ps", parent=P, fontSize=9, leading=12)
C = ParagraphStyle("c", fontName="Courier", fontSize=9, leading=12, textColor=colors.black)
TC = ParagraphStyle("tc", fontName="A", fontSize=8.8, leading=11)
TCB = ParagraphStyle("tcb", parent=TC, fontName="AB")


def box(texte, fond, titre=None):
    cont = []
    if titre:
        cont.append(Paragraph(f"<b>{titre}</b>", P))
    for t in (texte if isinstance(texte, list) else [texte]):
        cont.append(Paragraph(t, P))
    tb = Table([[cont]], colWidths=[170 * mm])
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fond), ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#C8CED6")),
                            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                            ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return KeepTogether([tb, Spacer(1, 6)])


def code(lignes):
    cont = [Paragraph(l.replace(" ", "&nbsp;"), C) for l in lignes]
    tb = Table([[cont]], colWidths=[170 * mm])
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CODE), ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#BBBBBB")),
                            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return KeepTogether([tb, Spacer(1, 6)])


def table(rows, widths, hl=None):
    data = [[Paragraph(str(c), TCB if i == 0 else TC) for c in r] for i, r in enumerate(rows)]
    tb = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), GRIS), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C8CED6")),
          ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    for r in (hl or []):
        st.append(("BACKGROUND", (0, r), (-1, r), ORANGE))
    tb.setStyle(TableStyle(st))
    return KeepTogether([tb, Spacer(1, 7)])


def pied(c, d):
    c.saveState(); c.setFont("A", 8); c.setFillColor(colors.grey)
    c.drawString(20 * mm, 10 * mm, "Guide reaction_annonce.py · 11/12/2026 · carte de lecture, pas un signal")
    c.drawRightString(190 * mm, 10 * mm, f"page {d.page}")
    c.restoreState()


s = []
s += [Paragraph("Guide : mesurer la réaction des devises à une annonce", H1),
      Paragraph("Outil <b>reaction_annonce.py</b> · Fed, NFP, CPI et autres annonces · à relire tranquillement", P),
      Spacer(1, 4)]
s.append(box(["L'outil répond à une seule question : <b>pendant une annonce, quelle devise a le plus réagi face au dollar ?</b>",
              "Et il en déduit pourquoi une paire sans dollar (comme CAD/JPY) a monté ou baissé, alors que l'annonce ne parlait ni du Canada ni du Japon."],
             VERT, "En une phrase"))

s.append(Paragraph("1. Les trois idées à comprendre", H2))
s.append(Paragraph("Idée 1 : on compare en %, jamais en pips", H3))
s.append(Paragraph("USD/JPY vaut environ 161 et USD/CAD environ 1,43. Un pip ne veut pas dire la même chose sur les deux. "
                   "Le % remet tout à la même échelle : « +0,50 % », c'est la même force de mouvement quelle que soit la paire.", P))
s.append(Paragraph("Calcul : variation = (prix d'arrivée − prix de départ) ÷ prix de départ × 100.", P))
s.append(Paragraph("<i>Exemple réel (CPI du 10/12) : USD/CAD passe de 1,43027 à 1,44013. (1,44013 − 1,43027) ÷ 1,43027 × 100 = <b>+0,69 %</b>.</i>", P))

s.append(Paragraph("Idée 2 : « le dollar contre… » change de signe selon la paire", H3))
s.append(Paragraph("Dans <b>USD</b>/JPY, le dollar est devant : si la paire monte, le dollar monte. "
                   "Dans EUR/<b>USD</b>, le dollar est derrière : si la paire <b>baisse</b>, c'est le dollar qui <b>monte</b>. "
                   "L'outil fait la conversion pour toi dans la colonne « Le dollar contre… » : tout est lu dans le même sens.", P))
s.append(table([["Paire", "Elle bouge de", "Le dollar contre la devise", "Pourquoi"],
                ["USD/JPY", "+0,31 %", "+0,31 % contre le yen", "dollar devant : même signe"],
                ["EUR/USD", "−0,68 %", "+0,68 % contre l'euro", "dollar derrière : signe inversé"],
                ["XAU/USD (or)", "−1,09 %", "+1,09 % contre l'or", "dollar derrière : signe inversé"]],
               [30, 28, 52, 60]))
s.append(Paragraph("Chiffres réels du CPI américain du jeudi 10/12.", PS))

s.append(Paragraph("Idée 3 : la formule des paires sans dollar", H3))
s.append(box(["<b>Variation de A/B ≈ (dollar contre B) − (dollar contre A)</b>",
              "Pour CAD/JPY : variation ≈ (dollar contre le yen) − (dollar contre le CAD) = variation d'USD/JPY − variation d'USD/CAD.",
              "Règle simple : <b>la devise qui a le plus reculé face au dollar est la plus faible</b>. "
              "Si c'est la 2e devise de la paire (le yen dans CAD/JPY), la paire monte. Si c'est la 1re (le CAD), la paire baisse."],
             ORANGE, "À retenir"))

s.append(Paragraph("Pourquoi la 2e devise passe en premier dans la soustraction ?", H3))
s.append(Paragraph("<b>a) D'où vient le prix de CAD/JPY.</b> CAD/JPY = combien de yens pour 1 dollar canadien. "
                   "Le courtier le calcule avec les deux paires en dollar : <b>CAD/JPY = USD/JPY ÷ USD/CAD</b>.", P))
s.append(table([["Moment (CPI du 10/12)", "USD/JPY", "USD/CAD", "Division", "CAD/JPY"],
                ["Avant le chiffre", "161,209", "1,43027", "161,209 ÷ 1,43027", "112,71"],
                ["Après (3 h plus tard)", "161,711", "1,44013", "161,711 ÷ 1,44013", "112,29 (−0,37 %)"]],
               [38, 24, 24, 44, 40]))
s.append(Paragraph("<b>b) Ce que fait une division.</b> Si le chiffre du HAUT (USD/JPY) monte, le résultat monte : il compte avec un <b>+</b>. "
                   "Si le chiffre du BAS (USD/CAD) monte, le résultat baisse : il compte avec un <b>−</b>. "
                   "D'où : variation de CAD/JPY ≈ <b>+</b> (dollar contre le yen) <b>−</b> (dollar contre le CAD) = +0,31 − 0,69 = −0,38 % "
                   "(la division exacte donne −0,37 %).", P))
s.append(Paragraph("<b>c) En mots simples.</b> « Dollar contre le yen = +0,31 % » mesure la FAIBLESSE du yen ; « dollar contre le CAD = +0,69 % » "
                   "mesure la faiblesse du CAD. Un yen faible fait MONTER CAD/JPY (il faut plus de yens pour 1 CAD) : il compte avec un +. "
                   "Un CAD faible fait BAISSER CAD/JPY (1 CAD vaut moins de yens) : il compte avec un −.", P))
s.append(box(["<b>Pour une paire A/B : on part de la 2e devise (B), et on enlève la 1re (A).</b>",
              "Variation de A/B ≈ (dollar contre B) − (dollar contre A)",
              "• CAD/JPY : (dollar contre le yen) − (dollar contre le CAD)",
              "• AUD/CAD : (dollar contre le CAD) − (dollar contre l'AUD)",
              "Phrase pour s'en souvenir : <b>« si la 2e devise s'affaiblit, la paire monte. »</b>"],
             VERT, "La règle"))
s.append(box("<b>Et si on inverse l'ordre ?</b> On obtient le même chiffre avec le signe inverse : 0,69 − 0,31 = +0,38 %. "
             "Ce n'est pas faux, mais c'est le mouvement de la paire INVERSÉE, JPY/CAD (combien de CAD pour 1 yen), qui n'existe pas dans MT5. "
             "Avec ta position sur CAD/JPY, tu croirais qu'elle a monté alors qu'elle a baissé.", ROUGE))
s.append(PageBreak())
s.append(Paragraph("2. Lancer l'outil", H2))
s.append(Paragraph("Étape 1 : ouvre un terminal (PowerShell) et va dans le dossier de l'outil :", P))
s.append(code(['cd "C:\\Users\\Tina\\Desktop\\VENTE CHAINE YOU TUBE AUTOMATIQUE AVEC CLAUDE CODE\\',
               '    Outil Macro Trading Dashboard\\journal\\_outils"']))
s.append(Paragraph("(sur une seule ligne dans le terminal). Étape 2 : lance la mesure avec l'heure de l'annonce, <b>en heure de Paris</b> :", P))
s.append(code(['python -u reaction_annonce.py --heure "2026-12-11 20:00" --tf H1 --apres 2']))
s.append(table([["Réglage", "Ce qu'il veut dire", "Quoi mettre"],
                ["--heure", "heure de l'annonce, heure de PARIS (l'outil ajoute 1 h pour le serveur MT5)", '"AAAA-MM-JJ HH:MM", ex. "2026-12-10 14:30"'],
                ["--tf", "taille des bougies", "H1 pour une annonce (conseillé) ; M15 très précis ; H4 = vue d'une demi-journée"],
                ["--apres", "combien de bougies après l'annonce on mesure", "2 ou 3 en H1 (= 2 à 3 heures) ; 1 en H4"],
                ["--croisees", "paires sans dollar à expliquer", "ex. CADJPY AUDCAD (sinon une liste par défaut)"]],
               [22, 75, 73]))
s.append(Paragraph("Si l'annonce est trop récente et que la dernière bougie n'est pas finie, l'outil prend le prix actuel et écrit "
                   "« EN COURS (prix actuel) ». Relance-le plus tard pour avoir le chiffre définitif.", P))

s.append(Paragraph("3. Exemple 1 : le CPI américain du jeudi 10/12 (14h30 Paris), en H1", H2))
s.append(code(['python -u reaction_annonce.py --heure "2026-12-10 14:30" --tf H1 --apres 3 --croisees CADJPY AUDCAD']))
s.append(Paragraph("Période mesurée : de 14h00 à 17h00 Paris (15h00 à 18h00 serveur). Départ = clôture de la bougie de 13h-14h Paris, "
                   "juste avant le chiffre ; arrivée = clôture de la 3e bougie, à 17h00 Paris.", P))
s.append(table([["Paire", "Départ", "Arrivée", "Variation", "Le dollar contre..."],
                ["EURUSD", "1,08553", "1,07812", "−0,68 %", "euro : +0,68 %"],
                ["GBPUSD", "1,30109", "1,29314", "−0,61 %", "livre : +0,61 %"],
                ["AUDUSD", "0,65827", "0,65299", "−0,80 %", "dollar australien : +0,80 %"],
                ["NZDUSD", "0,54089", "0,53702", "−0,72 %", "dollar néo-zélandais : +0,72 %"],
                ["USDJPY", "161,209", "161,711", "+0,31 %", "yen : +0,31 %"],
                ["USDCAD", "1,43027", "1,44013", "+0,69 %", "dollar canadien : +0,69 %"],
                ["USDCHF", "0,85896", "0,86427", "+0,62 %", "franc suisse : +0,62 %"],
                ["XAUUSD", "3 776,39", "3 735,38", "−1,09 %", "or : +1,09 %"]],
               [26, 30, 30, 26, 58], hl=[5, 6]))
s.append(Paragraph("Comment le lire, ligne par ligne", H3))
s.append(Paragraph("<b>a) Le dollar a-t-il monté ?</b> Oui, contre toutes les devises : +0,63 % en moyenne. Le CPI a renforcé le dollar.", P))
s.append(Paragraph("<b>b) Qui a le mieux résisté ?</b> Le yen : le dollar n'a pris que +0,31 % contre lui. "
                   "<b>Qui a le plus reculé ?</b> Le dollar australien : +0,80 %.", P))
s.append(Paragraph("<b>c) Et CAD/JPY ?</b> On applique la formule : (dollar contre le yen) − (dollar contre le CAD) = "
                   "+0,31 − 0,69 = <b>−0,38 %</b>. Le vrai mouvement de CAD/JPY dans MT5 : <b>−0,37 %</b>. La formule tombe juste.", P))
s.append(Paragraph("<b>d) En mots simples :</b> le dollar a monté contre tout le monde, mais beaucoup plus contre le CAD (+0,69 %) que contre le yen (+0,31 %). "
                   "Le CAD a donc été plus faible que le yen, et CAD/JPY a baissé d'environ 42 pips (0,37 % de 112,6).", P))
s.append(box("Lien avec ta position : tu étais acheteuse de CAD/JPY. C'est ce CPI, par le dollar canadien plus faible que le yen, "
             "qui a fait reculer ta position jeudi après-midi. Rien à voir avec le Canada ou le Japon eux-mêmes : tout est passé par le dollar.",
             VERT))

s.append(Paragraph("4. Exemple 2 : le même CPI, mesuré en H4 (le piège)", H2))
s.append(code(['python -u reaction_annonce.py --heure "2026-12-10 14:30" --croisees CADJPY']))
s.append(table([["Mesure", "Période réellement mesurée (Paris)", "Après le chiffre", "CAD/JPY"],
                ["H4, 1 bougie", "11h00 → 15h00", "30 minutes seulement", "+0,06 %"],
                ["H1, 3 bougies", "14h00 → 17h00", "2 h 30", "−0,37 %"]],
               [30, 60, 40, 40]))
s.append(Paragraph("En H4, la bougie qui contient le CPI va de 11h00 à 15h00 Paris : elle contient 3 h 30 <b>avant</b> le chiffre et seulement 30 minutes <b>après</b>. "
                   "Résultat : le H4 dit « CAD/JPY monte un peu », alors que la vraie réaction au CPI a fait baisser CAD/JPY. Les deux mesures sont justes, mais elles ne regardent pas la même chose.", P))
s.append(box("Pour une annonce, utilise <b>--tf H1</b> (ou M15). Le H4 sert seulement à voir ce qui s'est passé sur une demi-journée.", ROUGE, "À retenir"))

s.append(Paragraph("5. Exemple 3 : la Fed du mercredi 09/12 (20h00 Paris), en H1", H2))
s.append(code(['python -u reaction_annonce.py --heure "2026-12-09 20:00" --tf H1 --apres 2 --croisees CADJPY EURJPY']))
s.append(Paragraph("Période mesurée : 20h00 → 22h00 Paris (21h00 → 23h00 serveur).", P))
s.append(table([["Paire", "Départ", "Arrivée", "Variation", "Haut – bas pendant", "Le dollar contre..."],
                ["EURUSD", "1,08711", "1,08903", "+0,18 %", "1,08137 – 1,08940", "euro : −0,18 %"],
                ["USDJPY", "161,224", "161,113", "−0,07 %", "160,945 – 161,676", "yen : −0,07 %"],
                ["USDCAD", "1,42931", "1,42938", "+0,00 %", "1,42901 – 1,43544", "dollar canadien : 0,00 %"],
                ["XAUUSD", "3 784,33", "3 850,22", "+1,74 %", "3 717,63 – 3 852,29", "or : −1,74 %"]],
               [22, 24, 24, 22, 40, 38], hl=[4]))
s.append(Paragraph("<b>a) Le résultat final :</b> le dollar a un peu baissé (−0,10 % en moyenne), et l'or a fini en hausse de +1,74 %. "
                   "CAD/JPY : (−0,07) − (0,00) = −0,07 % calculé, −0,03 % réel : presque rien. La Fed n'a presque pas touché CAD/JPY.", P))
s.append(Paragraph("<b>b) La colonne « Haut – bas pendant » raconte autre chose.</b> L'or est d'abord tombé jusqu'à 3 717,63, "
                   "soit 67 $ sous son prix de départ, puis il est remonté jusqu'à 3 852,29. "
                   "Même chose pour l'euro : plus bas à 1,08137 (57 pips sous le départ), puis fin en hausse.", P))
s.append(box(["Le chiffre final cache les allers-retours. Pendant l'heure qui suit une annonce, le prix peut partir d'un côté puis de l'autre. "
              "C'est exactement ce qui s'est passé avec ta vente d'or ce soir-là : fermée à 3 821,64 pendant la remontée, "
              "alors qu'au plus bas (3 717,63), avec une entrée à 3 715,1, elle était presque à zéro.",
              "C'est la raison de notre règle du 10/12 : <b>jamais de fermeture dans l'heure qui suit une annonce, sauf SL touché</b>."],
             ORANGE, "La leçon de cet exemple"))

s.append(Paragraph("6. Exercice à la main (chiffres inventés)", H2))
s.append(Paragraph("<i>Ces chiffres sont inventés pour t'entraîner, ils ne viennent pas de MT5.</i> Après un NFP :", P))
s.append(table([["Paire", "Départ", "Arrivée"],
                ["USDJPY", "160,00", "160,80"],
                ["USDCAD", "1,4200", "1,4214"],
                ["AUDUSD", "0,6500", "0,6461"]],
               [40, 40, 40]))
s.append(Paragraph("<b>Questions :</b> (1) Le dollar a-t-il monté ? (2) Laquelle des trois devises a le plus reculé ? "
                   "(3) CAD/JPY a-t-il monté ou baissé, et de combien environ ? (4) Et AUD/CAD ?", P))
s.append(box(["(1) USD/JPY : (160,80 − 160,00) ÷ 160,00 × 100 = +0,50 %. USD/CAD : (1,4214 − 1,4200) ÷ 1,4200 × 100 = +0,10 %. "
              "AUD/USD : (0,6461 − 0,6500) ÷ 0,6500 × 100 = −0,60 %, donc dollar contre l'AUD = +0,60 %. Oui, le dollar a monté contre les trois.",
              "(2) Le dollar australien : le dollar a pris +0,60 % contre lui, plus que contre le yen (+0,50 %) et le CAD (+0,10 %).",
              "(3) CAD/JPY ≈ (dollar contre le yen) − (dollar contre le CAD) = 0,50 − 0,10 = <b>+0,40 %</b> : CAD/JPY monte, car le yen a plus reculé que le CAD.",
              "(4) AUD/CAD ≈ (dollar contre le CAD) − (dollar contre l'AUD) = 0,10 − 0,60 = <b>−0,50 %</b> : AUD/CAD baisse, car l'AUD a plus reculé que le CAD."],
             VERT, "Solutions"))

s.append(PageBreak())
s.append(Paragraph("7. Ce que l'outil ne fait pas", H2))
for t in ["<b>Il ne prédit rien.</b> Il explique ce qui s'est passé. La réaction à une annonce ne dit pas ce que le prix fera le lendemain (aucun avantage testé).",
          "<b>Il ne donne pas d'ordre à poser.</b> Il ne change jamais un plan à lui seul.",
          "<b>Il ne voit pas les allers-retours dans le résultat final</b> : regarde toujours la colonne « Haut – bas pendant ».",
          "<b>La formule des paires croisées est une approximation.</b> Elle tombe juste à 0,01-0,05 % près (on l'a vu : −0,38 contre −0,37 ; −0,07 contre −0,03). "
          "Le petit écart vient des écarts de prix (spread) entre les paires.",
          "<b>Une annonce sur une autre devise</b> (BCE, BoC, BoJ...) se lit aussi : la devise concernée sera celle qui bouge le plus dans le classement, "
          "car tout est mesuré face au dollar."]:
    s.append(Paragraph("• " + t, P))

s.append(Paragraph("8. Fiche mémo (à garder à côté de MT5)", H2))
s.append(table([["Étape", "Ce que je fais"],
                ["1", "Je note l'heure de l'annonce en heure de PARIS."],
                ["2", 'Je lance : python -u reaction_annonce.py --heure "AAAA-MM-JJ HH:MM" --tf H1 --apres 2'],
                ["3", "Je lis « Dollar en moyenne » : le dollar a-t-il monté ou baissé ?"],
                ["4", "Je lis le classement : quelle devise a le mieux résisté, laquelle a le plus reculé ?"],
                ["5", "Pour ma paire sans dollar : la devise qui a le plus reculé est la plus faible. 2e devise plus faible = la paire monte ; 1re devise plus faible = la paire baisse."],
                ["6", "Je regarde « Haut – bas pendant » : y a-t-il eu un aller-retour violent ?"],
                ["7", "Je ne ferme rien dans l'heure qui suit l'annonce (sauf SL touché). Je relis à froid."]],
               [15, 155]))
s.append(box("Repère horaire : serveur MT5 = Paris + 1 h, en hiver comme en été. Exemple : un CPI à 14h30 Paris = 15h30 serveur.", GRIS))

doc = SimpleDocTemplate(r"C:\Users\Tina\Desktop\VENTE CHAINE YOU TUBE AUTOMATIQUE AVEC CLAUDE CODE\Outil Macro Trading Dashboard\guides\Guide_Reaction_Annonces.pdf",
                        pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                        title="Guide reaction_annonce.py", author="Assistant trading")
doc.build(s, onFirstPage=pied, onLaterPages=pied)
print("ok")
