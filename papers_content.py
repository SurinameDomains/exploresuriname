"""Content for papers_pages.py (Official Documents in Suriname), 6 languages, hand-written.

Facts checked 3 Dec 2026. Sources per page are in "sources". Fees: burgerzaken.gov.sr/leges (DBZ fees as set by
SB 2026 no. 93 of 9 Sep 2026; passport and ID-card fees as listed there), gov.sr PSA page (modified 4 Feb 2026).
Conventions: nl uses "u", es "usted", fr "vous" (no-break spaces added by papers_pages._nb), pt "você" (Brazilian).
Keep Dutch office/document names (Bureau voor Burgerzaken, uittreksel, familieboek): offices and banks use them.
No em dashes. "&" must be written as &amp; (this is HTML).
"""

CHECKED = {"iso": "2026-12-03"}


def X(url, label=None):
    """External link."""
    return f'<a href="{url}" target="_blank" rel="noopener">{label or url.replace("https://", "")}</a>'


def I(href, label):
    """Internal link (relative, so it stays inside the language folder)."""
    return f'<a href="{href}">{label}</a>'


BZ = "https://burgerzaken.gov.sr"
IDCHK = X(BZ + "/apps/idkaart", "burgerzaken.gov.sr/apps/idkaart")
DIGID = X("https://digitale-id.gov.sr/", "digitale-id.gov.sr")
RB = X("https://rijbewijzen.gov.sr/", "rijbewijzen.gov.sr")
PSA = X("https://psa.gov.sr/", "psa.gov.sr")
TRANSL = BZ + "/storage/pdf/actualiteiten/BEEDIGDE_TOLKVERTALERS.pdf"

U = {
    "back_hub": {"en": "← All official documents", "nl": "← Alle officiële documenten",
                 "es": "← Todos los documentos oficiales", "zh": "← 全部官方证件",
                 "fr": "← Tous les documents officiels", "pt": "← Todos os documentos oficiais"},
    "back_home": {"en": "← Back to Home", "nl": "← Terug naar home", "es": "← Volver al inicio",
                  "zh": "← 返回首页", "fr": "← Retour à l'accueil", "pt": "← Voltar ao início"},
    "kicker_doc": {"en": "Official documents", "nl": "Officiële documenten", "es": "Documentos oficiales",
                   "zh": "官方证件", "fr": "Documents officiels", "pt": "Documentos oficiais"},
    "kicker_hub": {"en": "Living in Suriname", "nl": "Wonen in Suriname", "es": "Vivir en Surinam",
                   "zh": "在苏里南生活", "fr": "Vivre au Suriname", "pt": "Morar no Suriname"},
    "hub_name": {"en": "Official documents", "nl": "Officiële documenten", "es": "Documentos oficiales",
                 "zh": "官方证件", "fr": "Documents officiels", "pt": "Documentos oficiais"},
    "home": {"en": "Home", "nl": "Home", "es": "Inicio", "zh": "首页", "fr": "Accueil", "pt": "Início"},
    "faq": {"en": "Questions", "nl": "Vragen", "es": "Preguntas", "zh": "常见问题", "fr": "Questions",
            "pt": "Perguntas"},
    "src": {"en": "Sources:", "nl": "Bronnen:", "es": "Fuentes:", "zh": "来源：", "fr": "Sources :",
            "pt": "Fontes:"},
    "checked": {"en": "Checked on 3 December 2026.", "nl": "Gecontroleerd op 3 december 2026.",
                "es": "Comprobado el 3 de diciembre de 2026.", "zh": "核实日期：2026年12月3日。",
                "fr": "Vérifié le 3 décembre 2026.", "pt": "Verificado em 3 de dezembro de 2026."},
    "wrong": {"en": "Rules and fees change. Spotted something out of date? {contact}.",
              "nl": "Regels en tarieven veranderen. Ziet u iets dat niet meer klopt? {contact}.",
              "es": "Las reglas y tarifas cambian. ¿Ve algo desactualizado? {contact}.",
              "zh": "规定和费用会变动。发现过时信息？{contact}。",
              "fr": "Les règles et les tarifs changent. Vous voyez une information dépassée ? {contact}.",
              "pt": "Regras e taxas mudam. Viu algo desatualizado? {contact}."},
    "contact": {"en": "Let us know", "nl": "Laat het ons weten", "es": "Avísenos", "zh": "请告诉我们",
                "fr": "Dites-le-nous", "pt": "Avise-nos"},
    "other": {"en": "Other documents", "nl": "Andere documenten", "es": "Otros documentos", "zh": "其他证件",
              "fr": "Autres documents", "pt": "Outros documentos"},
    "hq": {"en": "Head office", "nl": "Hoofdkantoor", "es": "Sede central", "zh": "总部", "fr": "Siège",
           "pt": "Sede"},
}

# Bureaus voor Burgerzaken in Paramaribo (burgerzaken.gov.sr/bureaus/paramaribo, 3 Dec 2026)
OFFICES = [
    {"name": "BvB Paramaribo-Flora", "addr": "Mr. J. Lachmonstraat 170", "tel": ["490310"], "hq": True},
    {"name": "BvB Paramaribo-Centrum", "addr": "Dr. Sophie Redmondstraat 96", "tel": ["472959", "474883"]},
    {"name": "BvB Paramaribo-Combé", "addr": "Van Sommelsdijckstraat 2", "tel": ["470886", "473727"]},
    {"name": "BvB Paramaribo-Kwatta", "addr": "Kwattaweg 515", "tel": ["443184", "443185"]},
    {"name": "BvB Paramaribo-Latour", "addr": "Tamanoeastraat 12", "tel": ["482990", "482127"]},
    {"name": "BvB Paramaribo-Santodorp", "addr": "Nieuw Weergevondenweg 349", "tel": ["483221"]},
]

SRC_BZ = [("burgerzaken.gov.sr", BZ + "/"), ("Leges (fees)", BZ + "/leges")]

# ═════════════════════════════════════════════════════════════════════════════
# PASSPORT
# ═════════════════════════════════════════════════════════════════════════════
PASSPORT = {
    "key": "passport", "file": "suriname-passport.html", "icon": "passport",
    "kw": "passport paspoort e-paspoort epaspoort pasport aanvragen verlengen vernieuwen kosten prijs wachttijd "
          "spoed noodpaspoort laissez-passer kinderpaspoort burgerzaken cbb reisdocument pasaporte passeport",
    "sources": SRC_BZ + [("Paspoorten", BZ + "/paspoorten"),
                         ("SB 2025 no. 40", "https://www.sris.sr/wp-content/uploads/2025/04/S.B.-2025-no.-40-Resolutie-houdende-vaststelling-datum-van-inwerkingtreding-van-de-Wet-Reisdocumenten-S.B.-2022-no.-54.pdf")],
    "t": {
        "en": {
            "short_name": "Passport",
            "title": "Surinamese Passport: How to Apply, Cost and Waiting Time",
            "desc": "Apply for a Surinamese e-passport: what to bring, the SRD 2,100 fee, rush service, the 30-day wait, children and lost or stolen passports.",
            "h1": "Surinamese Passport",
            "sub": "The biometric e-passport: what to bring, what it costs and how long it takes.",
            "card": "New e-passport, renewal, lost or damaged passports and children.",
            "meta": "SRD 2,100 · about 30 days",
            "llms": "how to apply for a Surinamese e-passport: documents, fees (SRD 2,100 adults), rush service, waiting time.",
            "short": "Apply in person at the Bureau voor Burgerzaken where you are registered. Bring your ID card plus "
                     "your birth certificate (first passport) or your old passport (renewal). An adult passport costs "
                     "<b>SRD 2,100</b> and takes <b>about 30 days</b>. Rush service doubles the fee.",
            "facts": [("Adults (18+)", "SRD 2,100"), ("Children (0 to 17)", "SRD 1,365"),
                      ("Waiting time", "About 30 days"), ("Valid for", "10 years (adults)")],
            "secs": [
                ("The e-passport", [
                    ("p", "Since 25 April 2025 Suriname issues a biometric e-passport with a chip. Older passports stay "
                          "valid until the date printed in them; you switch to the e-passport when you renew."),
                ]),
                ("What to bring", [
                    ("tbl", ["Situation", "Bring"], [
                        ["First passport", "ID card and birth certificate. Born abroad: the birth certificate with an "
                                           "apostille, plus a translation if it is not in Dutch."],
                        ["Renewal", "Your old passport and ID card."],
                        ["Lost or stolen", "A police report (aangifte) and your ID card."],
                        ["Damaged", "The damaged passport and your ID card."],
                        ["Child (0 to 17)", "Family book (familieboek) or birth certificate. From 16 also the child's "
                                            "ID card."],
                    ]),
                    ("note", "A passport photo is optional."),
                    ("h3", "Applying for a child"),
                    ("p", "For a child born to married parents, both parents come along. Otherwise the mother or the "
                          "legal representative comes. A guardian brings the guardianship papers. Children under 12 "
                          "give no fingerprints but must be there in person."),
                ]),
                ("Step by step", [
                    ("ol", [
                        "Go to the Bureau voor Burgerzaken where you are registered, with your documents. Living "
                        "abroad? Apply at a Surinamese embassy or consulate.",
                        "Pay at the counter with your bank card, or by bank transfer or deposit. For a transfer you "
                        "first need an ARN number from the office: the bank cannot process the payment without it.",
                        "Keep the receipt (kwitantie). It is also your pickup slip.",
                        "Wait for the text message: you get one when your passport is ready, or if there is a "
                        "problem with your application.",
                        "Collect it in person with the receipt, your old passport and a valid ID. Your fingerprints "
                        "are checked against the ones taken at the application.",
                    ]),
                ]),
                ("Fees", [
                    ("tbl", ["Passport", "Cost"], [
                        ["New or renewal, 18 and over", "SRD 2,100"],
                        ["New or renewal, 0 to 17", "SRD 1,365"],
                        ["Lost or stolen e-passport, 18 and over", "SRD 3,000 (incl. SRD 900 fine)"],
                        ["Lost or stolen e-passport, 0 to 17", "SRD 2,265 (incl. SRD 900 fine)"],
                        ["Damaged e-passport, 18 and over", "SRD 2,750 (incl. SRD 650 fine)"],
                        ["Damaged e-passport, 0 to 17", "SRD 2,015 (incl. SRD 650 fine)"],
                        ["Emergency passport (1 year, no chip)", "SRD 1,050"],
                        ["Second national passport (special cases)", "SRD 3,150"],
                        ["Rush service", "+100% of the passport fee"],
                    ], [1]),
                    ("note", "The fine for a lost or damaged passport goes up each time it happens again."),
                ]),
                ("Need it faster?", [
                    ("p", "Rush service is possible with proof of the reason: a death certificate, a letter from a "
                          "medical specialist, a statement from your sports club or school, or one from your employer. "
                          "It costs an extra 100%, so an adult pays SRD 4,200 in total. You pay the rush fee once your "
                          "documents are approved."),
                    ("p", "The rush fee can be waived if you must travel abroad for medical treatment (with a "
                          "specialist's statement), for one person travelling with that patient, and for relatives up "
                          "to the third degree of someone who has died."),
                ]),
                ("Good to know", [
                    ("ul", [
                        "Collect your passport in time. A passport that is not collected within one year of the notice "
                        "is destroyed, and you have to apply and pay again.",
                        "The emergency passport (noodpaspoort) is valid for one year and has no chip. It is meant for "
                        "people who must travel before their e-passport is ready.",
                        "Your ID card must be valid: you need it for every passport application. See "
                        + I("suriname-id-card.html", "ID card") + ".",
                        "Applying for a Dutch passport is a different procedure, at the Dutch embassy in Paramaribo.",
                    ]),
                ]),
            ],
            "faq": [
                ("How much does a Surinamese passport cost?",
                 "SRD 2,100 for adults and SRD 1,365 for children up to 17, as listed by Burgerzaken in December 2026. "
                 "Rush service doubles the fee."),
                ("How long does it take to get a passport?",
                 "About 30 days on average, counted from the day you apply. You get a text message when it is ready."),
                ("Can I apply for a Surinamese passport online?",
                 "No. You apply in person at the Bureau voor Burgerzaken where you are registered. Abroad, go to a "
                 "Surinamese embassy or consulate."),
                ("Is my old passport still valid?",
                 "Yes, until the expiry date printed in it. You get an e-passport when you renew."),
                ("What if my passport is lost or stolen?",
                 "Report it to the police first, then apply with the police report and your ID card. For an adult a "
                 "lost e-passport costs SRD 3,000, including a SRD 900 fine."),
            ],
        },
        "nl": {
            "short_name": "Paspoort",
            "title": "Paspoort aanvragen in Suriname: kosten, documenten, wachttijd",
            "desc": "Surinaams e-paspoort aanvragen: wat u meeneemt, SRD 2.100 leges, spoedaanvraag, 30 dagen wachttijd, kinderen en verlies of diefstal.",
            "h1": "Surinaams paspoort",
            "sub": "Het biometrische e-paspoort: wat u meeneemt, wat het kost en hoe lang het duurt.",
            "card": "Nieuw e-paspoort, verlenging, verloren of beschadigd paspoort en kinderen.",
            "meta": "SRD 2.100 · ongeveer 30 dagen",
            "short": "U vraagt het paspoort persoonlijk aan bij het Bureau voor Burgerzaken waar u ingeschreven staat. "
                     "Neem uw ID-kaart mee en uw geboorteakte (eerste paspoort) of uw oude paspoort (verlenging). Een "
                     "paspoort voor volwassenen kost <b>SRD 2.100</b> en duurt <b>ongeveer 30 dagen</b>. Met spoed "
                     "betaalt u het dubbele.",
            "facts": [("Volwassenen (18+)", "SRD 2.100"), ("Kinderen (0 t/m 17)", "SRD 1.365"),
                      ("Wachttijd", "Ongeveer 30 dagen"), ("Geldig", "10 jaar (volwassenen)")],
            "secs": [
                ("Het e-paspoort", [
                    ("p", "Sinds 25 april 2025 geeft Suriname een biometrisch e-paspoort met chip uit. Oudere "
                          "paspoorten blijven geldig tot de datum die erin staat; bij verlenging krijgt u het "
                          "e-paspoort."),
                ]),
                ("Wat u meeneemt", [
                    ("tbl", ["Situatie", "Meenemen"], [
                        ["Eerste paspoort", "ID-kaart en geboorteakte. In het buitenland geboren: de geboorteakte met "
                                            "apostille, plus een vertaling als die niet in het Nederlands is."],
                        ["Verlenging", "Uw oude paspoort en ID-kaart."],
                        ["Verloren of gestolen", "Een proces-verbaal of aangifte van de politie en uw ID-kaart."],
                        ["Beschadigd", "Het beschadigde paspoort en uw ID-kaart."],
                        ["Kind (0 t/m 17)", "Familieboek of geboorteakte. Vanaf 16 jaar ook de ID-kaart van het kind."],
                    ]),
                    ("note", "Een pasfoto is niet verplicht."),
                    ("h3", "Aanvraag voor een kind"),
                    ("p", "Is het kind binnen het huwelijk geboren, dan komen beide ouders mee. Anders komt de moeder "
                          "of de wettelijke vertegenwoordiger. Een voogd neemt de voogdijpapieren mee. Kinderen onder "
                          "de 12 geven geen vingerafdrukken, maar moeten wel zelf aanwezig zijn."),
                ]),
                ("Stap voor stap", [
                    ("ol", [
                        "Ga met uw documenten naar het Bureau voor Burgerzaken waar u ingeschreven staat. Woont u in "
                        "het buitenland? Dan vraagt u aan bij een Surinaamse ambassade of consulaat.",
                        "Betaal aan het loket met uw bankpas, of via overmaking of storting. Voor een overmaking "
                        "haalt u eerst een ARN-nummer bij het kantoor: zonder dat nummer kan de bank de betaling niet "
                        "verwerken.",
                        "Bewaar de kwitantie. Die is ook uw afhaalbewijs.",
                        "Wacht op de sms: u krijgt er een als uw paspoort klaar is, of als er iets mis is met uw "
                        "aanvraag.",
                        "Haal het persoonlijk af met de kwitantie, uw oude paspoort en een geldig identiteitsbewijs. "
                        "Uw vingerafdrukken worden vergeleken met die van de aanvraag.",
                    ]),
                ]),
                ("Kosten", [
                    ("tbl", ["Paspoort", "Kosten"], [
                        ["Nieuw of verlenging, 18 jaar en ouder", "SRD 2.100"],
                        ["Nieuw of verlenging, 0 t/m 17 jaar", "SRD 1.365"],
                        ["Verloren of gestolen e-paspoort, 18+", "SRD 3.000 (incl. SRD 900 boete)"],
                        ["Verloren of gestolen e-paspoort, 0 t/m 17", "SRD 2.265 (incl. SRD 900 boete)"],
                        ["Beschadigd e-paspoort, 18+", "SRD 2.750 (incl. SRD 650 boete)"],
                        ["Beschadigd e-paspoort, 0 t/m 17", "SRD 2.015 (incl. SRD 650 boete)"],
                        ["Noodpaspoort (1 jaar, zonder chip)", "SRD 1.050"],
                        ["Tweede nationaal paspoort (bijzondere gevallen)", "SRD 3.150"],
                        ["Spoedaanvraag", "+100% van de paspoortkosten"],
                    ], [1]),
                    ("note", "De boete voor verlies of beschadiging wordt hoger bij elke volgende keer."),
                ]),
                ("Sneller nodig?", [
                    ("p", "Een spoedaanvraag kan met bewijs van de reden: een overlijdensakte, een verklaring van een "
                          "medisch specialist, een verklaring van uw sportclub of school, of van uw werkgever. Het "
                          "kost 100% extra, dus een volwassene betaalt in totaal SRD 4.200. U betaalt de spoedkosten "
                          "nadat uw documenten zijn goedgekeurd."),
                    ("p", "Vrijstelling van de spoedkosten is mogelijk als u voor medische behandeling naar het "
                          "buitenland moet (met verklaring van een specialist), voor één begeleider van die patiënt, en "
                          "voor familie tot en met de derde graad van iemand die is overleden."),
                ]),
                ("Goed om te weten", [
                    ("ul", [
                        "Haal uw paspoort op tijd af. Een paspoort dat niet binnen één jaar na de kennisgeving is "
                        "afgehaald, wordt vernietigd en dan moet u opnieuw aanvragen en betalen.",
                        "Het noodpaspoort is één jaar geldig en heeft geen chip. Het is bedoeld voor wie moet reizen "
                        "voordat het e-paspoort klaar is.",
                        "Uw ID-kaart moet geldig zijn: u hebt die bij elke paspoortaanvraag nodig. Zie "
                        + I("suriname-id-card.html", "ID-kaart") + ".",
                        "Een Nederlands paspoort aanvragen is een andere procedure, bij de Nederlandse ambassade in "
                        "Paramaribo.",
                    ]),
                ]),
            ],
            "faq": [
                ("Wat kost een Surinaams paspoort?",
                 "SRD 2.100 voor volwassenen en SRD 1.365 voor kinderen tot en met 17 jaar, volgens Burgerzaken in "
                 "december 2026. Met spoed betaalt u het dubbele."),
                ("Hoe lang duurt het om een paspoort te krijgen?",
                 "Gemiddeld ongeveer 30 dagen vanaf de dag van aanvraag. U krijgt een sms als het klaar is."),
                ("Kan ik een Surinaams paspoort online aanvragen?",
                 "Nee. U vraagt persoonlijk aan bij het Bureau voor Burgerzaken waar u ingeschreven staat. In het "
                 "buitenland gaat u naar een Surinaamse ambassade of consulaat."),
                ("Is mijn oude paspoort nog geldig?",
                 "Ja, tot de vervaldatum die erin staat. Bij verlenging krijgt u een e-paspoort."),
                ("Wat doe ik als mijn paspoort verloren of gestolen is?",
                 "Doe eerst aangifte bij de politie en vraag daarna aan met het proces-verbaal en uw ID-kaart. Voor "
                 "een volwassene kost een verloren e-paspoort SRD 3.000, inclusief SRD 900 boete."),
            ],
        },
        "es": {
            "short_name": "Pasaporte",
            "title": "Pasaporte de Surinam: cómo solicitarlo, costo y plazo",
            "desc": "Cómo solicitar el e-pasaporte de Surinam: qué llevar, la tasa de SRD 2.100, trámite urgente, plazo de 30 días, niños y pérdida o robo.",
            "h1": "Pasaporte de Surinam",
            "sub": "El e-pasaporte biométrico: qué llevar, cuánto cuesta y cuánto tarda.",
            "card": "E-pasaporte nuevo, renovación, pasaporte perdido o dañado y niños.",
            "meta": "SRD 2.100 · unos 30 días",
            "short": "Se solicita en persona en el Bureau voor Burgerzaken donde usted está inscrito. Lleve su cédula "
                     "de identidad y su acta de nacimiento (primer pasaporte) o su pasaporte anterior (renovación). "
                     "El pasaporte de adulto cuesta <b>SRD 2.100</b> y tarda <b>unos 30 días</b>. El trámite urgente "
                     "cuesta el doble.",
            "facts": [("Adultos (18+)", "SRD 2.100"), ("Niños (0 a 17)", "SRD 1.365"),
                      ("Plazo", "Unos 30 días"), ("Validez", "10 años (adultos)")],
            "secs": [
                ("El e-pasaporte", [
                    ("p", "Desde el 25 de abril de 2025 Surinam emite un e-pasaporte biométrico con chip. Los pasaportes "
                          "anteriores siguen válidos hasta la fecha impresa; al renovar recibe el e-pasaporte."),
                ]),
                ("Qué llevar", [
                    ("tbl", ["Situación", "Llevar"], [
                        ["Primer pasaporte", "Cédula de identidad y acta de nacimiento. Nacidos en el extranjero: el acta "
                                             "con apostilla, más una traducción si no está en neerlandés."],
                        ["Renovación", "Su pasaporte anterior y su cédula."],
                        ["Perdido o robado", "La denuncia policial (aangifte) y su cédula."],
                        ["Dañado", "El pasaporte dañado y su cédula."],
                        ["Niño (0 a 17)", "Libro de familia (familieboek) o acta de nacimiento. Desde los 16, también "
                                          "la cédula del niño."],
                    ]),
                    ("note", "La foto de pasaporte es opcional."),
                    ("h3", "Solicitud para un niño"),
                    ("p", "Si el niño nació dentro del matrimonio, acuden ambos padres. Si no, acude la madre o el "
                          "representante legal. Un tutor lleva los documentos de la tutela. Los menores de 12 años no "
                          "dan huellas, pero deben estar presentes."),
                ]),
                ("Paso a paso", [
                    ("ol", [
                        "Vaya con sus documentos al Bureau voor Burgerzaken donde está inscrito. ¿Vive en el "
                        "extranjero? Solicítelo en una embajada o consulado de Surinam.",
                        "Pague en la ventanilla con su tarjeta bancaria, o por transferencia o depósito. Para una "
                        "transferencia necesita antes un número ARN de la oficina: sin él, el banco no puede procesar "
                        "el pago.",
                        "Guarde el recibo (kwitantie). También es su comprobante de retiro.",
                        "Espere el SMS: recibirá uno cuando el pasaporte esté listo o si hay un problema con su "
                        "solicitud.",
                        "Retírelo en persona con el recibo, su pasaporte anterior y una identificación válida. Sus "
                        "huellas se comparan con las tomadas al solicitar.",
                    ]),
                ]),
                ("Costos", [
                    ("tbl", ["Pasaporte", "Costo"], [
                        ["Nuevo o renovación, 18 años o más", "SRD 2.100"],
                        ["Nuevo o renovación, 0 a 17 años", "SRD 1.365"],
                        ["E-pasaporte perdido o robado, 18+", "SRD 3.000 (incl. multa de SRD 900)"],
                        ["E-pasaporte perdido o robado, 0 a 17", "SRD 2.265 (incl. multa de SRD 900)"],
                        ["E-pasaporte dañado, 18+", "SRD 2.750 (incl. multa de SRD 650)"],
                        ["E-pasaporte dañado, 0 a 17", "SRD 2.015 (incl. multa de SRD 650)"],
                        ["Pasaporte de emergencia (1 año, sin chip)", "SRD 1.050"],
                        ["Segundo pasaporte nacional (casos especiales)", "SRD 3.150"],
                        ["Trámite urgente", "+100% del costo del pasaporte"],
                    ], [1]),
                    ("note", "La multa por pérdida o daño aumenta cada vez que vuelve a ocurrir."),
                ]),
                ("¿Lo necesita antes?", [
                    ("p", "El trámite urgente es posible con prueba del motivo: un acta de defunción, una carta de un "
                          "médico especialista, una constancia de su club deportivo o escuela, o de su empleador. "
                          "Cuesta un 100% más, así que un adulto paga SRD 4.200 en total. El recargo se paga una vez "
                          "aprobados sus documentos."),
                    ("p", "Se puede eximir del recargo si debe viajar al extranjero por tratamiento médico (con "
                          "constancia del especialista), a un acompañante de ese paciente y a familiares hasta el "
                          "tercer grado de una persona fallecida."),
                ]),
                ("Bueno saber", [
                    ("ul", [
                        "Retire su pasaporte a tiempo. Un pasaporte que no se retira en el plazo de un año desde el "
                        "aviso se destruye, y debe solicitarlo y pagarlo de nuevo.",
                        "El pasaporte de emergencia (noodpaspoort) vale un año y no tiene chip. Es para quien debe "
                        "viajar antes de que su e-pasaporte esté listo.",
                        "Su cédula debe estar vigente: la necesita en cada solicitud de pasaporte. Vea "
                        + I("suriname-id-card.html", "Cédula de identidad") + ".",
                        "El pasaporte neerlandés es otro trámite, en la embajada de los Países Bajos en Paramaribo.",
                    ]),
                ]),
            ],
            "faq": [
                ("¿Cuánto cuesta un pasaporte de Surinam?",
                 "SRD 2.100 para adultos y SRD 1.365 para menores de hasta 17 años, según Burgerzaken en diciembre de "
                 "2026. El trámite urgente cuesta el doble."),
                ("¿Cuánto tarda el pasaporte?",
                 "Unos 30 días de media desde el día de la solicitud. Recibirá un SMS cuando esté listo."),
                ("¿Se puede solicitar el pasaporte en línea?",
                 "No. Se solicita en persona en el Bureau voor Burgerzaken donde está inscrito. En el extranjero, en "
                 "una embajada o consulado de Surinam."),
                ("¿Mi pasaporte anterior sigue siendo válido?",
                 "Sí, hasta la fecha de vencimiento impresa. Al renovar recibe un e-pasaporte."),
                ("¿Qué hago si perdí o me robaron el pasaporte?",
                 "Primero haga la denuncia en la policía y luego solicítelo con la denuncia y su cédula. Para un "
                 "adulto, un e-pasaporte perdido cuesta SRD 3.000, incluida una multa de SRD 900."),
            ],
        },
        "zh": {
            "short_name": "护照",
            "title": "苏里南护照：申请方法、费用和办理时间",
            "desc": "申请苏里南电子护照：需携带的材料、SRD 2,100 的费用、加急服务、约30天的办理时间、儿童护照，以及护照丢失或被盗时怎么办。",
            "h1": "苏里南护照",
            "sub": "生物识别电子护照：需带什么、费用多少、要多久。",
            "card": "新办电子护照、换发、丢失或损坏的护照及儿童护照。",
            "meta": "SRD 2,100 · 约30天",
            "short": "须本人前往户籍所在的 Bureau voor Burgerzaken（民政办事处）申请。携带身份证，以及出生证明（首次申请）"
                     "或旧护照（换发）。成人护照费用为 <b>SRD 2,100</b>，办理时间<b>约30天</b>。加急费用翻倍。",
            "facts": [("成人（18岁以上）", "SRD 2,100"), ("儿童（0至17岁）", "SRD 1,365"),
                      ("办理时间", "约30天"), ("有效期", "10年（成人）")],
            "secs": [
                ("电子护照", [
                    ("p", "自2025年4月25日起，苏里南签发带芯片的生物识别电子护照。旧护照在其印明的到期日前继续有效，换发时改领电子护照。"),
                ]),
                ("需携带的材料", [
                    ("tbl", ["情况", "携带"], [
                        ["首次申请", "身份证和出生证明。在国外出生者：出生证明须加附海牙认证（apostille），非荷兰语的还需附译文。"],
                        ["换发", "旧护照和身份证。"],
                        ["丢失或被盗", "警方报案证明（aangifte）和身份证。"],
                        ["损坏", "损坏的护照和身份证。"],
                        ["儿童（0至17岁）", "家庭簿（familieboek）或出生证明。年满16岁者还需本人身份证。"],
                    ]),
                    ("note", "护照照片可选，不是必需的。"),
                    ("h3", "为儿童申请"),
                    ("p", "婚生子女须父母双方到场；否则由母亲或法定代理人到场。监护人须携带监护文件。12岁以下儿童不采集指纹，但必须本人到场。"),
                ]),
                ("办理步骤", [
                    ("ol", [
                        "携带材料前往户籍所在的 Bureau voor Burgerzaken。住在国外？请向苏里南驻外使领馆申请。",
                        "在窗口刷银行卡付款，或通过银行转账、存款付款。转账前须先在办事处领取 ARN 号码，没有该号码银行无法处理付款。",
                        "保管好收据（kwitantie），它同时是取件凭证。",
                        "等待短信：护照办好或申请出现问题时，您会收到短信通知。",
                        "本人凭收据、旧护照和有效证件领取。领取时会核对与申请时采集的指纹。",
                    ]),
                ]),
                ("费用", [
                    ("tbl", ["护照", "费用"], [
                        ["新办或换发，18岁及以上", "SRD 2,100"],
                        ["新办或换发，0至17岁", "SRD 1,365"],
                        ["电子护照丢失或被盗，18岁以上", "SRD 3,000（含 SRD 900 罚款）"],
                        ["电子护照丢失或被盗，0至17岁", "SRD 2,265（含 SRD 900 罚款）"],
                        ["电子护照损坏，18岁以上", "SRD 2,750（含 SRD 650 罚款）"],
                        ["电子护照损坏，0至17岁", "SRD 2,015（含 SRD 650 罚款）"],
                        ["紧急护照（有效1年，无芯片）", "SRD 1,050"],
                        ["第二本国民护照（特殊情况）", "SRD 3,150"],
                        ["加急", "另加护照费用的100%"],
                    ], [1]),
                    ("note", "丢失或损坏的罚款每多一次就会提高。"),
                ]),
                ("需要加急？", [
                    ("p", "凭相关证明可申请加急：死亡证明、专科医生证明、体育俱乐部或学校的证明，或雇主证明。加急另收100%，成人共需支付 SRD 4,200。材料审核通过后再付加急费。"),
                    ("p", "以下情况可免加急费：须出国就医者（凭专科医生证明）、陪同该病人出行的一名陪护人员，以及死者三代以内的亲属。"),
                ]),
                ("注意事项", [
                    ("ul", [
                        "请按时领取护照。自通知之日起一年内未领取的护照将被销毁，须重新申请并付费。",
                        "紧急护照（noodpaspoort）有效期一年，没有芯片，供电子护照办好之前必须出行的人使用。",
                        "身份证必须有效：每次申请护照都需要。请参阅" + I("suriname-id-card.html", "身份证") + "。",
                        "申请荷兰护照是另一套程序，须前往荷兰驻帕拉马里博大使馆办理。",
                    ]),
                ]),
            ],
            "faq": [
                ("苏里南护照多少钱？", "根据民政局2026年12月公布的标准，成人 SRD 2,100，17岁及以下儿童 SRD 1,365。加急费用翻倍。"),
                ("办护照要多久？", "从申请之日起平均约30天。办好后会收到短信。"),
                ("可以网上申请苏里南护照吗？", "不可以。须本人前往户籍所在的 Bureau voor Burgerzaken 申请。在国外请前往苏里南使领馆。"),
                ("我的旧护照还有效吗？", "有效，直到护照上印明的到期日。换发时会领到电子护照。"),
                ("护照丢失或被盗怎么办？", "先向警方报案，再凭报案证明和身份证申请。成人补办丢失的电子护照需 SRD 3,000，其中含 SRD 900 罚款。"),
            ],
        },
        "fr": {
            "short_name": "Passeport",
            "title": "Passeport du Suriname : demande, prix et délai",
            "desc": "Demander le passeport électronique du Suriname : pièces, tarif de 2 100 SRD, procédure urgente, délai de 30 jours, enfants, perte ou vol.",
            "h1": "Passeport du Suriname",
            "sub": "Le passeport électronique biométrique : pièces à fournir, prix et délai.",
            "card": "Nouveau passeport électronique, renouvellement, perte ou dommage et enfants.",
            "meta": "2 100 SRD · environ 30 jours",
            "short": "La demande se fait en personne au Bureau voor Burgerzaken où vous êtes inscrit. Apportez votre "
                     "carte d'identité et votre acte de naissance (premier passeport) ou votre ancien passeport "
                     "(renouvellement). Le passeport adulte coûte <b>2 100 SRD</b> et demande <b>environ 30 jours</b>. "
                     "La procédure urgente double le prix.",
            "facts": [("Adultes (18 ans et +)", "2 100 SRD"), ("Enfants (0 à 17 ans)", "1 365 SRD"),
                      ("Délai", "Environ 30 jours"), ("Validité", "10 ans (adultes)")],
            "secs": [
                ("Le passeport électronique", [
                    ("p", "Depuis le 25 avril 2025, le Suriname délivre un passeport électronique biométrique avec puce. "
                          "Les anciens passeports restent valables jusqu'à la date qui y figure ; vous passez au "
                          "passeport électronique au renouvellement."),
                ]),
                ("Pièces à fournir", [
                    ("tbl", ["Situation", "À apporter"], [
                        ["Premier passeport", "Carte d'identité et acte de naissance. Né à l'étranger : l'acte avec "
                                              "apostille, et une traduction s'il n'est pas en néerlandais."],
                        ["Renouvellement", "Votre ancien passeport et votre carte d'identité."],
                        ["Perte ou vol", "Une déclaration de police (aangifte) et votre carte d'identité."],
                        ["Passeport abîmé", "Le passeport abîmé et votre carte d'identité."],
                        ["Enfant (0 à 17 ans)", "Livret de famille (familieboek) ou acte de naissance. À partir de "
                                                "16 ans, aussi la carte d'identité de l'enfant."],
                    ]),
                    ("note", "La photo d'identité est facultative."),
                    ("h3", "Demande pour un enfant"),
                    ("p", "Pour un enfant né de parents mariés, les deux parents se présentent. Sinon, la mère ou le "
                          "représentant légal. Un tuteur apporte les papiers de tutelle. Les enfants de moins de 12 ans "
                          "ne donnent pas d'empreintes, mais doivent être présents."),
                ]),
                ("Étape par étape", [
                    ("ol", [
                        "Rendez-vous avec vos documents au Bureau voor Burgerzaken où vous êtes inscrit. Vous vivez à "
                        "l'étranger ? Faites la demande dans une ambassade ou un consulat du Suriname.",
                        "Payez au guichet par carte bancaire, ou par virement ou dépôt. Pour un virement, il vous faut "
                        "d'abord un numéro ARN délivré par le bureau : sans lui, la banque ne peut pas traiter le "
                        "paiement.",
                        "Gardez le reçu (kwitantie). Il sert aussi de bon de retrait.",
                        "Attendez le SMS : vous en recevez un quand le passeport est prêt, ou en cas de problème avec "
                        "votre demande.",
                        "Retirez-le en personne avec le reçu, votre ancien passeport et une pièce d'identité valable. "
                        "Vos empreintes sont comparées à celles prises lors de la demande.",
                    ]),
                ]),
                ("Tarifs", [
                    ("tbl", ["Passeport", "Prix"], [
                        ["Nouveau ou renouvellement, 18 ans et +", "2 100 SRD"],
                        ["Nouveau ou renouvellement, 0 à 17 ans", "1 365 SRD"],
                        ["Passeport électronique perdu ou volé, 18 ans et +", "3 000 SRD (dont 900 SRD d'amende)"],
                        ["Passeport électronique perdu ou volé, 0 à 17 ans", "2 265 SRD (dont 900 SRD d'amende)"],
                        ["Passeport électronique abîmé, 18 ans et +", "2 750 SRD (dont 650 SRD d'amende)"],
                        ["Passeport électronique abîmé, 0 à 17 ans", "2 015 SRD (dont 650 SRD d'amende)"],
                        ["Passeport d'urgence (1 an, sans puce)", "1 050 SRD"],
                        ["Second passeport national (cas particuliers)", "3 150 SRD"],
                        ["Procédure urgente", "+100 % du prix du passeport"],
                    ], [1]),
                    ("note", "L'amende pour perte ou dommage augmente à chaque nouvelle fois."),
                ]),
                ("Plus vite ?", [
                    ("p", "La procédure urgente est possible sur justificatif : acte de décès, lettre d'un médecin "
                          "spécialiste, attestation de votre club sportif ou de votre école, ou de votre employeur. Elle "
                          "coûte 100 % de plus : un adulte paie donc 4 200 SRD au total. Le supplément se paie une fois "
                          "vos documents approuvés."),
                    ("p", "Le supplément peut être annulé si vous devez partir à l'étranger pour un traitement médical "
                          "(attestation d'un spécialiste), pour une personne qui accompagne ce patient, et pour la "
                          "famille jusqu'au troisième degré d'une personne décédée."),
                ]),
                ("Bon à savoir", [
                    ("ul", [
                        "Retirez votre passeport à temps. Un passeport non retiré dans l'année qui suit l'avis est "
                        "détruit, et il faut refaire la demande et payer à nouveau.",
                        "Le passeport d'urgence (noodpaspoort) est valable un an et n'a pas de puce. Il sert à ceux "
                        "qui doivent voyager avant que leur passeport électronique soit prêt.",
                        "Votre carte d'identité doit être valable : elle est exigée pour toute demande de passeport. "
                        "Voir " + I("suriname-id-card.html", "Carte d'identité") + ".",
                        "Le passeport néerlandais relève d'une autre procédure, à l'ambassade des Pays-Bas à "
                        "Paramaribo.",
                    ]),
                ]),
            ],
            "faq": [
                ("Combien coûte un passeport du Suriname ?",
                 "2 100 SRD pour les adultes et 1 365 SRD pour les enfants jusqu'à 17 ans, selon Burgerzaken en "
                 "décembre 2026. La procédure urgente double le prix."),
                ("Quel est le délai pour obtenir un passeport ?",
                 "Environ 30 jours en moyenne à partir du jour de la demande. Vous recevez un SMS quand il est prêt."),
                ("Peut-on demander le passeport du Suriname en ligne ?",
                 "Non. La demande se fait en personne au Bureau voor Burgerzaken où vous êtes inscrit. À l'étranger, "
                 "dans une ambassade ou un consulat du Suriname."),
                ("Mon ancien passeport est-il encore valable ?",
                 "Oui, jusqu'à la date d'expiration qui y figure. Au renouvellement, vous recevez un passeport "
                 "électronique."),
                ("Que faire si mon passeport est perdu ou volé ?",
                 "Faites d'abord une déclaration à la police, puis la demande avec cette déclaration et votre carte "
                 "d'identité. Pour un adulte, un passeport électronique perdu coûte 3 000 SRD, dont 900 SRD d'amende."),
            ],
        },
        "pt": {
            "short_name": "Passaporte",
            "title": "Passaporte do Suriname: como tirar, custo e prazo",
            "desc": "Como tirar o passaporte eletrônico do Suriname: o que levar, taxa de SRD 2.100, serviço urgente, prazo de 30 dias, crianças e perda.",
            "h1": "Passaporte do Suriname",
            "sub": "O passaporte eletrônico biométrico: o que levar, quanto custa e quanto demora.",
            "card": "Passaporte eletrônico novo, renovação, perda ou dano e crianças.",
            "meta": "SRD 2.100 · cerca de 30 dias",
            "short": "O pedido é feito pessoalmente no Bureau voor Burgerzaken onde você está registrado. Leve sua "
                     "carteira de identidade e sua certidão de nascimento (primeiro passaporte) ou seu passaporte "
                     "antigo (renovação). O passaporte de adulto custa <b>SRD 2.100</b> e leva <b>cerca de 30 dias</b>. "
                     "O serviço urgente custa o dobro.",
            "facts": [("Adultos (18+)", "SRD 2.100"), ("Crianças (0 a 17)", "SRD 1.365"),
                      ("Prazo", "Cerca de 30 dias"), ("Validade", "10 anos (adultos)")],
            "secs": [
                ("O passaporte eletrônico", [
                    ("p", "Desde 25 de abril de 2025 o Suriname emite um passaporte eletrônico biométrico com chip. Os "
                          "passaportes antigos continuam válidos até a data impressa; você passa para o eletrônico ao "
                          "renovar."),
                ]),
                ("O que levar", [
                    ("tbl", ["Situação", "Levar"], [
                        ["Primeiro passaporte", "Carteira de identidade e certidão de nascimento. Nascido no exterior: a "
                                                "certidão com apostila, mais uma tradução se não estiver em holandês."],
                        ["Renovação", "Seu passaporte antigo e a carteira de identidade."],
                        ["Perdido ou roubado", "Um boletim de ocorrência (aangifte) e a carteira de identidade."],
                        ["Danificado", "O passaporte danificado e a carteira de identidade."],
                        ["Criança (0 a 17)", "Livro de família (familieboek) ou certidão de nascimento. A partir dos "
                                             "16, também a carteira de identidade da criança."],
                    ]),
                    ("note", "A foto 3x4 é opcional."),
                    ("h3", "Pedido para criança"),
                    ("p", "Se a criança nasceu de pais casados, os dois comparecem. Caso contrário, a mãe ou o "
                          "representante legal. Um tutor leva os papéis da tutela. Crianças com menos de 12 anos não "
                          "dão impressões digitais, mas precisam estar presentes."),
                ]),
                ("Passo a passo", [
                    ("ol", [
                        "Vá com seus documentos ao Bureau voor Burgerzaken onde você está registrado. Mora no "
                        "exterior? Faça o pedido em uma embaixada ou consulado do Suriname.",
                        "Pague no balcão com cartão bancário, ou por transferência ou depósito. Para transferir, você "
                        "precisa antes de um número ARN do escritório: sem ele o banco não processa o pagamento.",
                        "Guarde o recibo (kwitantie). Ele também é o comprovante para a retirada.",
                        "Aguarde o SMS: você recebe um quando o passaporte fica pronto ou se houver algum problema com "
                        "o pedido.",
                        "Retire pessoalmente com o recibo, o passaporte antigo e um documento de identidade válido. "
                        "Suas digitais são conferidas com as do pedido.",
                    ]),
                ]),
                ("Taxas", [
                    ("tbl", ["Passaporte", "Custo"], [
                        ["Novo ou renovação, 18 anos ou mais", "SRD 2.100"],
                        ["Novo ou renovação, 0 a 17 anos", "SRD 1.365"],
                        ["Passaporte eletrônico perdido ou roubado, 18+", "SRD 3.000 (inclui multa de SRD 900)"],
                        ["Passaporte eletrônico perdido ou roubado, 0 a 17", "SRD 2.265 (inclui multa de SRD 900)"],
                        ["Passaporte eletrônico danificado, 18+", "SRD 2.750 (inclui multa de SRD 650)"],
                        ["Passaporte eletrônico danificado, 0 a 17", "SRD 2.015 (inclui multa de SRD 650)"],
                        ["Passaporte de emergência (1 ano, sem chip)", "SRD 1.050"],
                        ["Segundo passaporte nacional (casos especiais)", "SRD 3.150"],
                        ["Serviço urgente", "+100% do valor do passaporte"],
                    ], [1]),
                    ("note", "A multa por perda ou dano aumenta a cada nova ocorrência."),
                ]),
                ("Precisa mais rápido?", [
                    ("p", "O serviço urgente é possível com comprovante do motivo: certidão de óbito, carta de um médico "
                          "especialista, declaração do clube esportivo ou da escola, ou do empregador. Custa 100% a "
                          "mais, então um adulto paga SRD 4.200 no total. A taxa urgente é paga depois que os documentos "
                          "são aprovados."),
                    ("p", "A taxa urgente pode ser dispensada para quem precisa viajar ao exterior para tratamento "
                          "médico (com declaração do especialista), para um acompanhante desse paciente e para parentes "
                          "até o terceiro grau de uma pessoa falecida."),
                ]),
                ("Bom saber", [
                    ("ul", [
                        "Retire o passaporte a tempo. O passaporte não retirado em até um ano após o aviso é "
                        "destruído, e você precisa pedir e pagar de novo.",
                        "O passaporte de emergência (noodpaspoort) vale um ano e não tem chip. É para quem precisa "
                        "viajar antes de o passaporte eletrônico ficar pronto.",
                        "Sua carteira de identidade precisa estar válida: ela é exigida em todo pedido de passaporte. "
                        "Veja " + I("suriname-id-card.html", "Carteira de identidade") + ".",
                        "O passaporte holandês é outro procedimento, na embaixada dos Países Baixos em Paramaribo.",
                    ]),
                ]),
            ],
            "faq": [
                ("Quanto custa o passaporte do Suriname?",
                 "SRD 2.100 para adultos e SRD 1.365 para crianças até 17 anos, segundo a Burgerzaken em dezembro de "
                 "2026. O serviço urgente custa o dobro."),
                ("Quanto tempo demora para sair o passaporte?",
                 "Cerca de 30 dias em média, contados do dia do pedido. Você recebe um SMS quando estiver pronto."),
                ("Dá para pedir o passaporte do Suriname pela internet?",
                 "Não. O pedido é feito pessoalmente no Bureau voor Burgerzaken onde você está registrado. No "
                 "exterior, em uma embaixada ou consulado do Suriname."),
                ("Meu passaporte antigo ainda vale?",
                 "Sim, até a data de validade impressa nele. Ao renovar, você recebe o passaporte eletrônico."),
                ("O que fazer se perdi ou roubaram meu passaporte?",
                 "Primeiro registre um boletim de ocorrência na polícia e depois faça o pedido com ele e a carteira "
                 "de identidade. Para adulto, o passaporte eletrônico perdido custa SRD 3.000, incluindo multa de "
                 "SRD 900."),
            ],
        },
    },
}

# ═════════════════════════════════════════════════════════════════════════════
# ID CARD
# ═════════════════════════════════════════════════════════════════════════════
IDCARD = {
    "key": "idcard", "file": "suriname-id-card.html", "icon": "idcard",
    "kw": "id card id-kaart idkaart identiteitskaart e-id eid aanvragen vervangen verloren gestolen kosten boete "
          "ophalen klaar status burgerzaken cbb identity card cedula carte identite carteira identidade",
    "sources": SRC_BZ + [("Identiteitskaart", BZ + "/identiteitskaart"),
                         ("Id-kaartenwet 2018 (SB 2019 no. 16)", "https://www.dna.sr/media/kiwf1wtw/sb_2019___16.pdf")],
    "t": {
        "en": {
            "short_name": "ID card",
            "title": "Surinamese ID Card: Apply, Replace or Report It Lost",
            "desc": "Get or replace a Surinamese ID card (e-ID): first card free at 16, SRD 75 after that, fines for lost cards, documents, photo rules, status.",
            "h1": "Surinamese ID Card",
            "sub": "The e-ID card: your first card, a replacement, or a lost or stolen card.",
            "card": "First e-ID at 16, replacement, lost or stolen cards and the status check.",
            "meta": "First card free at 16 · SRD 75",
            "llms": "how to get or replace a Surinamese e-ID card: documents, fees and fines, photo rules, status check.",
            "short": "Your first ID card at 16 is <b>free</b>. From 17 the first card costs SRD 75 plus a SRD 200 fine. "
                     "A replacement costs <b>SRD 75</b>; a lost card adds a fine that grows each time. Apply at the "
                     "Bureau voor Burgerzaken for the area where you live.",
            "facts": [("First card at 16", "Free"), ("Replacement", "SRD 75"), ("Valid for", "10 years"),
                      ("Where", "Bureau voor Burgerzaken")],
            "secs": [
                ("What to bring", [
                    ("h3", "First card"),
                    ("ul", [
                        "Born in Suriname: your family book (familieboek) or birth certificate.",
                        "Born abroad: your birth certificate with an apostille or legalisation.",
                        "Naturalised: your birth certificate, the naturalisation decision, your original passport and "
                        "any earlier foreigner's ID card.",
                        "Come with an adult Surinamese relative (up to the third degree, such as a parent, "
                        "grandparent, sibling, aunt or uncle) or your legal guardian, who proves the relationship with "
                        "the family book, birth certificates or a family tree.",
                    ]),
                    ("h3", "Foreign residents"),
                    ("p", "Your passport with the stamps of the Vreemdelingendienst, the Vreemdelingenregistratie and "
                          "Burgerzaken, plus proof of permanent residence or settlement, or a "
                          + I("psa-document-suriname.html", "PSA document") + "."),
                    ("h3", "Replacement"),
                    ("p", "Your old card. If you no longer have it: a written statement (lost), a police report "
                          "(stolen) or a statement from the fire brigade (fire)."),
                ]),
                ("Fees", [
                    ("tbl", ["Situation", "Cost", "Fine"], [
                        ["First card at 16", "Free", "None"],
                        ["First card at 17 or older", "SRD 75", "SRD 200"],
                        ["Exchange of an older card", "SRD 75", "None"],
                        ["Change of personal details", "SRD 75", "None"],
                        ["Lost card", "SRD 75", "SRD 75 the first time, 150 the second, 225 the third"],
                        ["Damaged or written-on card", "SRD 75", "SRD 50 the first time, 100 the second, 150 the third"],
                        ["Stolen, with a police report", "SRD 75", "None"],
                        ["Burnt, with a fire brigade statement", "SRD 75", "None"],
                        ["Lost pickup slip", "SRD 5", "None"],
                    ], [1]),
                    ("note", "With a written exemption from the Minister, both the cost and the fine are waived."),
                ]),
                ("Photo rules", [
                    ("ul", [
                        "No bare shoulders, no white or camouflage tops and no uniforms.",
                        "No glasses. Your hair must not cover your face.",
                        "A neutral expression, head straight and uncovered, unless your religion or a medical reason "
                        "requires a head covering.",
                    ]),
                ]),
                ("Is my card ready?", [
                    ("p", "Check online at " + IDCHK + " with your application number (aanvraagnummer) and ID number. "
                          "Burgerzaken does not publish a standard waiting time."),
                    ("p", "Faster (VIP) handling is possible in case of illness, with a specialist's letter, or for "
                          "other reasons with the approval of the head of the bureau."),
                ]),
                ("Good to know", [
                    ("ul", [
                        "The card is valid for 10 years. Apply for the new one in the 30 working days before it "
                        "expires.",
                        "You need a valid ID card to apply for a " + I("suriname-passport.html", "passport") + ", to "
                        "download your extract online and to collect a "
                        + I("suriname-driving-licence.html", "driving licence") + ".",
                        "Which bureau handles your card depends on your address.",
                    ]),
                ]),
            ],
            "faq": [
                ("How much does a Surinamese ID card cost?",
                 "The first card at 16 is free. A first card from 17 costs SRD 75 plus a SRD 200 fine, and a "
                 "replacement costs SRD 75."),
                ("What do I do if I lose my ID card?",
                 "Apply for a replacement at your Bureau voor Burgerzaken with a written statement about the loss. You "
                 "pay SRD 75 plus a fine of SRD 75, which goes up each time a card is lost again. If it was stolen, "
                 "bring a police report: then there is no fine."),
                ("How do I know if my ID card is ready?",
                 "Enter your application number and ID number at burgerzaken.gov.sr/apps/idkaart."),
                ("How long is a Surinamese ID card valid?", "Ten years."),
                ("Can foreigners get a Surinamese ID card?",
                 "Yes. Foreign residents with permanent residence or settlement, or a PSA document, apply with their "
                 "passport and the required stamps."),
            ],
        },
        "nl": {
            "short_name": "ID-kaart",
            "title": "ID-kaart aanvragen in Suriname: kosten, vervanging en verlies",
            "desc": "Surinaamse ID-kaart (e-ID) aanvragen of vervangen: gratis op 16, daarna SRD 75, boetes bij verlies, documenten, pasfotoregels en status.",
            "h1": "Surinaamse ID-kaart",
            "sub": "De e-ID-kaart: uw eerste kaart, vervanging of een verloren of gestolen kaart.",
            "card": "Eerste e-ID op 16, vervanging, verloren of gestolen kaart en status checken.",
            "meta": "Eerste kaart gratis op 16 · SRD 75",
            "short": "Uw eerste ID-kaart op 16 jaar is <b>gratis</b>. Vanaf 17 kost de eerste kaart SRD 75 plus SRD 200 "
                     "boete. Vervanging kost <b>SRD 75</b>; bij verlies komt er een boete bij die elke keer hoger "
                     "wordt. U vraagt aan bij het Bureau voor Burgerzaken van het gebied waar u woont.",
            "facts": [("Eerste kaart op 16", "Gratis"), ("Vervanging", "SRD 75"), ("Geldig", "10 jaar"),
                      ("Waar", "Bureau voor Burgerzaken")],
            "secs": [
                ("Wat u meeneemt", [
                    ("h3", "Eerste kaart"),
                    ("ul", [
                        "In Suriname geboren: uw familieboek of geboorteakte.",
                        "In het buitenland geboren: uw geboorteakte met apostille of legalisatie.",
                        "Genaturaliseerd: uw geboorteakte, het naturalisatiebesluit, uw originele paspoort en een "
                        "eventuele eerdere vreemdelingen-ID-kaart.",
                        "Kom met een meerderjarig Surinaams familielid (tot en met de derde graad, zoals een ouder, "
                        "grootouder, broer, zus, tante of oom) of uw wettelijke vertegenwoordiger, die de familieband "
                        "aantoont met het familieboek, geboorteaktes of een stamboom.",
                    ]),
                    ("h3", "Vreemdelingen die hier wonen"),
                    ("p", "Uw paspoort met de stempels van de Vreemdelingendienst, de Vreemdelingenregistratie en "
                          "Burgerzaken, plus een bewijs van verblijf voor onbepaalde tijd of vestiging, of een "
                          + I("psa-document-suriname.html", "PSA-document") + "."),
                    ("h3", "Vervanging"),
                    ("p", "Uw oude kaart. Hebt u die niet meer: een schriftelijke verklaring (verlies), een "
                          "proces-verbaal of aangifte van de politie (diefstal) of een verklaring van de brandweer "
                          "(brand)."),
                ]),
                ("Kosten", [
                    ("tbl", ["Situatie", "Kosten", "Boete"], [
                        ["Eerste kaart op 16", "Gratis", "Geen"],
                        ["Eerste kaart vanaf 17", "SRD 75", "SRD 200"],
                        ["Inruilen van een oudere kaart", "SRD 75", "Geen"],
                        ["Wijziging van persoonsgegevens", "SRD 75", "Geen"],
                        ["Verloren kaart", "SRD 75", "SRD 75 de eerste keer, 150 de tweede, 225 de derde"],
                        ["Beschadigde of beschreven kaart", "SRD 75", "SRD 50 de eerste keer, 100 de tweede, 150 de derde"],
                        ["Gestolen, met proces-verbaal", "SRD 75", "Geen"],
                        ["Verbrand, met verklaring brandweer", "SRD 75", "Geen"],
                        ["Afhaalbewijs kwijt", "SRD 5", "Geen"],
                    ], [1]),
                    ("note", "Met een schriftelijke ontheffing van de minister vervallen kosten en boete."),
                ]),
                ("Regels voor de foto", [
                    ("ul", [
                        "Geen blote schouders, geen witte of camouflagekleding en geen uniform.",
                        "Geen bril. Uw haar mag uw gezicht niet bedekken.",
                        "Een neutrale uitdrukking, hoofd recht en onbedekt, tenzij uw geloof of een medische reden een "
                        "hoofdbedekking vraagt.",
                    ]),
                ]),
                ("Is mijn kaart klaar?", [
                    ("p", "Check online op " + IDCHK + " met uw aanvraagnummer en identiteitsnummer. Burgerzaken "
                          "publiceert geen vaste wachttijd."),
                    ("p", "Snellere (VIP-)afhandeling kan bij ziekte, met een verklaring van een specialist, of om "
                          "andere redenen met goedkeuring van het bureauhoofd."),
                ]),
                ("Goed om te weten", [
                    ("ul", [
                        "De kaart is 10 jaar geldig. Vraag de nieuwe aan in de 30 werkdagen voor de vervaldatum.",
                        "U hebt een geldige ID-kaart nodig om een " + I("suriname-passport.html", "paspoort")
                        + " aan te vragen, om uw uittreksel online te downloaden en om een "
                        + I("suriname-driving-licence.html", "rijbewijs") + " af te halen.",
                        "Welk bureau uw kaart behandelt, hangt af van uw adres.",
                    ]),
                ]),
            ],
            "faq": [
                ("Wat kost een Surinaamse ID-kaart?",
                 "De eerste kaart op 16 jaar is gratis. Een eerste kaart vanaf 17 kost SRD 75 plus SRD 200 boete, en "
                 "vervanging kost SRD 75."),
                ("Wat moet ik doen als ik mijn ID-kaart kwijt ben?",
                 "Vraag vervanging aan bij uw Bureau voor Burgerzaken met een schriftelijke verklaring over het "
                 "verlies. U betaalt SRD 75 plus SRD 75 boete, die bij elk volgend verlies hoger wordt. Is de kaart "
                 "gestolen, neem dan een proces-verbaal mee: dan is er geen boete."),
                ("Hoe weet ik of mijn ID-kaart klaar is?",
                 "Vul uw aanvraagnummer en identiteitsnummer in op burgerzaken.gov.sr/apps/idkaart."),
                ("Hoe lang is een Surinaamse ID-kaart geldig?", "Tien jaar."),
                ("Kunnen vreemdelingen een Surinaamse ID-kaart krijgen?",
                 "Ja. Vreemdelingen met verblijf voor onbepaalde tijd of vestiging, of met een PSA-document, vragen aan "
                 "met hun paspoort en de vereiste stempels."),
            ],
        },
        "es": {
            "short_name": "Cédula de identidad",
            "title": "Cédula de identidad de Surinam: solicitud, reposición, pérdida",
            "desc": "Cédula de Surinam (e-ID): primera gratis a los 16, luego SRD 75, multas por pérdida, qué llevar, reglas de la foto y consulta en línea.",
            "h1": "Cédula de identidad de Surinam",
            "sub": "La cédula e-ID: la primera, una reposición o una cédula perdida o robada.",
            "card": "Primera e-ID a los 16, reposición, pérdida o robo y consulta del estado.",
            "meta": "Primera gratis a los 16 · SRD 75",
            "short": "La primera cédula a los 16 años es <b>gratis</b>. Desde los 17, la primera cuesta SRD 75 más una "
                     "multa de SRD 200. La reposición cuesta <b>SRD 75</b>; si se pierde, se suma una multa que sube "
                     "cada vez. Se solicita en el Bureau voor Burgerzaken de la zona donde vive.",
            "facts": [("Primera a los 16", "Gratis"), ("Reposición", "SRD 75"), ("Validez", "10 años"),
                      ("Dónde", "Bureau voor Burgerzaken")],
            "secs": [
                ("Qué llevar", [
                    ("h3", "Primera cédula"),
                    ("ul", [
                        "Nacidos en Surinam: el libro de familia (familieboek) o el acta de nacimiento.",
                        "Nacidos en el extranjero: el acta de nacimiento con apostilla o legalización.",
                        "Naturalizados: el acta de nacimiento, la resolución de naturalización, el pasaporte original y "
                        "la cédula de extranjero anterior, si la tuvo.",
                        "Acuda con un familiar surinamés adulto (hasta el tercer grado, como padre, abuelo, hermano, "
                        "tío o tía) o con su representante legal, que demuestre el parentesco con el libro de familia, "
                        "actas de nacimiento o un árbol genealógico.",
                    ]),
                    ("h3", "Extranjeros residentes"),
                    ("p", "Su pasaporte con los sellos del Vreemdelingendienst, la Vreemdelingenregistratie y "
                          "Burgerzaken, más prueba de residencia indefinida o establecimiento, o un "
                          + I("psa-document-suriname.html", "documento PSA") + "."),
                    ("h3", "Reposición"),
                    ("p", "Su cédula anterior. Si ya no la tiene: una declaración escrita (pérdida), una denuncia "
                          "policial (robo) o una constancia de los bomberos (incendio)."),
                ]),
                ("Costos", [
                    ("tbl", ["Situación", "Costo", "Multa"], [
                        ["Primera cédula a los 16", "Gratis", "Ninguna"],
                        ["Primera cédula desde los 17", "SRD 75", "SRD 200"],
                        ["Canje de una cédula anterior", "SRD 75", "Ninguna"],
                        ["Cambio de datos personales", "SRD 75", "Ninguna"],
                        ["Cédula perdida", "SRD 75", "SRD 75 la primera vez, 150 la segunda, 225 la tercera"],
                        ["Cédula dañada o con anotaciones", "SRD 75", "SRD 50 la primera vez, 100 la segunda, 150 la tercera"],
                        ["Robada, con denuncia policial", "SRD 75", "Ninguna"],
                        ["Quemada, con constancia de bomberos", "SRD 75", "Ninguna"],
                        ["Comprobante de retiro perdido", "SRD 5", "Ninguna"],
                    ], [1]),
                    ("note", "Con una exención escrita del ministro, no se paga ni el costo ni la multa."),
                ]),
                ("Reglas de la foto", [
                    ("ul", [
                        "Sin hombros descubiertos, sin ropa blanca o de camuflaje y sin uniforme.",
                        "Sin lentes. El cabello no debe cubrir la cara.",
                        "Expresión neutra, cabeza recta y descubierta, salvo que su religión o un motivo médico exija "
                        "cubrirla.",
                    ]),
                ]),
                ("¿Está lista mi cédula?", [
                    ("p", "Consúltelo en línea en " + IDCHK + " con su número de solicitud (aanvraagnummer) y su número "
                          "de identidad. Burgerzaken no publica un plazo fijo."),
                    ("p", "Es posible un trámite más rápido (VIP) por enfermedad, con carta de un especialista, o por "
                          "otros motivos con la aprobación del jefe de la oficina."),
                ]),
                ("Bueno saber", [
                    ("ul", [
                        "La cédula vale 10 años. Solicite la nueva en los 30 días hábiles anteriores al vencimiento.",
                        "Necesita una cédula vigente para solicitar el " + I("suriname-passport.html", "pasaporte")
                        + ", para descargar su extracto en línea y para retirar la "
                        + I("suriname-driving-licence.html", "licencia de conducir") + ".",
                        "La oficina que tramita su cédula depende de su dirección.",
                    ]),
                ]),
            ],
            "faq": [
                ("¿Cuánto cuesta la cédula de identidad de Surinam?",
                 "La primera a los 16 años es gratis. La primera desde los 17 cuesta SRD 75 más una multa de SRD 200, "
                 "y la reposición cuesta SRD 75."),
                ("¿Qué hago si pierdo mi cédula?",
                 "Solicite la reposición en su Bureau voor Burgerzaken con una declaración escrita de la pérdida. "
                 "Paga SRD 75 más una multa de SRD 75, que sube cada vez que se pierde otra. Si se la robaron, lleve "
                 "la denuncia policial: así no hay multa."),
                ("¿Cómo sé si mi cédula está lista?",
                 "Ingrese su número de solicitud y su número de identidad en burgerzaken.gov.sr/apps/idkaart."),
                ("¿Cuánto tiempo vale la cédula de Surinam?", "Diez años."),
                ("¿Los extranjeros pueden obtener la cédula de Surinam?",
                 "Sí. Los extranjeros con residencia indefinida o establecimiento, o con documento PSA, la solicitan "
                 "con su pasaporte y los sellos requeridos."),
            ],
        },
        "zh": {
            "short_name": "身份证",
            "title": "苏里南身份证：申请、补办与挂失",
            "desc": "办理或补办苏里南身份证（e-ID）：16岁首张免费，之后 SRD 75，丢失罚款，需带材料，照片要求及网上查询进度。",
            "h1": "苏里南身份证",
            "sub": "e-ID 身份证：首次办理、补换，或证件丢失、被盗。",
            "card": "16岁首张 e-ID、补换、丢失或被盗及进度查询。",
            "meta": "16岁首张免费 · SRD 75",
            "short": "16岁时办理的第一张身份证<b>免费</b>。17岁起首次办理须付 SRD 75，另加 SRD 200 罚款。补换费用为 "
                     "<b>SRD 75</b>；证件丢失还要另付罚款，每次递增。请向居住地所属的 Bureau voor Burgerzaken 申请。",
            "facts": [("16岁首张", "免费"), ("补换", "SRD 75"), ("有效期", "10年"),
                      ("办理地点", "Bureau voor Burgerzaken")],
            "secs": [
                ("需携带的材料", [
                    ("h3", "首次办理"),
                    ("ul", [
                        "在苏里南出生：家庭簿（familieboek）或出生证明。",
                        "在国外出生：附海牙认证（apostille）或经认证的出生证明。",
                        "入籍者：出生证明、入籍决定、护照原件，以及以前的外国人身份证（如有）。",
                        "须由一名成年苏里南籍亲属（三代以内，如父母、祖父母、兄弟姐妹、叔伯姑姨）或法定代理人陪同，并用家庭簿、出生证明或家谱证明亲属关系。",
                    ]),
                    ("h3", "在苏里南居住的外国人"),
                    ("p", "护照（须盖有外国人管理处 Vreemdelingendienst、外国人登记处 Vreemdelingenregistratie 和民政局的印章），"
                          "以及无限期居留或定居证明，或 " + I("psa-document-suriname.html", "PSA 证件") + "。"),
                    ("h3", "补换"),
                    ("p", "旧身份证。如已没有旧证：丢失须附书面说明，被盗须附警方报案证明，火灾须附消防部门证明。"),
                ]),
                ("费用", [
                    ("tbl", ["情况", "费用", "罚款"], [
                        ["16岁首张", "免费", "无"],
                        ["17岁及以上首张", "SRD 75", "SRD 200"],
                        ["更换旧版身份证", "SRD 75", "无"],
                        ["个人信息变更", "SRD 75", "无"],
                        ["证件丢失", "SRD 75", "第一次 SRD 75，第二次 150，第三次 225"],
                        ["证件损坏或被涂写", "SRD 75", "第一次 SRD 50，第二次 100，第三次 150"],
                        ["被盗（附警方报案证明）", "SRD 75", "无"],
                        ["烧毁（附消防证明）", "SRD 75", "无"],
                        ["取件凭证遗失", "SRD 5", "无"],
                    ], [1]),
                    ("note", "持有部长签发的书面豁免，可免交费用和罚款。"),
                ]),
                ("照片要求", [
                    ("ul", [
                        "不得露肩，不得穿白色或迷彩上衣，不得穿制服。",
                        "不得戴眼镜。头发不得遮住面部。",
                        "表情自然，头部端正、不戴头饰；因宗教或医疗原因须遮盖头部者除外。",
                    ]),
                ]),
                ("我的身份证办好了吗？", [
                    ("p", "可在 " + IDCHK + " 输入申请号（aanvraagnummer）和身份证号查询。民政局未公布固定办理时间。"),
                    ("p", "因病（附专科医生证明）或经办事处负责人批准的其他原因，可申请加快（VIP）办理。"),
                ]),
                ("注意事项", [
                    ("ul", [
                        "身份证有效期10年。请在到期前的30个工作日内申请新证。",
                        "申请" + I("suriname-passport.html", "护照") + "、网上下载户籍摘录以及领取"
                        + I("suriname-driving-licence.html", "驾照") + "时，都需要有效的身份证。",
                        "由哪个办事处受理，取决于您的住址。",
                    ]),
                ]),
            ],
            "faq": [
                ("苏里南身份证多少钱？", "16岁时的首张身份证免费。17岁起首次办理为 SRD 75，另加 SRD 200 罚款；补换为 SRD 75。"),
                ("身份证丢了怎么办？", "凭丢失情况的书面说明，到所属 Bureau voor Burgerzaken 申请补办。费用 SRD 75，另加 SRD 75 罚款，再次丢失时罚款递增。如系被盗，请携带警方报案证明，则无需罚款。"),
                ("怎样知道身份证办好了没有？", "在 burgerzaken.gov.sr/apps/idkaart 输入申请号和身份证号即可查询。"),
                ("苏里南身份证有效期多久？", "十年。"),
                ("外国人可以办苏里南身份证吗？", "可以。拥有无限期居留或定居权、或持有 PSA 证件的外国居民，可凭护照及所需印章申请。"),
            ],
        },
        "fr": {
            "short_name": "Carte d'identité",
            "title": "Carte d'identité du Suriname : demande, remplacement et perte",
            "desc": "Carte d'identité du Suriname (e-ID) : gratuite à 16 ans, puis 75 SRD, amendes en cas de perte, pièces, règles photo et suivi en ligne.",
            "h1": "Carte d'identité du Suriname",
            "sub": "La carte e-ID : première carte, remplacement, carte perdue ou volée.",
            "card": "Première e-ID à 16 ans, remplacement, perte ou vol et suivi de la demande.",
            "meta": "Gratuite à 16 ans · 75 SRD",
            "short": "Votre première carte à 16 ans est <b>gratuite</b>. À partir de 17 ans, la première carte coûte "
                     "75 SRD plus 200 SRD d'amende. Un remplacement coûte <b>75 SRD</b> ; en cas de perte, une amende "
                     "s'ajoute et augmente à chaque fois. La demande se fait au Bureau voor Burgerzaken de votre "
                     "quartier.",
            "facts": [("Première carte à 16 ans", "Gratuite"), ("Remplacement", "75 SRD"), ("Validité", "10 ans"),
                      ("Où", "Bureau voor Burgerzaken")],
            "secs": [
                ("Pièces à fournir", [
                    ("h3", "Première carte"),
                    ("ul", [
                        "Né au Suriname : votre livret de famille (familieboek) ou acte de naissance.",
                        "Né à l'étranger : votre acte de naissance apostillé ou légalisé.",
                        "Naturalisé : acte de naissance, décision de naturalisation, passeport original et ancienne "
                        "carte d'identité d'étranger, le cas échéant.",
                        "Venez avec un parent surinamais majeur (jusqu'au troisième degré : parent, grand-parent, "
                        "frère, sœur, oncle ou tante) ou votre représentant légal, qui prouve le lien avec le livret de "
                        "famille, des actes de naissance ou un arbre généalogique.",
                    ]),
                    ("h3", "Étrangers résidents"),
                    ("p", "Votre passeport avec les cachets du Vreemdelingendienst, de la Vreemdelingenregistratie et de "
                          "Burgerzaken, plus une preuve de séjour à durée indéterminée ou d'établissement, ou un "
                          + I("psa-document-suriname.html", "document PSA") + "."),
                    ("h3", "Remplacement"),
                    ("p", "Votre ancienne carte. Si vous ne l'avez plus : une déclaration écrite (perte), une "
                          "déclaration de police (vol) ou une attestation des pompiers (incendie)."),
                ]),
                ("Tarifs", [
                    ("tbl", ["Situation", "Prix", "Amende"], [
                        ["Première carte à 16 ans", "Gratuite", "Aucune"],
                        ["Première carte à 17 ans ou plus", "75 SRD", "200 SRD"],
                        ["Échange d'une ancienne carte", "75 SRD", "Aucune"],
                        ["Changement de données personnelles", "75 SRD", "Aucune"],
                        ["Carte perdue", "75 SRD", "75 SRD la 1re fois, 150 la 2e, 225 la 3e"],
                        ["Carte abîmée ou annotée", "75 SRD", "50 SRD la 1re fois, 100 la 2e, 150 la 3e"],
                        ["Volée, avec déclaration de police", "75 SRD", "Aucune"],
                        ["Brûlée, avec attestation des pompiers", "75 SRD", "Aucune"],
                        ["Bon de retrait perdu", "5 SRD", "Aucune"],
                    ], [1]),
                    ("note", "Avec une dispense écrite du ministre, le prix et l'amende sont annulés."),
                ]),
                ("Règles pour la photo", [
                    ("ul", [
                        "Pas d'épaules nues, pas de haut blanc ou camouflage, pas d'uniforme.",
                        "Pas de lunettes. Les cheveux ne doivent pas couvrir le visage.",
                        "Expression neutre, tête droite et découverte, sauf si votre religion ou une raison médicale "
                        "impose de la couvrir.",
                    ]),
                ]),
                ("Ma carte est-elle prête ?", [
                    ("p", "Vérifiez en ligne sur " + IDCHK + " avec votre numéro de demande (aanvraagnummer) et votre "
                          "numéro d'identité. Burgerzaken ne publie pas de délai fixe."),
                    ("p", "Un traitement plus rapide (VIP) est possible en cas de maladie, avec une lettre d'un "
                          "spécialiste, ou pour d'autres raisons avec l'accord du chef de bureau."),
                ]),
                ("Bon à savoir", [
                    ("ul", [
                        "La carte est valable 10 ans. Demandez la nouvelle dans les 30 jours ouvrables avant "
                        "l'expiration.",
                        "Une carte valable est exigée pour demander un " + I("suriname-passport.html", "passeport")
                        + ", télécharger votre extrait en ligne et retirer un "
                        + I("suriname-driving-licence.html", "permis de conduire") + ".",
                        "Le bureau qui traite votre carte dépend de votre adresse.",
                    ]),
                ]),
            ],
            "faq": [
                ("Combien coûte la carte d'identité du Suriname ?",
                 "La première carte à 16 ans est gratuite. Une première carte à partir de 17 ans coûte 75 SRD plus "
                 "200 SRD d'amende, et un remplacement coûte 75 SRD."),
                ("Que faire si je perds ma carte d'identité ?",
                 "Demandez un remplacement à votre Bureau voor Burgerzaken avec une déclaration écrite de la perte. "
                 "Vous payez 75 SRD plus 75 SRD d'amende, qui augmente à chaque nouvelle perte. En cas de vol, "
                 "apportez la déclaration de police : il n'y a alors pas d'amende."),
                ("Comment savoir si ma carte est prête ?",
                 "Saisissez votre numéro de demande et votre numéro d'identité sur burgerzaken.gov.sr/apps/idkaart."),
                ("Combien de temps la carte d'identité est-elle valable ?", "Dix ans."),
                ("Les étrangers peuvent-ils obtenir une carte d'identité surinamaise ?",
                 "Oui. Les étrangers ayant un séjour à durée indéterminée ou un établissement, ou un document PSA, la "
                 "demandent avec leur passeport et les cachets requis."),
            ],
        },
        "pt": {
            "short_name": "Carteira de identidade",
            "title": "Carteira de identidade do Suriname: pedido, 2ª via e perda",
            "desc": "Carteira de identidade do Suriname (e-ID): grátis aos 16, depois SRD 75, multas por perda, o que levar, regras da foto e consulta.",
            "h1": "Carteira de identidade do Suriname",
            "sub": "A e-ID: a primeira via, a troca ou uma carteira perdida ou roubada.",
            "card": "Primeira e-ID aos 16, segunda via, perda ou roubo e consulta do pedido.",
            "meta": "Primeira grátis aos 16 · SRD 75",
            "short": "A primeira carteira aos 16 anos é <b>grátis</b>. A partir dos 17, a primeira custa SRD 75 mais "
                     "multa de SRD 200. A segunda via custa <b>SRD 75</b>; em caso de perda, soma-se uma multa que "
                     "aumenta a cada vez. O pedido é feito no Bureau voor Burgerzaken da área onde você mora.",
            "facts": [("Primeira aos 16", "Grátis"), ("Segunda via", "SRD 75"), ("Validade", "10 anos"),
                      ("Onde", "Bureau voor Burgerzaken")],
            "secs": [
                ("O que levar", [
                    ("h3", "Primeira carteira"),
                    ("ul", [
                        "Nascido no Suriname: o livro de família (familieboek) ou a certidão de nascimento.",
                        "Nascido no exterior: a certidão de nascimento com apostila ou legalização.",
                        "Naturalizado: certidão de nascimento, decisão de naturalização, passaporte original e a "
                        "carteira de estrangeiro anterior, se tiver.",
                        "Vá com um parente surinamês maior de idade (até o terceiro grau, como pai, mãe, avô, irmão, "
                        "tio ou tia) ou com seu representante legal, que comprove o parentesco com o livro de família, "
                        "certidões de nascimento ou árvore genealógica.",
                    ]),
                    ("h3", "Estrangeiros residentes"),
                    ("p", "Seu passaporte com os carimbos do Vreemdelingendienst, da Vreemdelingenregistratie e da "
                          "Burgerzaken, mais comprovante de residência por prazo indeterminado ou estabelecimento, ou "
                          "um " + I("psa-document-suriname.html", "documento PSA") + "."),
                    ("h3", "Segunda via"),
                    ("p", "Sua carteira antiga. Se não a tiver mais: uma declaração por escrito (perda), um boletim de "
                          "ocorrência (roubo) ou uma declaração dos bombeiros (incêndio)."),
                ]),
                ("Taxas", [
                    ("tbl", ["Situação", "Custo", "Multa"], [
                        ["Primeira carteira aos 16", "Grátis", "Nenhuma"],
                        ["Primeira carteira a partir dos 17", "SRD 75", "SRD 200"],
                        ["Troca de carteira antiga", "SRD 75", "Nenhuma"],
                        ["Alteração de dados pessoais", "SRD 75", "Nenhuma"],
                        ["Carteira perdida", "SRD 75", "SRD 75 na 1ª vez, 150 na 2ª, 225 na 3ª"],
                        ["Carteira danificada ou rabiscada", "SRD 75", "SRD 50 na 1ª vez, 100 na 2ª, 150 na 3ª"],
                        ["Roubada, com boletim de ocorrência", "SRD 75", "Nenhuma"],
                        ["Queimada, com declaração dos bombeiros", "SRD 75", "Nenhuma"],
                        ["Comprovante de retirada perdido", "SRD 5", "Nenhuma"],
                    ], [1]),
                    ("note", "Com dispensa por escrito do ministro, não se paga nem o custo nem a multa."),
                ]),
                ("Regras da foto", [
                    ("ul", [
                        "Sem ombros de fora, sem roupa branca ou camuflada e sem uniforme.",
                        "Sem óculos. O cabelo não pode cobrir o rosto.",
                        "Expressão neutra, cabeça reta e descoberta, a não ser que sua religião ou um motivo médico "
                        "exija cobri-la.",
                    ]),
                ]),
                ("Minha carteira está pronta?", [
                    ("p", "Consulte on-line em " + IDCHK + " com o número do pedido (aanvraagnummer) e o número de "
                          "identidade. A Burgerzaken não divulga um prazo fixo."),
                    ("p", "Um atendimento mais rápido (VIP) é possível em caso de doença, com carta de um especialista, "
                          "ou por outros motivos com a aprovação do chefe do escritório."),
                ]),
                ("Bom saber", [
                    ("ul", [
                        "A carteira vale 10 anos. Peça a nova nos 30 dias úteis antes do vencimento.",
                        "Você precisa de uma carteira válida para pedir o " + I("suriname-passport.html", "passaporte")
                        + ", baixar seu extrato pela internet e retirar a "
                        + I("suriname-driving-licence.html", "carteira de motorista") + ".",
                        "O escritório que cuida do seu pedido depende do seu endereço.",
                    ]),
                ]),
            ],
            "faq": [
                ("Quanto custa a carteira de identidade do Suriname?",
                 "A primeira aos 16 anos é grátis. A primeira a partir dos 17 custa SRD 75 mais multa de SRD 200, e a "
                 "segunda via custa SRD 75."),
                ("O que fazer se perdi minha carteira de identidade?",
                 "Peça a segunda via no seu Bureau voor Burgerzaken com uma declaração por escrito sobre a perda. Você "
                 "paga SRD 75 mais multa de SRD 75, que aumenta a cada nova perda. Se foi roubada, leve o boletim de "
                 "ocorrência: aí não há multa."),
                ("Como sei se minha carteira está pronta?",
                 "Digite o número do pedido e o número de identidade em burgerzaken.gov.sr/apps/idkaart."),
                ("Por quanto tempo vale a carteira de identidade?", "Dez anos."),
                ("Estrangeiros podem tirar a carteira de identidade do Suriname?",
                 "Sim. Estrangeiros com residência por prazo indeterminado ou estabelecimento, ou com documento PSA, "
                 "fazem o pedido com o passaporte e os carimbos exigidos."),
            ],
        },
    },
}

# ═════════════════════════════════════════════════════════════════════════════
# EXTRACTS AND CERTIFICATES
# ═════════════════════════════════════════════════════════════════════════════
_EXTRACT_TYPES = {
    "en": [["Uittreksel", "Proof that you are registered in the population register"],
           ["SZF uittreksel", "For the State Health Fund (SZF): shows you have lived at the same address for at least two years"],
           ["AOV uittreksel", "For the old-age pension fund (AOV): proves registration and nationality"],
           ["Rijbewijs uittreksel", "For a driving licence application"],
           ["Attestatie de vita", "Proof that you are alive, often asked for pensions paid from abroad"],
           ["Bewijs van inschrijving", "Proof of registration, with the date"],
           ["Burgerlijke staat", "Your marital status: unmarried, married, divorced or widowed"],
           ["Historische verklaring", "All your previous addresses, with dates"],
           ["Nationaliteitsverklaring", "Proof of Surinamese nationality"],
           ["Verklaring ex-Nederlanderschap", "Proof that you held Dutch nationality until 25 November 1975"],
           ["Vreemdelingen uittreksel", "For foreign residents: registration with the dates of registration and admission"]],
    "nl": [["Uittreksel", "Bewijs dat u ingeschreven staat in het bevolkingsregister"],
           ["SZF uittreksel", "Voor het Staatsziekenfonds: toont dat u minstens twee jaar op hetzelfde adres woont"],
           ["AOV uittreksel", "Voor het AOV-fonds: bewijs van inschrijving en nationaliteit"],
           ["Rijbewijs uittreksel", "Voor een rijbewijsaanvraag"],
           ["Attestatie de vita", "Bewijs dat u in leven bent, vaak gevraagd voor pensioenen uit het buitenland"],
           ["Bewijs van inschrijving", "Bewijs van inschrijving, met datum"],
           ["Burgerlijke staat", "Uw burgerlijke staat: ongehuwd, gehuwd, gescheiden of weduwe/weduwnaar"],
           ["Historische verklaring", "Al uw vorige adressen, met data"],
           ["Nationaliteitsverklaring", "Bewijs van de Surinaamse nationaliteit"],
           ["Verklaring ex-Nederlanderschap", "Bewijs dat u tot 25 november 1975 de Nederlandse nationaliteit had"],
           ["Vreemdelingen uittreksel", "Voor vreemdelingen: inschrijving met de data van inschrijving en toelating"]],
    "es": [["Uittreksel", "Prueba de que está inscrito en el registro de población"],
           ["SZF uittreksel", "Para el Fondo Estatal de Salud (SZF): muestra que vive en la misma dirección desde hace al menos dos años"],
           ["AOV uittreksel", "Para el fondo de pensión de vejez (AOV): prueba inscripción y nacionalidad"],
           ["Rijbewijs uittreksel", "Para solicitar la licencia de conducir"],
           ["Attestatie de vita", "Fe de vida, a menudo pedida para pensiones del extranjero"],
           ["Bewijs van inschrijving", "Constancia de inscripción, con la fecha"],
           ["Burgerlijke staat", "Su estado civil: soltero, casado, divorciado o viudo"],
           ["Historische verklaring", "Todas sus direcciones anteriores, con fechas"],
           ["Nationaliteitsverklaring", "Prueba de la nacionalidad surinamesa"],
           ["Verklaring ex-Nederlanderschap", "Prueba de que tuvo la nacionalidad neerlandesa hasta el 25 de noviembre de 1975"],
           ["Vreemdelingen uittreksel", "Para extranjeros residentes: inscripción con las fechas de inscripción y admisión"]],
    "zh": [["Uittreksel（户籍摘录）", "证明您已在人口登记册登记"],
           ["SZF uittreksel", "供国家医疗基金（SZF）使用：证明您在同一地址居住至少两年"],
           ["AOV uittreksel", "供养老金基金（AOV）使用：证明登记情况和国籍"],
           ["Rijbewijs uittreksel", "申请驾照时使用"],
           ["Attestatie de vita", "生存证明，领取国外养老金时常需要"],
           ["Bewijs van inschrijving", "登记证明，注明登记日期"],
           ["Burgerlijke staat", "婚姻状况证明：未婚、已婚、离婚或丧偶"],
           ["Historische verklaring", "以往所有住址及日期"],
           ["Nationaliteitsverklaring", "苏里南国籍证明"],
           ["Verklaring ex-Nederlanderschap", "证明您在1975年11月25日之前拥有荷兰国籍"],
           ["Vreemdelingen uittreksel", "外国居民用：登记信息及登记、准入日期"]],
    "fr": [["Uittreksel", "Preuve de votre inscription au registre de la population"],
           ["SZF uittreksel", "Pour la caisse publique d'assurance maladie (SZF) : montre que vous habitez à la même adresse depuis au moins deux ans"],
           ["AOV uittreksel", "Pour la caisse de retraite (AOV) : preuve d'inscription et de nationalité"],
           ["Rijbewijs uittreksel", "Pour une demande de permis de conduire"],
           ["Attestatie de vita", "Certificat de vie, souvent demandé pour les retraites versées depuis l'étranger"],
           ["Bewijs van inschrijving", "Preuve d'inscription, avec la date"],
           ["Burgerlijke staat", "Votre état civil : célibataire, marié, divorcé ou veuf"],
           ["Historische verklaring", "Toutes vos adresses précédentes, avec les dates"],
           ["Nationaliteitsverklaring", "Preuve de la nationalité surinamaise"],
           ["Verklaring ex-Nederlanderschap", "Preuve que vous aviez la nationalité néerlandaise jusqu'au 25 novembre 1975"],
           ["Vreemdelingen uittreksel", "Pour les étrangers résidents : inscription avec les dates d'inscription et d'admission"]],
    "pt": [["Uittreksel", "Comprova que você está registrado no registro populacional"],
           ["SZF uittreksel", "Para o Fundo Estatal de Saúde (SZF): mostra que você mora no mesmo endereço há pelo menos dois anos"],
           ["AOV uittreksel", "Para o fundo de aposentadoria (AOV): comprova registro e nacionalidade"],
           ["Rijbewijs uittreksel", "Para o pedido da carteira de motorista"],
           ["Attestatie de vita", "Prova de vida, muito pedida para aposentadorias pagas do exterior"],
           ["Bewijs van inschrijving", "Comprovante de registro, com a data"],
           ["Burgerlijke staat", "Seu estado civil: solteiro, casado, divorciado ou viúvo"],
           ["Historische verklaring", "Todos os seus endereços anteriores, com datas"],
           ["Nationaliteitsverklaring", "Comprova a nacionalidade surinamesa"],
           ["Verklaring ex-Nederlanderschap", "Comprova que você teve a nacionalidade holandesa até 25 de novembro de 1975"],
           ["Vreemdelingen uittreksel", "Para estrangeiros residentes: registro com as datas de inscrição e admissão"]],
}

EXTRACTS = {
    "key": "extracts", "file": "suriname-extracts-certificates.html", "icon": "extract",
    "kw": "uittreksel uitreksel uittreksels gba bevolkingsregister nationaliteitsverklaring geboorteakte huwelijksakte "
          "overlijdensakte akte akten burgerlijke staat attestatie de vita szf aov familieboek stamboom legalisatie "
          "legaliseren apostille vertaling beedigde vertaler extract birth certificate certificado acte",
    "sources": SRC_BZ + [("Bevolkingsregister", BZ + "/bevolkingsregister/soorten-documenten"),
                         ("Akten", BZ + "/akten/procedure_aanvraag_akte"),
                         ("Digitale ID", "https://digitale-id.gov.sr/")],
    "t": {
        "en": {
            "short_name": "Extracts and certificates",
            "title": "Uittreksel, Birth Certificate and Declarations in Suriname",
            "desc": "Which uittreksel you need for the SZF, AOV, a bank or a licence, what it costs (SRD 25), birth and marriage certificates and legalisation.",
            "h1": "Extracts and Certificates",
            "sub": "Uittreksels, declarations and civil certificates from Burgerzaken.",
            "card": "Uittreksel, nationality and marital status, birth and marriage certificates.",
            "meta": "SRD 25 to 50 · free online",
            "llms": "which uittreksel or declaration you need (SZF, AOV, licence, nationality), fees, birth and marriage certificates, legalisation.",
            "short": "Extracts from the population register cost <b>SRD 25</b> at any Bureau voor Burgerzaken; bring "
                     "your ID card. Adults with a digital ID can download their extract and nationality declaration as a "
                     "free PDF. Birth, marriage and death certificates cost <b>SRD 50</b> and are ready three days after "
                     "you apply.",
            "facts": [("Extract", "SRD 25"), ("Certificate (akte)", "SRD 50"), ("Certificate ready in", "3 days"),
                      ("Legalisation", "SRD 200")],
            "secs": [
                ("Which extract do you need?", [
                    ("tbl", ["Document", "What it is for"], _EXTRACT_TYPES["en"]),
                    ("note", "Ask for the document by its Dutch name: that is the name on the form."),
                ]),
                ("How to get one", [
                    ("ul", [
                        "At the population register (bevolkingsregister) of any Bureau voor Burgerzaken. Bring your ID "
                        "card; for a child, also the family book. Foreign residents bring their passport and their "
                        "admission or settlement decision.",
                        "Online: adults with a digital ID (" + DIGID + ") can download their uittreksel and nationality "
                        "declaration as a free PDF, any time. The PDF has a QR code that banks and other offices can "
                        "check.",
                    ]),
                ]),
                ("Birth, marriage and death certificates", [
                    ("ol", [
                        "Ask for a request form at any Bureau voor Burgerzaken.",
                        "Hand it in at Paramaribo-Flora, counter 11, Mr. J. Lachmonstraat 170.",
                        "The certificate is ready three days later. Collect it at counters 1 and 2 at the back of the "
                        "building, by appointment through counter 11.",
                    ]),
                    ("tbl", ["Document", "Cost"], [
                        ["Birth, recognition, marriage, divorce or death certificate (akte)", "SRD 50"],
                        ["Proof (bewijs van) birth, marriage, divorce or death", "SRD 50"],
                        ["Declarations (nationality, AOV, foreigners, historical)", "SRD 50"],
                        ["Extracts and proof of nationality or marital status", "SRD 25"],
                        ["Family book (familieboek)", "SRD 250"],
                        ["Family tree (stamboom), per page", "SRD 500"],
                    ], [1]),
                    ("note", "Fees as set by Staatsbesluit of 9 September 2026 (SB 2026 no. 93)."),
                ]),
                ("Using a document abroad", [
                    ("p", "Burgerzaken legalises documents, including passports and ID cards, for SRD 200 each (a family "
                          "book also SRD 200). For use in the Netherlands and other countries, a Surinamese document "
                          "also needs legalisation or an apostille from the Ministry of Justice and Police."),
                    ("p", "Need a sworn translation? Burgerzaken publishes the "
                          + X(TRANSL, "list of sworn translators and interpreters") + "."),
                ]),
                ("From abroad", [
                    ("p", "Surinamese embassies and consulates can request documents from Burgerzaken for you. If you "
                          "are applying for a " + I("psa-document-suriname.html", "PSA document") + ", you can buy the "
                          "Surinamese certificates you need inside the PSA application."),
                ]),
            ],
            "faq": [
                ("How much does an uittreksel cost in Suriname?",
                 "SRD 25 per document at a Bureau voor Burgerzaken. Adults with a digital ID can download their "
                 "uittreksel for free."),
                ("Can I get my uittreksel online?",
                 "Yes, if you are 18 or older and have a digital ID: you download the uittreksel and the nationality "
                 "declaration as a PDF with a QR code."),
                ("How long does a birth certificate take?",
                 "Three days after you hand in the request at Paramaribo-Flora. It costs SRD 50."),
                ("Which extract does the SZF want?",
                 "The SZF uittreksel, which shows you have been registered at the same address for at least two "
                 "years."),
                ("How do I use a Surinamese document in the Netherlands?",
                 "Have it legalised or apostilled by the Ministry of Justice and Police, and get a sworn translation "
                 "if it is not in Dutch."),
            ],
        },
        "nl": {
            "short_name": "Uittreksels en aktes",
            "title": "Uittreksel, geboorteakte en verklaringen aanvragen in Suriname",
            "desc": "Welk uittreksel u nodig hebt voor SZF, AOV, bank of rijbewijs, wat het kost (SRD 25), geboorte- en huwelijksaktes en legalisatie.",
            "h1": "Uittreksels en aktes",
            "sub": "Uittreksels, verklaringen en aktes van de Burgerlijke Stand.",
            "card": "Uittreksel, nationaliteit en burgerlijke staat, geboorte- en huwelijksakte.",
            "meta": "SRD 25 tot 50 · gratis online",
            "short": "Uittreksels uit het bevolkingsregister kosten <b>SRD 25</b> bij elk Bureau voor Burgerzaken; neem "
                     "uw ID-kaart mee. Volwassenen met een digitale ID downloaden hun uittreksel en "
                     "nationaliteitsverklaring gratis als pdf. Geboorte-, huwelijks- en overlijdensaktes kosten "
                     "<b>SRD 50</b> en liggen drie dagen na de aanvraag klaar.",
            "facts": [("Uittreksel", "SRD 25"), ("Akte", "SRD 50"), ("Akte klaar in", "3 dagen"),
                      ("Legalisatie", "SRD 200")],
            "secs": [
                ("Welk uittreksel hebt u nodig?", [
                    ("tbl", ["Document", "Waarvoor"], _EXTRACT_TYPES["nl"]),
                    ("note", "Vraag het document met deze naam aan: zo staat het op het formulier."),
                ]),
                ("Zo krijgt u het", [
                    ("ul", [
                        "Bij het bevolkingsregister van elk Bureau voor Burgerzaken. Neem uw ID-kaart mee; voor een "
                        "kind ook het familieboek. Vreemdelingen nemen hun paspoort en de beschikking tot toelating of "
                        "vestiging mee.",
                        "Online: volwassenen met een digitale ID (" + DIGID + ") downloaden hun uittreksel en "
                        "nationaliteitsverklaring gratis als pdf, op elk moment. De pdf heeft een QR-code die banken "
                        "en andere instanties kunnen controleren.",
                    ]),
                ]),
                ("Geboorte-, huwelijks- en overlijdensaktes", [
                    ("ol", [
                        "Vraag een aanvraagformulier bij een willekeurig Bureau voor Burgerzaken.",
                        "Lever het in bij Paramaribo-Flora, loket 11, Mr. J. Lachmonstraat 170.",
                        "De akte ligt drie dagen later klaar. Afhalen bij loket 1 en 2 achter in het gebouw, op "
                        "afspraak via loket 11.",
                    ]),
                    ("tbl", ["Document", "Kosten"], [
                        ["Akte van geboorte, erkenning, huwelijk, echtscheiding of overlijden", "SRD 50"],
                        ["Bewijs van geboorte, huwelijk, echtscheiding of overlijden", "SRD 50"],
                        ["Verklaringen (nationaliteit, AOV, vreemdelingen, historisch)", "SRD 50"],
                        ["Uittreksels en bewijs van nationaliteit of burgerlijke staat", "SRD 25"],
                        ["Familieboek", "SRD 250"],
                        ["Stamboom, per pagina", "SRD 500"],
                    ], [1]),
                    ("note", "Tarieven volgens Staatsbesluit van 9 september 2026 (SB 2026 no. 93)."),
                ]),
                ("Een document in het buitenland gebruiken", [
                    ("p", "Burgerzaken legaliseert documenten, ook paspoorten en ID-kaarten, voor SRD 200 per stuk (een "
                          "familieboek ook SRD 200). Voor gebruik in Nederland en andere landen heeft een Surinaams "
                          "document daarnaast legalisatie of een apostille van het ministerie van Justitie en Politie "
                          "nodig."),
                    ("p", "Een beëdigde vertaling nodig? Burgerzaken publiceert de "
                          + X(TRANSL, "lijst van beëdigde vertalers en tolken") + "."),
                ]),
                ("Vanuit het buitenland", [
                    ("p", "Surinaamse ambassades en consulaten kunnen documenten voor u opvragen bij Burgerzaken. Vraagt u "
                          "een " + I("psa-document-suriname.html", "PSA-document") + " aan, dan kunt u de Surinaamse "
                          "aktes die u nodig hebt in de PSA-aanvraag kopen."),
                ]),
            ],
            "faq": [
                ("Wat kost een uittreksel in Suriname?",
                 "SRD 25 per document bij een Bureau voor Burgerzaken. Volwassenen met een digitale ID downloaden hun "
                 "uittreksel gratis."),
                ("Kan ik mijn uittreksel online krijgen?",
                 "Ja, als u 18 jaar of ouder bent en een digitale ID hebt: u downloadt het uittreksel en de "
                 "nationaliteitsverklaring als pdf met QR-code."),
                ("Hoe lang duurt een geboorteakte?",
                 "Drie dagen nadat u de aanvraag bij Paramaribo-Flora hebt ingeleverd. Het kost SRD 50."),
                ("Welk uittreksel wil het SZF?",
                 "Het SZF-uittreksel, waaruit blijkt dat u minstens twee jaar op hetzelfde adres ingeschreven staat."),
                ("Hoe gebruik ik een Surinaams document in Nederland?",
                 "Laat het legaliseren of apostilleren door het ministerie van Justitie en Politie, en laat het "
                 "beëdigd vertalen als het niet in het Nederlands is."),
            ],
        },
        "es": {
            "short_name": "Extractos y actas",
            "title": "Extracto (uittreksel) y acta de nacimiento en Surinam",
            "desc": "Qué extracto (uittreksel) pide el SZF, la AOV, el banco o la licencia, su costo (SRD 25), actas de nacimiento y matrimonio, legalización.",
            "h1": "Extractos y actas",
            "sub": "Extractos, declaraciones y actas del registro civil de Burgerzaken.",
            "card": "Extracto, nacionalidad y estado civil, actas de nacimiento y matrimonio.",
            "meta": "SRD 25 a 50 · gratis en línea",
            "short": "Los extractos del registro de población cuestan <b>SRD 25</b> en cualquier Bureau voor Burgerzaken; "
                     "lleve su cédula. Los adultos con identidad digital descargan su extracto y su declaración de "
                     "nacionalidad gratis en PDF. Las actas de nacimiento, matrimonio y defunción cuestan "
                     "<b>SRD 50</b> y están listas tres días después de la solicitud.",
            "facts": [("Extracto", "SRD 25"), ("Acta", "SRD 50"), ("Acta lista en", "3 días"),
                      ("Legalización", "SRD 200")],
            "secs": [
                ("¿Qué extracto necesita?", [
                    ("tbl", ["Documento", "Para qué sirve"], _EXTRACT_TYPES["es"]),
                    ("note", "Pida el documento por su nombre en neerlandés: así figura en el formulario."),
                ]),
                ("Cómo obtenerlo", [
                    ("ul", [
                        "En el registro de población (bevolkingsregister) de cualquier Bureau voor Burgerzaken. Lleve "
                        "su cédula; para un niño, también el libro de familia. Los extranjeros llevan su pasaporte y "
                        "la resolución de admisión o establecimiento.",
                        "En línea: los adultos con identidad digital (" + DIGID + ") descargan su extracto y su "
                        "declaración de nacionalidad gratis en PDF, a cualquier hora. El PDF lleva un código QR que "
                        "bancos y otras oficinas pueden verificar.",
                    ]),
                ]),
                ("Actas de nacimiento, matrimonio y defunción", [
                    ("ol", [
                        "Pida un formulario de solicitud en cualquier Bureau voor Burgerzaken.",
                        "Entréguelo en Paramaribo-Flora, ventanilla 11, Mr. J. Lachmonstraat 170.",
                        "El acta está lista tres días después. Se retira en las ventanillas 1 y 2, al fondo del "
                        "edificio, con cita pedida en la ventanilla 11.",
                    ]),
                    ("tbl", ["Documento", "Costo"], [
                        ["Acta de nacimiento, reconocimiento, matrimonio, divorcio o defunción", "SRD 50"],
                        ["Constancia (bewijs van) de nacimiento, matrimonio, divorcio o defunción", "SRD 50"],
                        ["Declaraciones (nacionalidad, AOV, extranjeros, histórica)", "SRD 50"],
                        ["Extractos y prueba de nacionalidad o estado civil", "SRD 25"],
                        ["Libro de familia (familieboek)", "SRD 250"],
                        ["Árbol genealógico (stamboom), por página", "SRD 500"],
                    ], [1]),
                    ("note", "Tarifas según el decreto del 9 de septiembre de 2026 (SB 2026 no. 93)."),
                ]),
                ("Usar un documento en el extranjero", [
                    ("p", "Burgerzaken legaliza documentos, incluidos pasaportes y cédulas, por SRD 200 cada uno (el libro "
                          "de familia también SRD 200). Para usarlo en los Países Bajos y otros países, un documento "
                          "surinamés además necesita legalización o apostilla del Ministerio de Justicia y Policía."),
                    ("p", "¿Necesita una traducción jurada? Burgerzaken publica la "
                          + X(TRANSL, "lista de traductores e intérpretes jurados") + "."),
                ]),
                ("Desde el extranjero", [
                    ("p", "Las embajadas y consulados de Surinam pueden pedir documentos a Burgerzaken por usted. Si "
                          "solicita un " + I("psa-document-suriname.html", "documento PSA") + ", puede comprar las "
                          "actas surinamesas que necesita dentro de la solicitud PSA."),
                ]),
            ],
            "faq": [
                ("¿Cuánto cuesta un extracto (uittreksel) en Surinam?",
                 "SRD 25 por documento en un Bureau voor Burgerzaken. Los adultos con identidad digital lo descargan "
                 "gratis."),
                ("¿Puedo obtener mi extracto en línea?",
                 "Sí, si tiene 18 años o más y una identidad digital: descarga el extracto y la declaración de "
                 "nacionalidad en PDF con código QR."),
                ("¿Cuánto tarda un acta de nacimiento?",
                 "Tres días después de entregar la solicitud en Paramaribo-Flora. Cuesta SRD 50."),
                ("¿Qué extracto pide el SZF?",
                 "El SZF uittreksel, que muestra que está inscrito en la misma dirección desde hace al menos dos "
                 "años."),
                ("¿Cómo uso un documento surinamés en los Países Bajos?",
                 "Hágalo legalizar o apostillar por el Ministerio de Justicia y Policía, y pida una traducción "
                 "jurada si no está en neerlandés."),
            ],
        },
        "zh": {
            "short_name": "户籍摘录与证书",
            "title": "苏里南户籍摘录（uittreksel）、出生证明及各类证明",
            "desc": "SZF、AOV、银行或驾照需要哪种户籍摘录（uittreksel），费用（SRD 25），如何办理出生或结婚证书以及如何认证。",
            "h1": "户籍摘录与证书",
            "sub": "民政局出具的户籍摘录、各类证明和民事证书。",
            "card": "户籍摘录、国籍和婚姻状况证明、出生和结婚证书。",
            "meta": "SRD 25至50 · 网上免费",
            "short": "人口登记册摘录在任何 Bureau voor Burgerzaken 办理，每份 <b>SRD 25</b>，须携带身份证。持有数字身份的成年人可"
                     "免费下载 PDF 版户籍摘录和国籍证明。出生、结婚和死亡证书每份 <b>SRD 50</b>，申请后三天可取。",
            "facts": [("户籍摘录", "SRD 25"), ("证书（akte）", "SRD 50"), ("证书办理", "3天"),
                      ("认证", "SRD 200")],
            "secs": [
                ("您需要哪种摘录？", [
                    ("tbl", ["文件", "用途"], _EXTRACT_TYPES["zh"]),
                    ("note", "请用荷兰语名称申请，表格上就是这样写的。"),
                ]),
                ("办理方法", [
                    ("ul", [
                        "在任何 Bureau voor Burgerzaken 的人口登记处（bevolkingsregister）办理。携带身份证；为儿童办理还需家庭簿。外国居民须带护照及准入或定居决定书。",
                        "网上办理：持有数字身份（" + DIGID + "）的成年人可随时免费下载 PDF 版户籍摘录和国籍证明。PDF 带有二维码，银行和其他机构可以核验。",
                    ]),
                ]),
                ("出生、结婚和死亡证书", [
                    ("ol", [
                        "在任何 Bureau voor Burgerzaken 领取申请表。",
                        "交到 Paramaribo-Flora 办事处11号窗口（Mr. J. Lachmonstraat 170）。",
                        "三天后可取。凭在11号窗口预约的时间，到大楼后部1号和2号窗口领取。",
                    ]),
                    ("tbl", ["文件", "费用"], [
                        ["出生、认领、结婚、离婚或死亡证书（akte）", "SRD 50"],
                        ["出生、结婚、离婚或死亡证明（bewijs van）", "SRD 50"],
                        ["各类声明（国籍、AOV、外国人、历史）", "SRD 50"],
                        ["户籍摘录及国籍或婚姻状况证明", "SRD 25"],
                        ["家庭簿（familieboek）", "SRD 250"],
                        ["家谱（stamboom），每页", "SRD 500"],
                    ], [1]),
                    ("note", "收费依据2026年9月9日国家法令（SB 2026 no. 93）。"),
                ]),
                ("在国外使用文件", [
                    ("p", "民政局可认证文件（包括护照和身份证），每份 SRD 200（家庭簿同为 SRD 200）。在荷兰及其他国家使用时，苏里南文件还须经司法和警察部认证或加附海牙认证（apostille）。"),
                    ("p", "需要宣誓翻译？民政局公布了" + X(TRANSL, "宣誓翻译和口译员名单") + "。"),
                ]),
                ("在国外办理", [
                    ("p", "苏里南驻外使领馆可以代您向民政局调取文件。申请" + I("psa-document-suriname.html", "PSA 证件")
                          + "时，可以在 PSA 申请系统中直接购买所需的苏里南证书。"),
                ]),
            ],
            "faq": [
                ("在苏里南办户籍摘录多少钱？", "在 Bureau voor Burgerzaken 每份 SRD 25。持有数字身份的成年人可免费下载。"),
                ("户籍摘录可以网上办吗？", "可以。年满18岁并拥有数字身份者，可下载带二维码的 PDF 版户籍摘录和国籍证明。"),
                ("出生证明要多久？", "在 Paramaribo-Flora 交件后三天。费用 SRD 50。"),
                ("SZF 要哪种摘录？", "SZF uittreksel，用于证明您在同一地址登记至少两年。"),
                ("苏里南文件如何在荷兰使用？", "须经司法和警察部认证或加附海牙认证；如非荷兰语，还需宣誓翻译。"),
            ],
        },
        "fr": {
            "short_name": "Extraits et actes",
            "title": "Extrait (uittreksel) et acte de naissance au Suriname",
            "desc": "Quel extrait (uittreksel) pour le SZF, l'AOV, la banque ou le permis, son prix (25 SRD), actes de naissance et de mariage, légalisation.",
            "h1": "Extraits et actes",
            "sub": "Extraits, déclarations et actes d'état civil de Burgerzaken.",
            "card": "Extrait, nationalité et état civil, actes de naissance et de mariage.",
            "meta": "25 à 50 SRD · gratuit en ligne",
            "short": "Les extraits du registre de la population coûtent <b>25 SRD</b> dans tout Bureau voor Burgerzaken ; "
                     "apportez votre carte d'identité. Les adultes ayant une identité numérique téléchargent "
                     "gratuitement leur extrait et leur déclaration de nationalité en PDF. Les actes de naissance, de "
                     "mariage et de décès coûtent <b>50 SRD</b> et sont prêts trois jours après la demande.",
            "facts": [("Extrait", "25 SRD"), ("Acte", "50 SRD"), ("Acte prêt en", "3 jours"),
                      ("Légalisation", "200 SRD")],
            "secs": [
                ("Quel extrait vous faut-il ?", [
                    ("tbl", ["Document", "À quoi il sert"], _EXTRACT_TYPES["fr"]),
                    ("note", "Demandez le document par son nom néerlandais : c'est celui du formulaire."),
                ]),
                ("Comment l'obtenir", [
                    ("ul", [
                        "Au registre de la population (bevolkingsregister) de n'importe quel Bureau voor Burgerzaken. "
                        "Apportez votre carte d'identité ; pour un enfant, aussi le livret de famille. Les étrangers "
                        "apportent leur passeport et la décision d'admission ou d'établissement.",
                        "En ligne : les adultes ayant une identité numérique (" + DIGID + ") téléchargent gratuitement "
                        "leur extrait et leur déclaration de nationalité en PDF, à toute heure. Le PDF porte un code "
                        "QR que les banques et autres services peuvent vérifier.",
                    ]),
                ]),
                ("Actes de naissance, de mariage et de décès", [
                    ("ol", [
                        "Demandez un formulaire dans n'importe quel Bureau voor Burgerzaken.",
                        "Déposez-le à Paramaribo-Flora, guichet 11, Mr. J. Lachmonstraat 170.",
                        "L'acte est prêt trois jours plus tard. Retrait aux guichets 1 et 2, au fond du bâtiment, sur "
                        "rendez-vous pris au guichet 11.",
                    ]),
                    ("tbl", ["Document", "Prix"], [
                        ["Acte de naissance, de reconnaissance, de mariage, de divorce ou de décès", "50 SRD"],
                        ["Attestation (bewijs van) de naissance, mariage, divorce ou décès", "50 SRD"],
                        ["Déclarations (nationalité, AOV, étrangers, historique)", "50 SRD"],
                        ["Extraits et preuve de nationalité ou d'état civil", "25 SRD"],
                        ["Livret de famille (familieboek)", "250 SRD"],
                        ["Arbre généalogique (stamboom), par page", "500 SRD"],
                    ], [1]),
                    ("note", "Tarifs fixés par l'arrêté du 9 septembre 2026 (SB 2026 no. 93)."),
                ]),
                ("Utiliser un document à l'étranger", [
                    ("p", "Burgerzaken légalise les documents, y compris passeports et cartes d'identité, pour 200 SRD "
                          "chacun (livret de famille : 200 SRD aussi). Pour les Pays-Bas et d'autres pays, un document "
                          "surinamais doit en plus être légalisé ou apostillé par le ministère de la Justice et de la "
                          "Police."),
                    ("p", "Besoin d'une traduction assermentée ? Burgerzaken publie la "
                          + X(TRANSL, "liste des traducteurs et interprètes assermentés") + "."),
                ]),
                ("Depuis l'étranger", [
                    ("p", "Les ambassades et consulats du Suriname peuvent demander des documents à Burgerzaken pour vous. "
                          "Si vous demandez un " + I("psa-document-suriname.html", "document PSA") + ", vous pouvez "
                          "acheter les actes surinamais nécessaires directement dans la demande PSA."),
                ]),
            ],
            "faq": [
                ("Combien coûte un extrait (uittreksel) au Suriname ?",
                 "25 SRD par document dans un Bureau voor Burgerzaken. Les adultes ayant une identité numérique le "
                 "téléchargent gratuitement."),
                ("Puis-je obtenir mon extrait en ligne ?",
                 "Oui, si vous avez 18 ans ou plus et une identité numérique : vous téléchargez l'extrait et la "
                 "déclaration de nationalité en PDF avec code QR."),
                ("Quel délai pour un acte de naissance ?",
                 "Trois jours après le dépôt de la demande à Paramaribo-Flora. Il coûte 50 SRD."),
                ("Quel extrait demande le SZF ?",
                 "Le SZF uittreksel, qui montre que vous êtes inscrit à la même adresse depuis au moins deux ans."),
                ("Comment utiliser un document surinamais aux Pays-Bas ?",
                 "Faites-le légaliser ou apostiller par le ministère de la Justice et de la Police, et faites-le "
                 "traduire par un traducteur assermenté s'il n'est pas en néerlandais."),
            ],
        },
        "pt": {
            "short_name": "Extratos e certidões",
            "title": "Extrato (uittreksel) e certidão de nascimento no Suriname",
            "desc": "Qual extrato (uittreksel) o SZF, a AOV, o banco ou a carteira pedem, quanto custa (SRD 25), certidões de nascimento e casamento.",
            "h1": "Extratos e certidões",
            "sub": "Extratos, declarações e certidões do registro civil da Burgerzaken.",
            "card": "Extrato, nacionalidade e estado civil, certidões de nascimento e casamento.",
            "meta": "SRD 25 a 50 · grátis on-line",
            "short": "Os extratos do registro populacional custam <b>SRD 25</b> em qualquer Bureau voor Burgerzaken; leve "
                     "sua carteira de identidade. Adultos com identidade digital baixam o extrato e a declaração de "
                     "nacionalidade de graça em PDF. As certidões de nascimento, casamento e óbito custam "
                     "<b>SRD 50</b> e ficam prontas três dias depois do pedido.",
            "facts": [("Extrato", "SRD 25"), ("Certidão", "SRD 50"), ("Certidão pronta em", "3 dias"),
                      ("Legalização", "SRD 200")],
            "secs": [
                ("Qual extrato você precisa?", [
                    ("tbl", ["Documento", "Para que serve"], _EXTRACT_TYPES["pt"]),
                    ("note", "Peça o documento pelo nome em holandês: é assim que aparece no formulário."),
                ]),
                ("Como tirar", [
                    ("ul", [
                        "No registro populacional (bevolkingsregister) de qualquer Bureau voor Burgerzaken. Leve sua "
                        "carteira de identidade; para criança, também o livro de família. Estrangeiros levam o "
                        "passaporte e a decisão de admissão ou estabelecimento.",
                        "On-line: adultos com identidade digital (" + DIGID + ") baixam o extrato e a declaração de "
                        "nacionalidade de graça em PDF, a qualquer hora. O PDF tem um QR code que bancos e outros "
                        "órgãos podem conferir.",
                    ]),
                ]),
                ("Certidões de nascimento, casamento e óbito", [
                    ("ol", [
                        "Peça um formulário em qualquer Bureau voor Burgerzaken.",
                        "Entregue em Paramaribo-Flora, guichê 11, Mr. J. Lachmonstraat 170.",
                        "A certidão fica pronta três dias depois. Retire nos guichês 1 e 2, nos fundos do prédio, com "
                        "horário marcado no guichê 11.",
                    ]),
                    ("tbl", ["Documento", "Custo"], [
                        ["Certidão de nascimento, reconhecimento, casamento, divórcio ou óbito", "SRD 50"],
                        ["Comprovante (bewijs van) de nascimento, casamento, divórcio ou óbito", "SRD 50"],
                        ["Declarações (nacionalidade, AOV, estrangeiros, histórica)", "SRD 50"],
                        ["Extratos e comprovante de nacionalidade ou estado civil", "SRD 25"],
                        ["Livro de família (familieboek)", "SRD 250"],
                        ["Árvore genealógica (stamboom), por página", "SRD 500"],
                    ], [1]),
                    ("note", "Taxas conforme decreto de 9 de setembro de 2026 (SB 2026 no. 93)."),
                ]),
                ("Usar um documento no exterior", [
                    ("p", "A Burgerzaken legaliza documentos, inclusive passaportes e carteiras de identidade, por "
                          "SRD 200 cada (o livro de família também SRD 200). Para uso nos Países Baixos e em outros "
                          "países, o documento surinamês ainda precisa de legalização ou apostila do Ministério da "
                          "Justiça e Polícia."),
                    ("p", "Precisa de tradução juramentada? A Burgerzaken publica a "
                          + X(TRANSL, "lista de tradutores e intérpretes juramentados") + "."),
                ]),
                ("Do exterior", [
                    ("p", "Embaixadas e consulados do Suriname podem pedir documentos à Burgerzaken por você. Se você vai "
                          "pedir o " + I("psa-document-suriname.html", "documento PSA") + ", pode comprar as certidões "
                          "surinamesas necessárias dentro do próprio pedido PSA."),
                ]),
            ],
            "faq": [
                ("Quanto custa um extrato (uittreksel) no Suriname?",
                 "SRD 25 por documento em um Bureau voor Burgerzaken. Adultos com identidade digital baixam de graça."),
                ("Posso tirar meu extrato pela internet?",
                 "Sim, se você tem 18 anos ou mais e identidade digital: baixa o extrato e a declaração de "
                 "nacionalidade em PDF com QR code."),
                ("Quanto tempo demora a certidão de nascimento?",
                 "Três dias depois de entregar o pedido em Paramaribo-Flora. Custa SRD 50."),
                ("Qual extrato o SZF pede?",
                 "O SZF uittreksel, que mostra que você está registrado no mesmo endereço há pelo menos dois anos."),
                ("Como uso um documento surinamês nos Países Baixos?",
                 "Faça a legalização ou apostila no Ministério da Justiça e Polícia e uma tradução juramentada se não "
                 "estiver em holandês."),
            ],
        },
    },
}

# ═════════════════════════════════════════════════════════════════════════════
# DRIVING LICENCE
# ═════════════════════════════════════════════════════════════════════════════
LICENCE = {
    "key": "licence", "file": "suriname-driving-licence.html", "icon": "licence",
    "kw": "rijbewijs rijbewijzen verlengen vernieuwen duplicaat internationaal rijbewijs rijbewijzen.gov.sr kps "
          "afdeling rijbewijzen nieuwe haven gooding rijschool theorie examen praktijk driving licence license "
          "licencia de conducir permis de conduire carteira de motorista",
    "sources": [("rijbewijzen.gov.sr", "https://rijbewijzen.gov.sr/"),
                ("KPS (politie.sr)", "https://politie.sr/"),
                ("Bevolkingsregister", BZ + "/bevolkingsregister/soorten-documenten")],
    "t": {
        "en": {
            "short_name": "Driving licence",
            "title": "Driving Licence in Suriname: Renew Online or Get Your First",
            "desc": "Renew or replace a Surinamese driving licence online at rijbewijzen.gov.sr, get an international licence or your first one: steps and e-ID.",
            "h1": "Surinamese Driving Licence",
            "sub": "Renewals, duplicates and international licences are online. First licences go through a driving school.",
            "card": "Renewal, duplicate, international licence and your first licence.",
            "meta": "Online at rijbewijzen.gov.sr",
            "llms": "renewing, replacing or getting a first Surinamese driving licence: the online portal, driving schools, extract and e-ID.",
            "short": "Since 4 August 2025, renewals, duplicates and international licences are handled <b>only online</b> "
                     "at " + RB + "; the counters no longer accept paper. For a first licence you register through a "
                     "driving school. You need a <b>valid e-ID card</b> to collect your licence.",
            "facts": [("Renew or replace", "Online only"), ("Issued by", "Police (KPS)"),
                      ("First licence", "Via a driving school"), ("To collect", "Valid e-ID card")],
            "secs": [
                ("Renew, replace or get an international licence", [
                    ("ol", [
                        "Go to " + RB + ", the police portal for driving licences.",
                        "Choose renewal, duplicate or international licence and follow the steps. Have your licence "
                        "and ID card at hand.",
                        "The portal shows the current fees and how and when you receive your licence.",
                    ]),
                    ("p", "The international driving licence is only valid outside Suriname, together with your "
                          "Surinamese licence."),
                    ("note", "We could not confirm the current fees from an official source, so we do not print them "
                             "here. Check them in the portal."),
                ]),
                ("Your first licence", [
                    ("ol", [
                        "Register with a driving school of your choice. The school enters you in the police system.",
                        "When your instructor says you are ready, you get an email with a link to pick a date and time "
                        "for the exam.",
                        "The theory exam is on a computer. Every candidate gets their own set of questions from a bank "
                        "of more than 500, and sees the result straight away. If you fail, you can book a new exam "
                        "after two weeks.",
                        "Then the practical exam, with a police examiner who records the result on a tablet.",
                        "Passed? You get a link to choose a time to collect your licence.",
                    ]),
                ]),
                ("What you need from Burgerzaken", [
                    ("ul", [
                        "A driving licence extract (rijbewijs uittreksel), SRD 25 at any Bureau voor Burgerzaken. See "
                        + I("suriname-extracts-certificates.html", "Extracts and certificates") + ".",
                        "A valid e-ID card. Without it you cannot collect your licence, so sort out your "
                        + I("suriname-id-card.html", "ID card") + " first.",
                    ]),
                ]),
                ("The office", [
                    ("p", "Driving licences are issued by the Afdeling Rijbewijzen of the Suriname Police (KPS), at the "
                          "Herman E. Gooding police station (formerly Nieuwe Haven) on Havenlaan Zuid, Paramaribo. "
                          "Start in the portal: paper applications are no longer taken at the counter."),
                ]),
                ("Visiting Suriname?", [
                    ("p", "A foreign driving licence is valid for 14 days after you arrive. After that you need an "
                          "international driving permit together with your own licence. Rules of the road and live "
                          "traffic are in " + I("on-the-road.html", "Driving &amp; Traffic") + "."),
                ]),
            ],
            "faq": [
                ("Can I renew my Surinamese driving licence online?",
                 "Yes. Since 4 August 2025 renewals, duplicates and international licences are only handled online, "
                 "at rijbewijzen.gov.sr."),
                ("How much does it cost to renew a driving licence?",
                 "The portal lists the current fees. We could not confirm an official amount, so we do not print one "
                 "here."),
                ("How do I get my first driving licence in Suriname?",
                 "Register with a driving school. You take a computer theory exam and a practical exam with a police "
                 "examiner, and book both through links you receive by email."),
                ("Why can't I collect my driving licence?",
                 "You need a valid e-ID card to collect it. Renew your ID card first if it has expired."),
                ("Can I drive in Suriname with a foreign licence?",
                 "For 14 days after arrival. After that you need an international driving permit as well."),
            ],
        },
        "nl": {
            "short_name": "Rijbewijs",
            "title": "Rijbewijs in Suriname: online verlengen of uw eerste halen",
            "desc": "Surinaams rijbewijs online verlengen of vervangen via rijbewijzen.gov.sr, internationaal rijbewijs of uw eerste halen: stappen en e-ID.",
            "h1": "Surinaams rijbewijs",
            "sub": "Verlenging, duplicaat en internationaal rijbewijs gaan online. Een eerste rijbewijs gaat via een rijschool.",
            "card": "Verlenging, duplicaat, internationaal rijbewijs en uw eerste rijbewijs.",
            "meta": "Online via rijbewijzen.gov.sr",
            "short": "Sinds 4 augustus 2025 gaan verlenging, duplicaat en internationaal rijbewijs <b>alleen online</b> "
                     "via " + RB + "; aan het loket worden geen papieren meer aangenomen. Voor een eerste rijbewijs "
                     "schrijft u zich in via een rijschool. U hebt een <b>geldige e-ID-kaart</b> nodig om uw rijbewijs "
                     "af te halen.",
            "facts": [("Verlengen of vervangen", "Alleen online"), ("Uitgegeven door", "Politie (KPS)"),
                      ("Eerste rijbewijs", "Via een rijschool"), ("Afhalen", "Geldige e-ID-kaart")],
            "secs": [
                ("Verlengen, duplicaat of internationaal rijbewijs", [
                    ("ol", [
                        "Ga naar " + RB + ", het portaal van de politie voor rijbewijzen.",
                        "Kies verlenging, duplicaat of internationaal rijbewijs en volg de stappen. Houd uw rijbewijs "
                        "en ID-kaart bij de hand.",
                        "Het portaal toont de actuele kosten en hoe en wanneer u uw rijbewijs krijgt.",
                    ]),
                    ("p", "Het internationaal rijbewijs is alleen geldig buiten Suriname, samen met uw Surinaams "
                          "rijbewijs."),
                    ("note", "We konden de actuele kosten niet uit een officiële bron bevestigen, dus we noemen ze hier "
                             "niet. Kijk in het portaal."),
                ]),
                ("Uw eerste rijbewijs", [
                    ("ol", [
                        "Schrijf u in bij een rijschool naar keuze. De rijschool zet u in het systeem van de politie.",
                        "Vindt uw instructeur u klaar, dan krijgt u een e-mail met een link om datum en tijd voor het "
                        "examen te kiezen.",
                        "Het theorie-examen is op de computer. Elke kandidaat krijgt eigen vragen uit een bank van meer "
                        "dan 500 en ziet de uitslag meteen. Gezakt? Na twee weken kunt u opnieuw boeken.",
                        "Dan het praktijkexamen, met een examinator van de politie die de uitslag op een tablet "
                        "vastlegt.",
                        "Geslaagd? U krijgt een link om een tijd te kiezen om uw rijbewijs af te halen.",
                    ]),
                ]),
                ("Wat u nodig hebt van Burgerzaken", [
                    ("ul", [
                        "Een rijbewijs-uittreksel, SRD 25 bij elk Bureau voor Burgerzaken. Zie "
                        + I("suriname-extracts-certificates.html", "Uittreksels en aktes") + ".",
                        "Een geldige e-ID-kaart. Zonder die kunt u uw rijbewijs niet afhalen, dus regel eerst uw "
                        + I("suriname-id-card.html", "ID-kaart") + ".",
                    ]),
                ]),
                ("Het kantoor", [
                    ("p", "Rijbewijzen worden uitgegeven door de Afdeling Rijbewijzen van het Korps Politie Suriname "
                          "(KPS), op politiebureau Herman E. Gooding (voorheen Nieuwe Haven) aan de Havenlaan Zuid, "
                          "Paramaribo. Begin in het portaal: papieren aanvragen worden aan het loket niet meer "
                          "aangenomen."),
                ]),
                ("Op bezoek in Suriname?", [
                    ("p", "Een buitenlands rijbewijs is 14 dagen na aankomst geldig. Daarna hebt u een internationaal "
                          "rijbewijs nodig, samen met uw eigen rijbewijs. Verkeersregels en live verkeer staan bij "
                          + I("on-the-road.html", "Rijden en verkeer") + "."),
                ]),
            ],
            "faq": [
                ("Kan ik mijn Surinaams rijbewijs online verlengen?",
                 "Ja. Sinds 4 augustus 2025 gaan verlenging, duplicaat en internationaal rijbewijs alleen online, via "
                 "rijbewijzen.gov.sr."),
                ("Wat kost het verlengen van een rijbewijs?",
                 "Het portaal toont de actuele kosten. We konden geen officieel bedrag bevestigen, dus we noemen het "
                 "hier niet."),
                ("Hoe haal ik mijn eerste rijbewijs in Suriname?",
                 "Schrijf u in bij een rijschool. U doet een theorie-examen op de computer en een praktijkexamen bij "
                 "een examinator van de politie, en boekt beide via links die u per e-mail krijgt."),
                ("Waarom kan ik mijn rijbewijs niet afhalen?",
                 "U hebt een geldige e-ID-kaart nodig om het af te halen. Verleng eerst uw ID-kaart als die verlopen "
                 "is."),
                ("Mag ik in Suriname rijden met een buitenlands rijbewijs?",
                 "Tot 14 dagen na aankomst. Daarna hebt u ook een internationaal rijbewijs nodig."),
            ],
        },
        "es": {
            "short_name": "Licencia de conducir",
            "title": "Licencia de conducir en Surinam: renovar en línea o sacarla",
            "desc": "Renovar o reponer la licencia de Surinam en rijbewijzen.gov.sr, pedir la internacional o sacar la primera: pasos, extracto y e-ID.",
            "h1": "Licencia de conducir de Surinam",
            "sub": "Renovaciones, duplicados y licencias internacionales se tramitan en línea. La primera, con una autoescuela.",
            "card": "Renovación, duplicado, licencia internacional y su primera licencia.",
            "meta": "En línea en rijbewijzen.gov.sr",
            "short": "Desde el 4 de agosto de 2025, renovaciones, duplicados y licencias internacionales se tramitan "
                     "<b>solo en línea</b> en " + RB + "; las ventanillas ya no aceptan papeles. Para la primera "
                     "licencia se inscribe a través de una autoescuela. Necesita una <b>cédula e-ID vigente</b> para "
                     "retirar la licencia.",
            "facts": [("Renovar o reponer", "Solo en línea"), ("Emitida por", "Policía (KPS)"),
                      ("Primera licencia", "Con una autoescuela"), ("Para retirarla", "Cédula e-ID vigente")],
            "secs": [
                ("Renovar, reponer o pedir la licencia internacional", [
                    ("ol", [
                        "Entre en " + RB + ", el portal de la policía para licencias.",
                        "Elija renovación, duplicado o licencia internacional y siga los pasos. Tenga a mano su "
                        "licencia y su cédula.",
                        "El portal muestra las tarifas vigentes y cómo y cuándo recibe la licencia.",
                    ]),
                    ("p", "La licencia internacional solo vale fuera de Surinam, junto con su licencia surinamesa."),
                    ("note", "No pudimos confirmar las tarifas vigentes en una fuente oficial, por eso no las "
                             "publicamos. Consúltelas en el portal."),
                ]),
                ("Su primera licencia", [
                    ("ol", [
                        "Inscríbase en la autoescuela que prefiera. La escuela lo registra en el sistema de la policía.",
                        "Cuando su instructor lo considere listo, recibe un correo con un enlace para elegir fecha y "
                        "hora del examen.",
                        "El examen teórico es en computadora. Cada candidato recibe sus propias preguntas de un banco "
                        "de más de 500 y ve el resultado al instante. Si no aprueba, puede reservar otro examen a las "
                        "dos semanas.",
                        "Luego el examen práctico, con un examinador de la policía que registra el resultado en una "
                        "tableta.",
                        "¿Aprobó? Recibe un enlace para elegir la hora de retiro de su licencia.",
                    ]),
                ]),
                ("Lo que necesita de Burgerzaken", [
                    ("ul", [
                        "Un extracto para licencia (rijbewijs uittreksel), SRD 25 en cualquier Bureau voor "
                        "Burgerzaken. Vea " + I("suriname-extracts-certificates.html", "Extractos y actas") + ".",
                        "Una cédula e-ID vigente. Sin ella no puede retirar la licencia, así que primero ponga al día "
                        "su " + I("suriname-id-card.html", "cédula de identidad") + ".",
                    ]),
                ]),
                ("La oficina", [
                    ("p", "Las licencias las emite la Afdeling Rijbewijzen de la Policía de Surinam (KPS), en la "
                          "comisaría Herman E. Gooding (antes Nieuwe Haven), Havenlaan Zuid, Paramaribo. Empiece en el "
                          "portal: en la ventanilla ya no se aceptan solicitudes en papel."),
                ]),
                ("¿De visita en Surinam?", [
                    ("p", "Una licencia extranjera vale 14 días desde su llegada. Después necesita un permiso "
                          "internacional junto con su propia licencia. Normas y tráfico en vivo en "
                          + I("on-the-road.html", "Conducir y tráfico") + "."),
                ]),
            ],
            "faq": [
                ("¿Puedo renovar mi licencia de Surinam en línea?",
                 "Sí. Desde el 4 de agosto de 2025, renovaciones, duplicados y licencias internacionales se tramitan "
                 "solo en línea, en rijbewijzen.gov.sr."),
                ("¿Cuánto cuesta renovar la licencia?",
                 "El portal muestra las tarifas vigentes. No pudimos confirmar un monto oficial, por eso no lo "
                 "publicamos."),
                ("¿Cómo saco mi primera licencia en Surinam?",
                 "Inscríbase en una autoescuela. Hará un examen teórico en computadora y uno práctico con un "
                 "examinador de la policía, y reserva ambos con enlaces que recibe por correo."),
                ("¿Por qué no puedo retirar mi licencia?",
                 "Necesita una cédula e-ID vigente para retirarla. Si está vencida, renueve primero la cédula."),
                ("¿Puedo conducir en Surinam con una licencia extranjera?",
                 "Durante 14 días desde su llegada. Después necesita también un permiso internacional."),
            ],
        },
        "zh": {
            "short_name": "驾照",
            "title": "苏里南驾照：网上换证或考取第一本驾照",
            "desc": "在 rijbewijzen.gov.sr 网上换发或补办苏里南驾照、申请国际驾照，或通过驾校考取第一本驾照：步骤、户籍摘录和 e-ID。",
            "h1": "苏里南驾照",
            "sub": "换证、补证和国际驾照均在网上办理；第一本驾照通过驾校报考。",
            "card": "换证、补证、国际驾照和第一本驾照。",
            "meta": "在 rijbewijzen.gov.sr 网上办理",
            "short": "自2025年8月4日起，换证、补证和国际驾照<b>只能在网上</b>通过 " + RB + " 办理，窗口不再接收纸质材料。"
                     "考第一本驾照须通过驾校报名。领取驾照时须持<b>有效的 e-ID 身份证</b>。",
            "facts": [("换证或补证", "仅限网上"), ("签发机构", "警察局（KPS）"),
                      ("第一本驾照", "通过驾校"), ("领取时", "有效 e-ID 身份证")],
            "secs": [
                ("换证、补证或申请国际驾照", [
                    ("ol", [
                        "登录 " + RB + "，这是警方的驾照办理网站。",
                        "选择换证、补证或国际驾照，按步骤操作。请准备好驾照和身份证。",
                        "网站上列有现行收费以及领取驾照的方式和时间。",
                    ]),
                    ("p", "国际驾照只在苏里南境外有效，且须与苏里南驾照一起使用。"),
                    ("note", "我们未能从官方来源核实现行收费，因此这里不列出金额。请以网站为准。"),
                ]),
                ("考取第一本驾照", [
                    ("ol", [
                        "在您选择的驾校报名，驾校会把您录入警方系统。",
                        "教练认为您可以考试时，您会收到一封电子邮件，内含选择考试日期和时间的链接。",
                        "理论考试在电脑上进行。每位考生从500多道题的题库中抽取各自的题目，当场看到成绩。不及格可在两周后重新预约。",
                        "之后是路考，由警方考官在平板电脑上记录结果。",
                        "考试通过后，您会收到一个链接，用来选择领取驾照的时间。",
                    ]),
                ]),
                ("需要从民政局办理的文件", [
                    ("ul", [
                        "驾照用户籍摘录（rijbewijs uittreksel），在任何 Bureau voor Burgerzaken 办理，SRD 25。请参阅"
                        + I("suriname-extracts-certificates.html", "户籍摘录与证书") + "。",
                        "有效的 e-ID 身份证。没有它无法领取驾照，请先办好" + I("suriname-id-card.html", "身份证") + "。",
                    ]),
                ]),
                ("办理机构", [
                    ("p", "驾照由苏里南警察局（KPS）驾照科（Afdeling Rijbewijzen）签发，地点在帕拉马里博 Havenlaan Zuid 的 Herman E. Gooding 警察局（原 Nieuwe Haven 警察局）。请先通过网站办理：窗口已不再受理纸质申请。"),
                ]),
                ("来苏里南旅游？", [
                    ("p", "外国驾照在入境后14天内有效。此后须同时持有国际驾照和本国驾照。交通规则和实时路况见"
                          + I("on-the-road.html", "驾车与交通") + "。"),
                ]),
            ],
            "faq": [
                ("苏里南驾照可以网上换证吗？", "可以。自2025年8月4日起，换证、补证和国际驾照只能在 rijbewijzen.gov.sr 网上办理。"),
                ("换驾照要多少钱？", "网站上列有现行收费。我们未能核实官方金额，因此这里不列出。"),
                ("在苏里南怎样考第一本驾照？", "在驾校报名。须通过电脑理论考试和警方考官主持的路考，两项考试都通过电子邮件中的链接预约。"),
                ("为什么领不了驾照？", "领取驾照须持有效的 e-ID 身份证。如身份证已过期，请先换发。"),
                ("可以用外国驾照在苏里南开车吗？", "入境后14天内可以。此后还须持有国际驾照。"),
            ],
        },
        "fr": {
            "short_name": "Permis de conduire",
            "title": "Permis de conduire au Suriname : renouveler en ligne",
            "desc": "Renouveler ou remplacer le permis surinamais sur rijbewijzen.gov.sr, permis international ou premier permis : étapes, extrait, e-ID.",
            "h1": "Permis de conduire du Suriname",
            "sub": "Renouvellement, duplicata et permis international se font en ligne. Le premier permis passe par une auto-école.",
            "card": "Renouvellement, duplicata, permis international et premier permis.",
            "meta": "En ligne sur rijbewijzen.gov.sr",
            "short": "Depuis le 4 août 2025, renouvellements, duplicatas et permis internationaux se font <b>uniquement en "
                     "ligne</b> sur " + RB + " ; les guichets n'acceptent plus de papiers. Pour un premier permis, "
                     "vous vous inscrivez par une auto-école. Il vous faut une <b>carte e-ID valable</b> pour retirer "
                     "votre permis.",
            "facts": [("Renouveler ou remplacer", "En ligne uniquement"), ("Délivré par", "Police (KPS)"),
                      ("Premier permis", "Par une auto-école"), ("Pour le retirer", "Carte e-ID valable")],
            "secs": [
                ("Renouvellement, duplicata ou permis international", [
                    ("ol", [
                        "Allez sur " + RB + ", le portail de la police pour les permis.",
                        "Choisissez renouvellement, duplicata ou permis international et suivez les étapes. Gardez "
                        "votre permis et votre carte d'identité à portée de main.",
                        "Le portail indique les tarifs en vigueur et comment et quand vous recevez votre permis.",
                    ]),
                    ("p", "Le permis international n'est valable qu'en dehors du Suriname, avec votre permis "
                          "surinamais."),
                    ("note", "Nous n'avons pas pu confirmer les tarifs actuels auprès d'une source officielle : nous ne "
                             "les indiquons donc pas. Consultez le portail."),
                ]),
                ("Votre premier permis", [
                    ("ol", [
                        "Inscrivez-vous dans l'auto-école de votre choix. Elle vous enregistre dans le système de la "
                        "police.",
                        "Quand votre moniteur vous juge prêt, vous recevez un e-mail avec un lien pour choisir la date "
                        "et l'heure de l'examen.",
                        "L'examen théorique se passe sur ordinateur. Chaque candidat reçoit ses propres questions, "
                        "tirées d'une banque de plus de 500, et voit le résultat aussitôt. En cas d'échec, vous pouvez "
                        "réserver un nouvel examen après deux semaines.",
                        "Puis l'examen pratique, avec un examinateur de la police qui note le résultat sur une "
                        "tablette.",
                        "Reçu ? Vous recevez un lien pour choisir l'heure de retrait de votre permis.",
                    ]),
                ]),
                ("Ce qu'il vous faut de Burgerzaken", [
                    ("ul", [
                        "Un extrait pour permis (rijbewijs uittreksel), 25 SRD dans tout Bureau voor Burgerzaken. "
                        "Voir " + I("suriname-extracts-certificates.html", "Extraits et actes") + ".",
                        "Une carte e-ID valable. Sans elle, vous ne pouvez pas retirer votre permis : mettez d'abord "
                        "votre " + I("suriname-id-card.html", "carte d'identité") + " à jour.",
                    ]),
                ]),
                ("Le bureau", [
                    ("p", "Les permis sont délivrés par l'Afdeling Rijbewijzen de la police du Suriname (KPS), au "
                          "commissariat Herman E. Gooding (ex-Nieuwe Haven), Havenlaan Zuid, Paramaribo. Commencez "
                          "par le portail : les demandes papier ne sont plus acceptées au guichet."),
                ]),
                ("En visite au Suriname ?", [
                    ("p", "Un permis étranger est valable 14 jours après votre arrivée. Ensuite, il faut un permis "
                          "international avec votre propre permis. Code de la route et trafic en direct dans "
                          + I("on-the-road.html", "Conduite et circulation") + "."),
                ]),
            ],
            "faq": [
                ("Puis-je renouveler mon permis surinamais en ligne ?",
                 "Oui. Depuis le 4 août 2025, renouvellements, duplicatas et permis internationaux se font uniquement "
                 "en ligne, sur rijbewijzen.gov.sr."),
                ("Combien coûte le renouvellement du permis ?",
                 "Le portail indique les tarifs en vigueur. Nous n'avons pas pu confirmer de montant officiel, donc "
                 "nous ne l'indiquons pas."),
                ("Comment passer mon premier permis au Suriname ?",
                 "Inscrivez-vous dans une auto-école. Vous passez un examen théorique sur ordinateur et un examen "
                 "pratique avec un examinateur de la police, réservés tous deux par des liens reçus par e-mail."),
                ("Pourquoi ne puis-je pas retirer mon permis ?",
                 "Il faut une carte e-ID valable pour le retirer. Renouvelez d'abord votre carte d'identité si elle "
                 "a expiré."),
                ("Puis-je conduire au Suriname avec un permis étranger ?",
                 "Pendant 14 jours après votre arrivée. Ensuite, il faut aussi un permis international."),
            ],
        },
        "pt": {
            "short_name": "Carteira de motorista",
            "title": "Carteira de motorista no Suriname: renovar on-line",
            "desc": "Renovar ou tirar 2ª via da carteira de motorista do Suriname em rijbewijzen.gov.sr, a internacional ou a primeira: passos e e-ID.",
            "h1": "Carteira de motorista do Suriname",
            "sub": "Renovação, segunda via e carteira internacional são on-line. A primeira é pela autoescola.",
            "card": "Renovação, segunda via, carteira internacional e a primeira carteira.",
            "meta": "On-line em rijbewijzen.gov.sr",
            "short": "Desde 4 de agosto de 2025, renovação, segunda via e carteira internacional são feitas <b>só "
                     "on-line</b>, em " + RB + "; o balcão não aceita mais papéis. Para a primeira carteira, você se "
                     "inscreve por uma autoescola. Você precisa de uma <b>e-ID válida</b> para retirar a carteira.",
            "facts": [("Renovar ou segunda via", "Só on-line"), ("Emitida por", "Polícia (KPS)"),
                      ("Primeira carteira", "Pela autoescola"), ("Para retirar", "e-ID válida")],
            "secs": [
                ("Renovação, segunda via ou carteira internacional", [
                    ("ol", [
                        "Acesse " + RB + ", o portal da polícia para carteiras de motorista.",
                        "Escolha renovação, segunda via ou carteira internacional e siga os passos. Tenha à mão sua "
                        "carteira de motorista e sua carteira de identidade.",
                        "O portal mostra as taxas atuais e como e quando você recebe a carteira.",
                    ]),
                    ("p", "A carteira internacional só vale fora do Suriname, junto com a carteira surinamesa."),
                    ("note", "Não conseguimos confirmar as taxas atuais em uma fonte oficial, por isso não as "
                             "publicamos. Confira no portal."),
                ]),
                ("Sua primeira carteira", [
                    ("ol", [
                        "Matricule-se na autoescola que preferir. A escola cadastra você no sistema da polícia.",
                        "Quando o instrutor achar que você está pronto, você recebe um e-mail com um link para escolher "
                        "data e horário da prova.",
                        "A prova teórica é no computador. Cada candidato recebe suas próprias perguntas, tiradas de um "
                        "banco de mais de 500, e vê o resultado na hora. Se reprovar, pode marcar outra prova depois de "
                        "duas semanas.",
                        "Depois vem a prova prática, com um examinador da polícia que registra o resultado num tablet.",
                        "Aprovado? Você recebe um link para escolher o horário de retirada da carteira.",
                    ]),
                ]),
                ("O que você precisa da Burgerzaken", [
                    ("ul", [
                        "Um extrato para carteira de motorista (rijbewijs uittreksel), SRD 25 em qualquer Bureau voor "
                        "Burgerzaken. Veja " + I("suriname-extracts-certificates.html", "Extratos e certidões") + ".",
                        "Uma e-ID válida. Sem ela você não retira a carteira, então regularize primeiro sua "
                        + I("suriname-id-card.html", "carteira de identidade") + ".",
                    ]),
                ]),
                ("O escritório", [
                    ("p", "As carteiras são emitidas pela Afdeling Rijbewijzen da Polícia do Suriname (KPS), na "
                          "delegacia Herman E. Gooding (antiga Nieuwe Haven), Havenlaan Zuid, Paramaribo. Comece pelo "
                          "portal: o balcão não aceita mais pedidos em papel."),
                ]),
                ("Visitando o Suriname?", [
                    ("p", "A carteira estrangeira vale 14 dias depois da chegada. Depois disso, você precisa da "
                          "permissão internacional junto com sua própria carteira. Regras e trânsito ao vivo em "
                          + I("on-the-road.html", "Dirigir e trânsito") + "."),
                ]),
            ],
            "faq": [
                ("Posso renovar minha carteira de motorista do Suriname on-line?",
                 "Sim. Desde 4 de agosto de 2025, renovação, segunda via e carteira internacional são feitas só "
                 "on-line, em rijbewijzen.gov.sr."),
                ("Quanto custa renovar a carteira de motorista?",
                 "O portal mostra as taxas atuais. Não conseguimos confirmar um valor oficial, por isso não o "
                 "publicamos."),
                ("Como tiro minha primeira carteira de motorista no Suriname?",
                 "Matricule-se em uma autoescola. Você faz uma prova teórica no computador e uma prática com um "
                 "examinador da polícia, marcando as duas por links recebidos por e-mail."),
                ("Por que não consigo retirar minha carteira?",
                 "É preciso uma e-ID válida para retirar. Se a sua venceu, renove a carteira de identidade primeiro."),
                ("Posso dirigir no Suriname com carteira estrangeira?",
                 "Por 14 dias depois da chegada. Depois disso, precisa também da permissão internacional."),
            ],
        },
    },
}

# ═════════════════════════════════════════════════════════════════════════════
# PSA DOCUMENT (Persons of Surinamese Origin)
# ═════════════════════════════════════════════════════════════════════════════
_PSA_FEES = {
    "en": (["", "Europe", "Outside Europe"],
           [["Application or renewal, 18 and over", "€120", "US$130"],
            ["Application or renewal, under 18", "€70", "US$80"],
            ["Replacement (lost or damaged), any age", "€120", "US$130"]]),
    "nl": (["", "Europa", "Buiten Europa"],
           [["Aanvraag of vernieuwing, 18 jaar en ouder", "€120", "US$130"],
            ["Aanvraag of vernieuwing, jonger dan 18", "€70", "US$80"],
            ["Vervanging (verloren of beschadigd), elke leeftijd", "€120", "US$130"]]),
    "es": (["", "Europa", "Fuera de Europa"],
           [["Solicitud o renovación, 18 años o más", "€120", "US$130"],
            ["Solicitud o renovación, menores de 18", "€70", "US$80"],
            ["Reposición (perdido o dañado), cualquier edad", "€120", "US$130"]]),
    "zh": (["", "欧洲", "欧洲以外"],
           [["申请或续期，18岁及以上", "€120", "US$130"],
            ["申请或续期，18岁以下", "€70", "US$80"],
            ["补发（丢失或损坏），不分年龄", "€120", "US$130"]]),
    "fr": (["", "Europe", "Hors Europe"],
           [["Demande ou renouvellement, 18 ans et +", "120 €", "130 US$"],
            ["Demande ou renouvellement, moins de 18 ans", "70 €", "80 US$"],
            ["Remplacement (perte ou dommage), tout âge", "120 €", "130 US$"]]),
    "pt": (["", "Europa", "Fora da Europa"],
           [["Pedido ou renovação, 18 anos ou mais", "€120", "US$130"],
            ["Pedido ou renovação, menores de 18", "€70", "US$80"],
            ["Substituição (perda ou dano), qualquer idade", "€120", "US$130"]]),
}

PSA_DOC = {
    "key": "psa", "file": "psa-document-suriname.html", "icon": "psa",
    "kw": "psa psa-document psa document psa kaart psa-kaart persoon personen van surinaamse afkomst diaspora "
          "aanvragen vernieuwen kosten psa.gov.sr entry fee visum zonder visum surinamers nederland",
    "sources": [("gov.sr: Personen van Surinaamse Afkomst",
                 "https://gov.sr/ministeries/ministerie-van-buitenlandse-zaken-internationale-handel-samenwerking/personen-van-surinaamse-afkomst-psa/"),
                ("psa.gov.sr", "https://psa.gov.sr/"),
                ("Burgerzaken: PSA-registratie", BZ + "/vreemdelingen-registratie/psa-document")],
    "t": {
        "en": {
            "short_name": "PSA document",
            "title": "PSA Document Suriname: Who Qualifies, Cost and How to Apply",
            "desc": "The PSA document for people of Surinamese origin: five years without visa or entry fee, work without a permit. Who qualifies, €120 / US$130.",
            "h1": "PSA Document",
            "sub": "For people of Surinamese origin who do not hold Surinamese nationality.",
            "card": "For people of Surinamese origin abroad: no visa or entry fee for five years.",
            "meta": "€120 / US$130 · 2 to 4 weeks",
            "llms": "the PSA document for people of Surinamese origin: who qualifies, rights, documents, fees (€120 / US$130), online application.",
            "short": "Born in Suriname, or a parent or grandparent of Surinamese descent? Then you can apply online at "
                     + PSA + ". It costs <b>€120</b> for adults in Europe (US$130 elsewhere) and gives you five years "
                     "without a visa or entry fee. You receive a digital document by email and WhatsApp in <b>2 to 4 "
                     "weeks</b>.",
            "facts": [("Adults in Europe", "€120"), ("Adults elsewhere", "US$130"), ("Waiting time", "2 to 4 weeks"),
                      ("Valid for", "5 years")],
            "secs": [
                ("Who can apply", [
                    ("p", "You do not hold Surinamese nationality, and one of these applies:"),
                    ("ul", [
                        "You were born in Suriname (except children of foreign parents who were in Suriname "
                        "temporarily, for example for diplomatic service or study).",
                        "You were born abroad and at least one parent is of Surinamese descent.",
                        "You were born abroad and at least one grandparent is of Surinamese descent.",
                        "You are the husband or wife of a person of Surinamese descent, married under Surinamese civil "
                        "law, without a right of your own.",
                        "You are a minor child of a person with PSA status.",
                    ]),
                ]),
                ("What it gives you", [
                    ("ul", [
                        "No visa and no entry fee for five years. You still travel on your own passport.",
                        "Stay up to six months in a row, extendable by six months: twelve months in total.",
                        "Work in Suriname without the work permit foreigners need.",
                        "Once registered in Suriname, you can apply for a Surinamese "
                        + I("suriname-id-card.html", "ID card") + ".",
                    ]),
                ]),
                ("What you need", [
                    ("ul", [
                        "A recent studio passport photo as a JPG: face and both ears visible, no hat or sunglasses, no "
                        "selfie.",
                        "A copy of the photo page of your passport.",
                        "Your birth certificate. Born in Suriname: your Surinamese birth certificate, which you can "
                        "buy inside the application. Born abroad: with an apostille or legalisation, plus a translation "
                        "into Dutch or English if needed.",
                        "Born abroad: the birth certificate of your parent born in Suriname. Via a grandparent: the "
                        "grandparent's birth certificate and your parent's.",
                        "Spouses: a civil status extract showing the marriage, under three months old, with an "
                        "apostille.",
                        "Children: legalised proof of parental authority or guardianship, and a copy of the parent's "
                        "passport.",
                    ]),
                ]),
                ("How to apply", [
                    ("ol", [
                        "Scan all documents before you start, and apostille any certificate not issued in Suriname.",
                        "Apply at " + PSA + ". Each person fills in their own application.",
                        "Pay online in the application. Payment at the consulate in Amsterdam or at the Central Bank "
                        "is no longer possible (since 9 June 2025).",
                        "You receive the digital PSA document by email and WhatsApp. It works offline on your phone "
                        "and has a QR code for checks.",
                    ]),
                ]),
                ("Fees", [
                    ("tbl", _PSA_FEES["en"][0], _PSA_FEES["en"][1], [1, 2]),
                    ("note", "Fees as published by the Ministry of Foreign Affairs (page updated February 2026)."),
                ]),
                ("Renewal and moving to Suriname", [
                    ("ul", [
                        "Renew online from three months before the expiry date, with a new application, the documents "
                        "and the fee. Old plastic PSA cards stay valid until they expire; at renewal you get the digital "
                        "version.",
                        "Lost it? Let the ministry know by email or WhatsApp (473648) and apply again; the fee is due "
                        "again.",
                        "Settling in Suriname? Register with the Vreemdelingenregistratie of Burgerzaken, Mr. J. "
                        "Lachmonstraat 170, Paramaribo, with your passport, PSA document, birth certificate and a "
                        "recent civil status extract from your last country of residence (with apostille), plus proof "
                        "of deregistration if you have one.",
                    ]),
                ]),
            ],
            "faq": [
                ("Who can get a PSA document?",
                 "People without Surinamese nationality who were born in Suriname, or who have a parent or grandparent "
                 "of Surinamese descent, plus their spouse and minor children."),
                ("How much does a PSA document cost?",
                 "€120 for adults and €70 for children in Europe; US$130 and US$80 elsewhere. Replacing a lost or "
                 "damaged document costs €120 or US$130 at any age."),
                ("How long does a PSA application take?",
                 "Two to four weeks. You receive a digital document by email and WhatsApp."),
                ("Do I still pay the Suriname entry fee with a PSA document?",
                 "No. For five years from issue you need no visa and no entry fee, but you still travel on your own "
                 "passport."),
                ("Can I work in Suriname with a PSA document?",
                 "Yes, without the work permit foreigners need."),
            ],
        },
        "nl": {
            "short_name": "PSA-document",
            "title": "PSA-document aanvragen: wie, kosten en hoe het werkt",
            "desc": "Het PSA-document voor personen van Surinaamse afkomst: vijf jaar zonder visum of entry fee, werken zonder vergunning. Wie, €120 / US$130.",
            "h1": "PSA-document",
            "sub": "Voor personen van Surinaamse afkomst zonder de Surinaamse nationaliteit.",
            "card": "Voor Surinamers in het buitenland: vijf jaar zonder visum of entry fee.",
            "meta": "€120 / US$130 · 2 tot 4 weken",
            "short": "In Suriname geboren, of een ouder of grootouder van Surinaamse afkomst? Dan vraagt u online aan via "
                     + PSA + ". Het kost <b>€120</b> voor volwassenen in Europa (elders US$130) en geeft u vijf jaar "
                     "zonder visum of entry fee. U krijgt een digitaal document per e-mail en WhatsApp binnen <b>2 tot "
                     "4 weken</b>.",
            "facts": [("Volwassenen in Europa", "€120"), ("Volwassenen elders", "US$130"),
                      ("Wachttijd", "2 tot 4 weken"), ("Geldig", "5 jaar")],
            "secs": [
                ("Wie kan aanvragen", [
                    ("p", "U hebt niet de Surinaamse nationaliteit, en een van deze situaties geldt:"),
                    ("ul", [
                        "U bent in Suriname geboren (behalve kinderen van buitenlandse ouders die tijdelijk in Suriname "
                        "waren, bijvoorbeeld voor diplomatieke dienst of studie).",
                        "U bent in het buitenland geboren en minstens één ouder is van Surinaamse afkomst.",
                        "U bent in het buitenland geboren en minstens één grootouder is van Surinaamse afkomst.",
                        "U bent de echtgenoot of echtgenote van een persoon van Surinaamse afkomst, getrouwd volgens "
                        "het Surinaams Burgerlijk Wetboek, zonder eigen recht.",
                        "U bent een minderjarig kind van een persoon met PSA-status.",
                    ]),
                ]),
                ("Wat het u geeft", [
                    ("ul", [
                        "Vijf jaar geen visum en geen entry fee. U reist nog steeds met uw eigen paspoort.",
                        "Tot zes maanden aaneengesloten verblijf, te verlengen met zes maanden: twaalf maanden in "
                        "totaal.",
                        "Werken in Suriname zonder de werkvergunning die vreemdelingen nodig hebben.",
                        "Na inschrijving in Suriname kunt u een Surinaamse " + I("suriname-id-card.html", "ID-kaart")
                        + " aanvragen.",
                    ]),
                ]),
                ("Wat u nodig hebt", [
                    ("ul", [
                        "Een recente pasfoto van een fotostudio als JPG: gezicht en beide oren zichtbaar, geen hoofddeksel "
                        "of zonnebril, geen selfie.",
                        "Een kopie van de fotopagina van uw paspoort.",
                        "Uw geboorteakte. In Suriname geboren: uw Surinaamse geboorteakte, die u in de aanvraag kunt "
                        "kopen. In het buitenland geboren: met apostille of legalisatie, plus een vertaling in het "
                        "Nederlands of Engels als dat nodig is.",
                        "In het buitenland geboren: de geboorteakte van uw ouder die in Suriname is geboren. Via een "
                        "grootouder: de geboorteakte van de grootouder en die van uw ouder.",
                        "Echtgenoten: een uittreksel burgerlijke staat waarop het huwelijk staat, niet ouder dan drie "
                        "maanden, met apostille.",
                        "Kinderen: gelegaliseerd bewijs van gezag of voogdij, en een kopie van het paspoort van de "
                        "ouder.",
                    ]),
                ]),
                ("Zo vraagt u aan", [
                    ("ol", [
                        "Scan alle documenten voordat u begint, en laat elke akte die niet in Suriname is afgegeven "
                        "apostilleren.",
                        "Vraag aan via " + PSA + ". Iedere persoon vult een eigen aanvraag in.",
                        "Betaal online in de aanvraag. Betalen bij het consulaat in Amsterdam of bij de Centrale Bank "
                        "kan niet meer (sinds 9 juni 2025).",
                        "U ontvangt het digitale PSA-document per e-mail en WhatsApp. Het werkt offline op uw telefoon "
                        "en heeft een QR-code voor controle.",
                    ]),
                ]),
                ("Kosten", [
                    ("tbl", _PSA_FEES["nl"][0], _PSA_FEES["nl"][1], [1, 2]),
                    ("note", "Tarieven zoals gepubliceerd door het ministerie van Buitenlandse Zaken (pagina bijgewerkt "
                             "in februari 2026)."),
                ]),
                ("Vernieuwen en naar Suriname verhuizen", [
                    ("ul", [
                        "Vernieuw online vanaf drie maanden voor de vervaldatum, met een nieuwe aanvraag, de documenten "
                        "en de leges. Oude plastic PSA-kaarten blijven geldig tot de vervaldatum; bij vernieuwing krijgt "
                        "u de digitale versie.",
                        "Kwijt? Meld het per e-mail of WhatsApp (473648) bij het ministerie en vraag opnieuw aan; de "
                        "leges betaalt u opnieuw.",
                        "Vestigen in Suriname? Schrijf u in bij de Vreemdelingenregistratie van Burgerzaken, Mr. J. "
                        "Lachmonstraat 170, Paramaribo, met uw paspoort, PSA-document, geboorteakte en een recent "
                        "uittreksel burgerlijke staat uit uw laatste woonland (met apostille), plus een bewijs van "
                        "uitschrijving als u dat hebt.",
                    ]),
                ]),
            ],
            "faq": [
                ("Wie kan een PSA-document krijgen?",
                 "Mensen zonder de Surinaamse nationaliteit die in Suriname zijn geboren, of een ouder of grootouder "
                 "van Surinaamse afkomst hebben, plus hun echtgenoot en minderjarige kinderen."),
                ("Wat kost een PSA-document?",
                 "€120 voor volwassenen en €70 voor kinderen in Europa; elders US$130 en US$80. Vervanging van een "
                 "verloren of beschadigd document kost €120 of US$130, voor elke leeftijd."),
                ("Hoe lang duurt een PSA-aanvraag?",
                 "Twee tot vier weken. U krijgt een digitaal document per e-mail en WhatsApp."),
                ("Betaal ik met een PSA-document nog entry fee?",
                 "Nee. Vijf jaar lang vanaf afgifte hebt u geen visum en geen entry fee nodig, maar u reist wel met uw "
                 "eigen paspoort."),
                ("Mag ik met een PSA-document in Suriname werken?",
                 "Ja, zonder de werkvergunning die vreemdelingen nodig hebben."),
            ],
        },
        "es": {
            "short_name": "Documento PSA",
            "title": "Documento PSA de Surinam: requisitos, costo y solicitud",
            "desc": "Documento PSA para personas de origen surinamés: cinco años sin visa ni tasa de entrada y trabajo sin permiso. Requisitos, €120 / US$130.",
            "h1": "Documento PSA",
            "sub": "Para personas de origen surinamés que no tienen la nacionalidad surinamesa.",
            "card": "Para personas de origen surinamés en el extranjero: cinco años sin visa ni tasa de entrada.",
            "meta": "€120 / US$130 · 2 a 4 semanas",
            "short": "¿Nació en Surinam, o tiene un padre, madre, abuelo o abuela de origen surinamés? Entonces puede "
                     "solicitarlo en línea en " + PSA + ". Cuesta <b>€120</b> para adultos en Europa (US$130 en otros "
                     "lugares) y le da cinco años sin visa ni tasa de entrada. Recibe un documento digital por correo y "
                     "WhatsApp en <b>2 a 4 semanas</b>.",
            "facts": [("Adultos en Europa", "€120"), ("Adultos fuera de Europa", "US$130"),
                      ("Plazo", "2 a 4 semanas"), ("Validez", "5 años")],
            "secs": [
                ("Quién puede solicitarlo", [
                    ("p", "No tiene la nacionalidad surinamesa y se cumple uno de estos casos:"),
                    ("ul", [
                        "Nació en Surinam (salvo hijos de padres extranjeros que estaban temporalmente en Surinam, por "
                        "ejemplo por servicio diplomático o estudios).",
                        "Nació en el extranjero y al menos uno de sus padres es de origen surinamés.",
                        "Nació en el extranjero y al menos uno de sus abuelos es de origen surinamés.",
                        "Es el cónyuge de una persona de origen surinamés, casado según el Código Civil de Surinam, sin "
                        "derecho propio.",
                        "Es hijo menor de edad de una persona con estatus PSA.",
                    ]),
                ]),
                ("Qué le da", [
                    ("ul", [
                        "Cinco años sin visa ni tasa de entrada. Sigue viajando con su propio pasaporte.",
                        "Estancias de hasta seis meses seguidos, prorrogables seis meses más: doce meses en total.",
                        "Trabajar en Surinam sin el permiso de trabajo que necesitan los extranjeros.",
                        "Una vez inscrito en Surinam, puede solicitar la "
                        + I("suriname-id-card.html", "cédula de identidad") + " surinamesa.",
                    ]),
                ]),
                ("Qué necesita", [
                    ("ul", [
                        "Una foto de estudio reciente en JPG: cara y ambas orejas visibles, sin gorro ni gafas de sol, "
                        "sin selfies.",
                        "Una copia de la página de datos de su pasaporte.",
                        "Su acta de nacimiento. Nacidos en Surinam: el acta surinamesa, que puede comprar dentro de la "
                        "solicitud. Nacidos en el extranjero: con apostilla o legalización, y traducción al neerlandés "
                        "o inglés si hace falta.",
                        "Nacidos en el extranjero: el acta de nacimiento de su padre o madre nacido en Surinam. Por un "
                        "abuelo: el acta del abuelo y la de su padre o madre.",
                        "Cónyuges: un extracto de estado civil que muestre el matrimonio, de menos de tres meses, con "
                        "apostilla.",
                        "Menores: prueba legalizada de patria potestad o tutela, y copia del pasaporte del padre o "
                        "madre.",
                    ]),
                ]),
                ("Cómo solicitarlo", [
                    ("ol", [
                        "Escanee todos los documentos antes de empezar y apostille toda acta que no sea de Surinam.",
                        "Solicítelo en " + PSA + ". Cada persona llena su propia solicitud.",
                        "Pague en línea dentro de la solicitud. Ya no se puede pagar en el consulado de Ámsterdam ni en "
                        "el Banco Central (desde el 9 de junio de 2025).",
                        "Recibe el documento PSA digital por correo y WhatsApp. Funciona sin conexión en su teléfono y "
                        "tiene un código QR para controles.",
                    ]),
                ]),
                ("Costos", [
                    ("tbl", _PSA_FEES["es"][0], _PSA_FEES["es"][1], [1, 2]),
                    ("note", "Tarifas publicadas por el Ministerio de Asuntos Exteriores (página actualizada en febrero "
                             "de 2026)."),
                ]),
                ("Renovación y mudanza a Surinam", [
                    ("ul", [
                        "Renueve en línea desde tres meses antes del vencimiento, con una nueva solicitud, los "
                        "documentos y la tasa. Las tarjetas PSA de plástico siguen válidas hasta su vencimiento; al "
                        "renovar recibe la versión digital.",
                        "¿Lo perdió? Avise al ministerio por correo o WhatsApp (473648) y solicítelo de nuevo; la tasa "
                        "se paga otra vez.",
                        "¿Se instala en Surinam? Inscríbase en la Vreemdelingenregistratie de Burgerzaken, Mr. J. "
                        "Lachmonstraat 170, Paramaribo, con su pasaporte, documento PSA, acta de nacimiento y un "
                        "extracto reciente de estado civil de su último país de residencia (con apostilla), más la "
                        "prueba de baja si la tiene.",
                    ]),
                ]),
            ],
            "faq": [
                ("¿Quién puede obtener el documento PSA?",
                 "Personas sin nacionalidad surinamesa que nacieron en Surinam o tienen un padre, madre, abuelo o "
                 "abuela de origen surinamés, además de su cónyuge e hijos menores."),
                ("¿Cuánto cuesta el documento PSA?",
                 "€120 para adultos y €70 para menores en Europa; US$130 y US$80 en otros lugares. Reponer un "
                 "documento perdido o dañado cuesta €120 o US$130 a cualquier edad."),
                ("¿Cuánto tarda la solicitud PSA?",
                 "Entre dos y cuatro semanas. Recibe un documento digital por correo y WhatsApp."),
                ("¿Con el documento PSA aún pago la tasa de entrada?",
                 "No. Durante cinco años desde la emisión no necesita visa ni tasa de entrada, pero sigue viajando con "
                 "su propio pasaporte."),
                ("¿Puedo trabajar en Surinam con el documento PSA?",
                 "Sí, sin el permiso de trabajo que necesitan los extranjeros."),
            ],
        },
        "zh": {
            "short_name": "PSA 证件",
            "title": "苏里南 PSA 证件：申请条件、费用和办理方法",
            "desc": "面向苏里南裔人士的 PSA 证件：五年内免签证、免入境费，无需工作许可即可工作。申请条件、所需材料、€120 或 US$130 的费用，约2至4周。",
            "h1": "PSA 证件",
            "sub": "适用于没有苏里南国籍的苏里南裔人士。",
            "card": "面向海外苏里南裔人士：五年内免签证、免入境费。",
            "meta": "€120 / US$130 · 2至4周",
            "short": "在苏里南出生，或父母、祖父母中有苏里南裔？那么您可以通过 " + PSA + " 在网上申请。欧洲成人费用为 "
                     "<b>€120</b>（其他地区 US$130），可享五年免签证、免入境费。<b>2至4周</b>内通过电子邮件和 WhatsApp 收到数字证件。",
            "facts": [("欧洲成人", "€120"), ("其他地区成人", "US$130"), ("办理时间", "2至4周"), ("有效期", "5年")],
            "secs": [
                ("谁可以申请", [
                    ("p", "您没有苏里南国籍，并符合以下任一条件："),
                    ("ul", [
                        "在苏里南出生（因外交工作或留学等原因暂居苏里南的外国父母所生子女除外）。",
                        "在国外出生，父母中至少一方是苏里南裔。",
                        "在国外出生，祖父母中至少一人是苏里南裔。",
                        "是苏里南裔人士依苏里南民法缔结婚姻的配偶，本人无独立申请资格。",
                        "是具有 PSA 身份者的未成年子女。",
                    ]),
                ]),
                ("证件的好处", [
                    ("ul", [
                        "五年内免签证、免入境费。出行时仍使用本人护照。",
                        "每次可连续停留最多六个月，可再延长六个月，共计十二个月。",
                        "在苏里南工作无需外国人所需的工作许可。",
                        "在苏里南登记户籍后，可申请苏里南" + I("suriname-id-card.html", "身份证") + "。",
                    ]),
                ]),
                ("所需材料", [
                    ("ul", [
                        "近期照相馆拍摄的证件照（JPG 格式）：露出面部和双耳，不戴帽子或墨镜，不可用自拍。",
                        "护照照片页复印件。",
                        "本人出生证明。在苏里南出生：苏里南出生证明，可在申请系统中直接购买。在国外出生：须附海牙认证或经领事认证，必要时附荷兰语或英语译文。",
                        "在国外出生者：在苏里南出生的父亲或母亲的出生证明。通过祖父母申请：祖父母的出生证明及父亲或母亲的出生证明。",
                        "配偶：显示婚姻关系的婚姻状况证明，三个月内开具，附海牙认证。",
                        "儿童：经认证的监护权或抚养权证明，以及父亲或母亲的护照复印件。",
                    ]),
                ]),
                ("申请方法", [
                    ("ol", [
                        "开始前先扫描所有文件；非苏里南签发的证书须办理海牙认证。",
                        "在 " + PSA + " 申请，每人单独填写一份申请。",
                        "在申请系统中网上付款。自2025年6月9日起，不能再在阿姆斯特丹领事馆或中央银行付款。",
                        "您会通过电子邮件和 WhatsApp 收到数字 PSA 证件，可离线存放在手机中，附二维码供核验。",
                    ]),
                ]),
                ("费用", [
                    ("tbl", _PSA_FEES["zh"][0], _PSA_FEES["zh"][1], [1, 2]),
                    ("note", "收费标准据外交部公布（页面更新于2026年2月）。"),
                ]),
                ("续期与移居苏里南", [
                    ("ul", [
                        "可在到期前三个月起网上续期，须重新填写申请、提交材料并付费。旧的塑料 PSA 卡在到期前继续有效，续期时改发数字版。",
                        "证件丢失？请通过电子邮件或 WhatsApp（473648）通知外交部并重新申请，须再次付费。",
                        "打算定居苏里南？请携带护照、PSA 证件、出生证明、最后居住国近期开具的婚姻状况证明（附海牙认证）以及注销户籍证明（如有），到帕拉马里博 Mr. J. Lachmonstraat 170 民政局外国人登记处（Vreemdelingenregistratie）登记。",
                    ]),
                ]),
            ],
            "faq": [
                ("谁可以申请 PSA 证件？", "没有苏里南国籍、但在苏里南出生，或父母、祖父母中有苏里南裔的人士，以及其配偶和未成年子女。"),
                ("PSA 证件多少钱？", "欧洲：成人 €120，儿童 €70；其他地区：US$130 和 US$80。补发丢失或损坏的证件不分年龄均为 €120 或 US$130。"),
                ("PSA 申请要多久？", "两到四周。数字证件通过电子邮件和 WhatsApp 发送。"),
                ("持 PSA 证件还要交入境费吗？", "不用。自签发起五年内免签证、免入境费，但出行时仍须使用本人护照。"),
                ("持 PSA 证件可以在苏里南工作吗？", "可以，无需外国人所需的工作许可。"),
            ],
        },
        "fr": {
            "short_name": "Document PSA",
            "title": "Document PSA du Suriname : conditions, prix et demande",
            "desc": "Le document PSA pour les personnes d'origine surinamaise : cinq ans sans visa ni taxe d'entrée, travail sans permis. Conditions, 120 €.",
            "h1": "Document PSA",
            "sub": "Pour les personnes d'origine surinamaise qui n'ont pas la nationalité surinamaise.",
            "card": "Pour les personnes d'origine surinamaise à l'étranger : cinq ans sans visa ni taxe d'entrée.",
            "meta": "120 € / 130 US$ · 2 à 4 semaines",
            "short": "Né au Suriname, ou un parent ou grand-parent d'origine surinamaise ? Vous pouvez alors faire la "
                     "demande en ligne sur " + PSA + ". Elle coûte <b>120 €</b> pour un adulte en Europe (130 US$ "
                     "ailleurs) et vous donne cinq ans sans visa ni taxe d'entrée. Vous recevez un document numérique "
                     "par e-mail et WhatsApp en <b>2 à 4 semaines</b>.",
            "facts": [("Adultes en Europe", "120 €"), ("Adultes hors Europe", "130 US$"),
                      ("Délai", "2 à 4 semaines"), ("Validité", "5 ans")],
            "secs": [
                ("Qui peut faire la demande", [
                    ("p", "Vous n'avez pas la nationalité surinamaise, et l'un de ces cas s'applique :"),
                    ("ul", [
                        "Vous êtes né au Suriname (sauf les enfants de parents étrangers présents temporairement au "
                        "Suriname, par exemple pour un service diplomatique ou des études).",
                        "Vous êtes né à l'étranger et au moins un de vos parents est d'origine surinamaise.",
                        "Vous êtes né à l'étranger et au moins un de vos grands-parents est d'origine surinamaise.",
                        "Vous êtes l'époux ou l'épouse d'une personne d'origine surinamaise, marié selon le Code civil "
                        "surinamais, sans droit propre.",
                        "Vous êtes l'enfant mineur d'une personne ayant le statut PSA.",
                    ]),
                ]),
                ("Ce qu'il vous apporte", [
                    ("ul", [
                        "Cinq ans sans visa ni taxe d'entrée. Vous voyagez toujours avec votre propre passeport.",
                        "Séjours jusqu'à six mois d'affilée, prolongeables de six mois : douze mois au total.",
                        "Travailler au Suriname sans le permis de travail exigé des étrangers.",
                        "Une fois inscrit au Suriname, vous pouvez demander une "
                        + I("suriname-id-card.html", "carte d'identité") + " surinamaise.",
                    ]),
                ]),
                ("Pièces à fournir", [
                    ("ul", [
                        "Une photo d'identité récente faite en studio, au format JPG : visage et deux oreilles visibles, "
                        "sans couvre-chef ni lunettes de soleil, pas de selfie.",
                        "Une copie de la page photo de votre passeport.",
                        "Votre acte de naissance. Né au Suriname : l'acte surinamais, que vous pouvez acheter dans la "
                        "demande. Né à l'étranger : apostillé ou légalisé, avec traduction en néerlandais ou en anglais "
                        "si nécessaire.",
                        "Né à l'étranger : l'acte de naissance de votre parent né au Suriname. Par un grand-parent : "
                        "l'acte du grand-parent et celui de votre parent.",
                        "Conjoints : un extrait d'état civil mentionnant le mariage, de moins de trois mois, apostillé.",
                        "Enfants : preuve légalisée de l'autorité parentale ou de la tutelle, et copie du passeport du "
                        "parent.",
                    ]),
                ]),
                ("Comment faire la demande", [
                    ("ol", [
                        "Scannez tous les documents avant de commencer et faites apostiller tout acte non délivré au "
                        "Suriname.",
                        "Faites la demande sur " + PSA + ". Chaque personne remplit sa propre demande.",
                        "Payez en ligne dans la demande. Le paiement au consulat d'Amsterdam ou à la Banque centrale "
                        "n'est plus possible (depuis le 9 juin 2025).",
                        "Vous recevez le document PSA numérique par e-mail et WhatsApp. Il fonctionne hors ligne sur "
                        "votre téléphone et porte un code QR pour les contrôles.",
                    ]),
                ]),
                ("Tarifs", [
                    ("tbl", _PSA_FEES["fr"][0], _PSA_FEES["fr"][1], [1, 2]),
                    ("note", "Tarifs publiés par le ministère des Affaires étrangères (page mise à jour en février "
                             "2026)."),
                ]),
                ("Renouvellement et installation au Suriname", [
                    ("ul", [
                        "Renouvelez en ligne à partir de trois mois avant l'expiration, avec une nouvelle demande, les "
                        "pièces et le paiement. Les anciennes cartes PSA en plastique restent valables jusqu'à "
                        "expiration ; au renouvellement, vous recevez la version numérique.",
                        "Perdu ? Prévenez le ministère par e-mail ou WhatsApp (473648) et refaites la demande ; le "
                        "tarif est dû à nouveau.",
                        "Vous vous installez au Suriname ? Inscrivez-vous à la Vreemdelingenregistratie de Burgerzaken, "
                        "Mr. J. Lachmonstraat 170, Paramaribo, avec passeport, document PSA, acte de naissance et un "
                        "extrait d'état civil récent de votre dernier pays de résidence (apostillé), plus la preuve de "
                        "radiation si vous l'avez.",
                    ]),
                ]),
            ],
            "faq": [
                ("Qui peut obtenir le document PSA ?",
                 "Les personnes sans nationalité surinamaise nées au Suriname, ou ayant un parent ou un grand-parent "
                 "d'origine surinamaise, ainsi que leur conjoint et leurs enfants mineurs."),
                ("Combien coûte le document PSA ?",
                 "120 € pour les adultes et 70 € pour les enfants en Europe ; 130 US$ et 80 US$ ailleurs. Remplacer un "
                 "document perdu ou abîmé coûte 120 € ou 130 US$ quel que soit l'âge."),
                ("Quel est le délai pour une demande PSA ?",
                 "Deux à quatre semaines. Vous recevez un document numérique par e-mail et WhatsApp."),
                ("Avec le document PSA, dois-je encore payer la taxe d'entrée ?",
                 "Non. Pendant cinq ans à partir de la délivrance, pas de visa ni de taxe d'entrée, mais vous voyagez "
                 "toujours avec votre propre passeport."),
                ("Puis-je travailler au Suriname avec le document PSA ?",
                 "Oui, sans le permis de travail exigé des étrangers."),
            ],
        },
        "pt": {
            "short_name": "Documento PSA",
            "title": "Documento PSA do Suriname: quem pode, custo e como pedir",
            "desc": "Documento PSA para pessoas de origem surinamesa: cinco anos sem visto nem taxa de entrada e trabalho sem autorização. Requisitos, €120.",
            "h1": "Documento PSA",
            "sub": "Para pessoas de origem surinamesa que não têm a nacionalidade surinamesa.",
            "card": "Para pessoas de origem surinamesa no exterior: cinco anos sem visto nem taxa de entrada.",
            "meta": "€120 / US$130 · 2 a 4 semanas",
            "short": "Nasceu no Suriname, ou tem pai, mãe, avô ou avó de origem surinamesa? Então você pode pedir "
                     "on-line em " + PSA + ". Custa <b>€120</b> para adultos na Europa (US$130 em outros lugares) e dá "
                     "cinco anos sem visto nem taxa de entrada. Você recebe um documento digital por e-mail e WhatsApp "
                     "em <b>2 a 4 semanas</b>.",
            "facts": [("Adultos na Europa", "€120"), ("Adultos fora da Europa", "US$130"),
                      ("Prazo", "2 a 4 semanas"), ("Validade", "5 anos")],
            "secs": [
                ("Quem pode pedir", [
                    ("p", "Você não tem a nacionalidade surinamesa e se encaixa em um destes casos:"),
                    ("ul", [
                        "Nasceu no Suriname (exceto filhos de pais estrangeiros que estavam temporariamente no Suriname, "
                        "por exemplo em serviço diplomático ou estudo).",
                        "Nasceu no exterior e pelo menos um dos pais é de origem surinamesa.",
                        "Nasceu no exterior e pelo menos um dos avós é de origem surinamesa.",
                        "É cônjuge de uma pessoa de origem surinamesa, casado pelo Código Civil do Suriname, sem direito "
                        "próprio.",
                        "É filho menor de uma pessoa com status PSA.",
                    ]),
                ]),
                ("O que ele dá", [
                    ("ul", [
                        "Cinco anos sem visto e sem taxa de entrada. Você continua viajando com seu próprio passaporte.",
                        "Estadias de até seis meses seguidos, prorrogáveis por mais seis: doze meses no total.",
                        "Trabalhar no Suriname sem a autorização de trabalho exigida de estrangeiros.",
                        "Depois de se registrar no Suriname, você pode pedir a "
                        + I("suriname-id-card.html", "carteira de identidade") + " surinamesa.",
                    ]),
                ]),
                ("O que você precisa", [
                    ("ul", [
                        "Uma foto recente de estúdio em JPG: rosto e as duas orelhas à mostra, sem chapéu nem óculos "
                        "escuros, nada de selfie.",
                        "Uma cópia da página de dados do passaporte.",
                        "Sua certidão de nascimento. Nascido no Suriname: a certidão surinamesa, que dá para comprar "
                        "dentro do pedido. Nascido no exterior: com apostila ou legalização, e tradução para holandês "
                        "ou inglês se precisar.",
                        "Nascido no exterior: a certidão de nascimento do pai ou da mãe nascido no Suriname. Pelo avô ou "
                        "avó: a certidão dele ou dela e a do seu pai ou mãe.",
                        "Cônjuges: um extrato de estado civil que mostre o casamento, com menos de três meses, com "
                        "apostila.",
                        "Crianças: comprovante legalizado de guarda ou tutela e cópia do passaporte do pai ou da mãe.",
                    ]),
                ]),
                ("Como pedir", [
                    ("ol", [
                        "Escaneie todos os documentos antes de começar e apostile toda certidão que não seja do "
                        "Suriname.",
                        "Faça o pedido em " + PSA + ". Cada pessoa preenche o próprio pedido.",
                        "Pague on-line dentro do pedido. Não é mais possível pagar no consulado em Amsterdã nem no "
                        "Banco Central (desde 9 de junho de 2025).",
                        "Você recebe o documento PSA digital por e-mail e WhatsApp. Ele funciona off-line no celular e "
                        "tem um QR code para conferência.",
                    ]),
                ]),
                ("Taxas", [
                    ("tbl", _PSA_FEES["pt"][0], _PSA_FEES["pt"][1], [1, 2]),
                    ("note", "Taxas publicadas pelo Ministério das Relações Exteriores (página atualizada em fevereiro "
                             "de 2026)."),
                ]),
                ("Renovação e mudança para o Suriname", [
                    ("ul", [
                        "Renove on-line a partir de três meses antes do vencimento, com novo pedido, os documentos e a "
                        "taxa. Os cartões PSA antigos de plástico valem até o vencimento; na renovação você recebe a "
                        "versão digital.",
                        "Perdeu? Avise o ministério por e-mail ou WhatsApp (473648) e faça um novo pedido; a taxa é "
                        "cobrada de novo.",
                        "Vai morar no Suriname? Registre-se na Vreemdelingenregistratie da Burgerzaken, Mr. J. "
                        "Lachmonstraat 170, Paramaribo, com passaporte, documento PSA, certidão de nascimento e um "
                        "extrato recente de estado civil do último país onde morou (com apostila), mais o comprovante "
                        "de baixa se tiver.",
                    ]),
                ]),
            ],
            "faq": [
                ("Quem pode tirar o documento PSA?",
                 "Pessoas sem nacionalidade surinamesa que nasceram no Suriname, ou têm pai, mãe, avô ou avó de "
                 "origem surinamesa, além do cônjuge e dos filhos menores."),
                ("Quanto custa o documento PSA?",
                 "€120 para adultos e €70 para crianças na Europa; US$130 e US$80 em outros lugares. Substituir um "
                 "documento perdido ou danificado custa €120 ou US$130 em qualquer idade."),
                ("Quanto tempo demora o pedido do PSA?",
                 "De duas a quatro semanas. Você recebe um documento digital por e-mail e WhatsApp."),
                ("Com o documento PSA ainda pago a taxa de entrada?",
                 "Não. Por cinco anos a partir da emissão, sem visto e sem taxa de entrada, mas você continua "
                 "viajando com seu próprio passaporte."),
                ("Posso trabalhar no Suriname com o documento PSA?",
                 "Sim, sem a autorização de trabalho exigida de estrangeiros."),
            ],
        },
    },
}

DOCS = [PASSPORT, IDCARD, EXTRACTS, LICENCE, PSA_DOC]

# ═════════════════════════════════════════════════════════════════════════════
# HUB
# ═════════════════════════════════════════════════════════════════════════════
_TEL = '<a href="tel:+597499239" translate="no">499239</a>'
_INFO = '<a href="tel:+597494411" translate="no">494411</a>'

HUB = {
    "kw": "officiele documenten documenten papieren regelen burgerzaken cbb dbz bureau voor burgerzaken paspoort "
          "id-kaart uittreksel geboorteakte rijbewijs psa official documents papers government offices",
    "sources": [("burgerzaken.gov.sr", BZ + "/"), ("Leges (fees)", BZ + "/leges"),
                ("Bureaus Paramaribo", BZ + "/bureaus/paramaribo"), ("rijbewijzen.gov.sr", "https://rijbewijzen.gov.sr/"),
                ("gov.sr: PSA", "https://gov.sr/ministeries/ministerie-van-buitenlandse-zaken-internationale-handel-samenwerking/personen-van-surinaamse-afkomst-psa/")],
    "en": {
        "title": "Official Documents in Suriname: Passport, ID Card and More",
        "desc": "How to get a Surinamese passport, ID card, uittreksel, birth certificate, driving licence or PSA document: where to go, what to bring, fees.",
        "h1": "Official Documents in Suriname",
        "sub": "Where to go, what to bring and what it costs, checked against the official sources.",
        "llms": "where to get Surinamese official documents (passport, ID card, extracts, certificates, driving licence, PSA), with offices and fees.",
        "short": "Most papers come from the <b>Directoraat Burgerzaken</b> (the former CBB): passports, ID cards, "
                 "extracts and certificates, at the Bureau voor Burgerzaken where you are registered. Driving licences "
                 "are handled by the police, mostly online. People of Surinamese origin abroad apply for the PSA "
                 "document online.",
        "need_h": "Which document do I need?",
        "need": [("Travelling abroad", "Passport", "passport"),
                 ("A bank, employer, school, the SZF or the AOV asks for proof of registration", "Extract (uittreksel)", "extracts"),
                 ("Proving you are Surinamese", "Nationality declaration", "extracts"),
                 ("Marriage, inheritance or immigration abroad", "Birth or marriage certificate, legalised", "extracts"),
                 ("Your ID card is lost, expired or you turn 16", "ID card", "idcard"),
                 ("Driving, or your licence is about to expire", "Driving licence", "licence"),
                 ("You live abroad, are of Surinamese origin and want to visit without visa or entry fee", "PSA document", "psa")],
        "off_h": "Burgerzaken offices in Paramaribo",
        "off_intro": [("p", "Passports, ID cards, extracts and certificates are handled at the Bureau voor Burgerzaken "
                            "(BvB) that serves your address. Head office: Mr. J. Lachmonstraat 170, central number "
                            + _TEL + ", information " + _INFO + ".")],
        "off_after": [("note", "Every district has its own bureau; addresses are on " + X(BZ + "/", "burgerzaken.gov.sr")
                       + ". Opening hours are not published online: call before you go, and check the site for "
                       "closures.")],
        "secs": [
            ("Before you go", [
                ("ul", [
                    "Bring original documents. Copies are not enough at the counter.",
                    "Make sure your ID card is valid first: you need it for a passport, for online extracts and to "
                    "collect a driving licence.",
                    "Keep every receipt. For a passport, the receipt is also your pickup slip.",
                    "Check that Burgerzaken has your current phone number: you get a text message when your passport "
                    "is ready.",
                    "Documents from abroad need an apostille or legalisation, and a translation if they are not in "
                    "Dutch. Burgerzaken publishes a " + X(TRANSL, "list of sworn translators") + ".",
                ]),
            ]),
        ],
        "faq": [
            ("Where do I get a passport or ID card in Suriname?",
             "At the Bureau voor Burgerzaken where you are registered, part of the Directoraat Burgerzaken (the former "
             "CBB). The head office is at Mr. J. Lachmonstraat 170 in Paramaribo."),
            ("Is the CBB still called the CBB?",
             "It is now the Directoraat Burgerzaken (DBZ), but many people still say CBB. The local offices are called "
             "Bureau voor Burgerzaken (BvB)."),
            ("Can I arrange documents online?",
             "Partly. Adults with a digital ID can download their extract and nationality declaration. Driving "
             "licence renewals go through rijbewijzen.gov.sr and the PSA document through psa.gov.sr. Passports and ID "
             "cards are applied for in person."),
        ],
    },
    "nl": {
        "title": "Officiële documenten in Suriname: paspoort, ID-kaart en meer",
        "desc": "Zo regelt u een Surinaams paspoort, ID-kaart, uittreksel, geboorteakte, rijbewijs of PSA-document: waar, wat u meeneemt en de kosten.",
        "h1": "Officiële documenten in Suriname",
        "sub": "Waar u heen gaat, wat u meeneemt en wat het kost, gecontroleerd bij de officiële bronnen.",
        "short": "De meeste papieren komen van het <b>Directoraat Burgerzaken</b> (het vroegere CBB): paspoorten, "
                 "ID-kaarten, uittreksels en aktes, bij het Bureau voor Burgerzaken waar u ingeschreven staat. "
                 "Rijbewijzen regelt de politie, grotendeels online. Surinamers in het buitenland vragen het "
                 "PSA-document online aan.",
        "need_h": "Welk document hebt u nodig?",
        "need": [("Naar het buitenland reizen", "Paspoort", "passport"),
                 ("Bank, werkgever, school, SZF of AOV vraagt bewijs van inschrijving", "Uittreksel", "extracts"),
                 ("Aantonen dat u Surinamer bent", "Nationaliteitsverklaring", "extracts"),
                 ("Trouwen, erfenis of immigratie in het buitenland", "Geboorte- of huwelijksakte, gelegaliseerd", "extracts"),
                 ("ID-kaart kwijt of verlopen, of u wordt 16", "ID-kaart", "idcard"),
                 ("Autorijden, of uw rijbewijs verloopt bijna", "Rijbewijs", "licence"),
                 ("U woont in het buitenland, bent van Surinaamse afkomst en wilt zonder visum of entry fee komen", "PSA-document", "psa")],
        "off_h": "Kantoren van Burgerzaken in Paramaribo",
        "off_intro": [("p", "Paspoorten, ID-kaarten, uittreksels en aktes regelt u bij het Bureau voor Burgerzaken "
                            "(BvB) van uw adres. Hoofdkantoor: Mr. J. Lachmonstraat 170, centrale " + _TEL
                            + ", voorlichting " + _INFO + ".")],
        "off_after": [("note", "Elk district heeft een eigen bureau; de adressen staan op "
                       + X(BZ + "/", "burgerzaken.gov.sr") + ". Openingstijden worden niet online gepubliceerd: bel "
                       "voordat u gaat, en kijk op de site voor sluitingen.")],
        "secs": [
            ("Voordat u gaat", [
                ("ul", [
                    "Neem originele documenten mee. Kopieën zijn aan het loket niet genoeg.",
                    "Zorg eerst dat uw ID-kaart geldig is: u hebt die nodig voor een paspoort, voor online uittreksels "
                    "en om een rijbewijs af te halen.",
                    "Bewaar elke kwitantie. Bij een paspoort is de kwitantie ook uw afhaalbewijs.",
                    "Controleer of Burgerzaken uw actuele telefoonnummer heeft: u krijgt een sms als uw paspoort klaar "
                    "is.",
                    "Documenten uit het buitenland hebben een apostille of legalisatie nodig, en een vertaling als ze "
                    "niet in het Nederlands zijn. Burgerzaken publiceert een "
                    + X(TRANSL, "lijst van beëdigde vertalers") + ".",
                ]),
            ]),
        ],
        "faq": [
            ("Waar haal ik een paspoort of ID-kaart in Suriname?",
             "Bij het Bureau voor Burgerzaken waar u ingeschreven staat, onderdeel van het Directoraat Burgerzaken (het "
             "vroegere CBB). Het hoofdkantoor is aan de Mr. J. Lachmonstraat 170 in Paramaribo."),
            ("Heet het CBB nog steeds CBB?",
             "Het heet nu Directoraat Burgerzaken (DBZ), maar veel mensen zeggen nog CBB. De kantoren heten Bureau "
             "voor Burgerzaken (BvB)."),
            ("Kan ik documenten online regelen?",
             "Deels. Volwassenen met een digitale ID downloaden hun uittreksel en nationaliteitsverklaring. "
             "Rijbewijsverlenging gaat via rijbewijzen.gov.sr en het PSA-document via psa.gov.sr. Paspoorten en "
             "ID-kaarten vraagt u persoonlijk aan."),
        ],
    },
    "es": {
        "title": "Documentos oficiales en Surinam: pasaporte, cédula y más",
        "desc": "Cómo obtener pasaporte, cédula, extracto, acta de nacimiento, licencia o documento PSA de Surinam: adónde ir, qué llevar y costos.",
        "h1": "Documentos oficiales en Surinam",
        "sub": "Adónde ir, qué llevar y cuánto cuesta, según las fuentes oficiales.",
        "short": "La mayoría de los papeles los emite el <b>Directoraat Burgerzaken</b> (el antiguo CBB): pasaportes, "
                 "cédulas, extractos y actas, en el Bureau voor Burgerzaken donde usted está inscrito. Las licencias "
                 "de conducir las tramita la policía, casi todo en línea. Las personas de origen surinamés en el "
                 "extranjero piden el documento PSA en línea.",
        "need_h": "¿Qué documento necesito?",
        "need": [("Viajar al extranjero", "Pasaporte", "passport"),
                 ("Un banco, empleador, escuela, el SZF o la AOV pide constancia de inscripción", "Extracto (uittreksel)", "extracts"),
                 ("Demostrar que es surinamés", "Declaración de nacionalidad", "extracts"),
                 ("Matrimonio, herencia o inmigración en el extranjero", "Acta de nacimiento o matrimonio, legalizada", "extracts"),
                 ("Perdió la cédula, venció o cumple 16", "Cédula de identidad", "idcard"),
                 ("Conducir, o su licencia está por vencer", "Licencia de conducir", "licence"),
                 ("Vive en el extranjero, es de origen surinamés y quiere viajar sin visa ni tasa de entrada", "Documento PSA", "psa")],
        "off_h": "Oficinas de Burgerzaken en Paramaribo",
        "off_intro": [("p", "Pasaportes, cédulas, extractos y actas se tramitan en el Bureau voor Burgerzaken (BvB) "
                            "que corresponde a su dirección. Sede central: Mr. J. Lachmonstraat 170, central " + _TEL
                            + ", información " + _INFO + ".")],
        "off_after": [("note", "Cada distrito tiene su propia oficina; las direcciones están en "
                       + X(BZ + "/", "burgerzaken.gov.sr") + ". Los horarios no se publican en línea: llame antes de "
                       "ir y revise el sitio por cierres.")],
        "secs": [
            ("Antes de ir", [
                ("ul", [
                    "Lleve documentos originales. Las copias no bastan en la ventanilla.",
                    "Asegúrese primero de que su cédula esté vigente: la necesita para el pasaporte, los extractos en "
                    "línea y para retirar la licencia de conducir.",
                    "Guarde todos los recibos. En el pasaporte, el recibo es también su comprobante de retiro.",
                    "Verifique que Burgerzaken tenga su número de teléfono actual: recibe un SMS cuando su pasaporte "
                    "está listo.",
                    "Los documentos del extranjero necesitan apostilla o legalización, y traducción si no están en "
                    "neerlandés. Burgerzaken publica una " + X(TRANSL, "lista de traductores jurados") + ".",
                ]),
            ]),
        ],
        "faq": [
            ("¿Dónde saco el pasaporte o la cédula en Surinam?",
             "En el Bureau voor Burgerzaken donde está inscrito, parte del Directoraat Burgerzaken (el antiguo CBB). La "
             "sede central está en Mr. J. Lachmonstraat 170, Paramaribo."),
            ("¿El CBB todavía se llama CBB?",
             "Ahora es el Directoraat Burgerzaken (DBZ), pero mucha gente sigue diciendo CBB. Las oficinas se llaman "
             "Bureau voor Burgerzaken (BvB)."),
            ("¿Puedo hacer trámites en línea?",
             "En parte. Los adultos con identidad digital descargan su extracto y su declaración de nacionalidad. La "
             "renovación de la licencia va por rijbewijzen.gov.sr y el documento PSA por psa.gov.sr. Pasaportes y "
             "cédulas se solicitan en persona."),
        ],
    },
    "zh": {
        "title": "苏里南官方证件办理：护照、身份证等",
        "desc": "如何办理苏里南护照、身份证、户籍摘录、出生证明、驾照或 PSA 证件：去哪里办、带什么、费用和办理时间，均依据官方来源核实。",
        "h1": "苏里南官方证件",
        "sub": "去哪里办、带什么、费用多少，均依据官方来源核实。",
        "short": "大多数证件由<b>民政局（Directoraat Burgerzaken，原 CBB）</b>签发：护照、身份证、户籍摘录和各类证书，在您户籍所在的 "
                 "Bureau voor Burgerzaken 办理。驾照由警方办理，大部分可在网上完成。海外苏里南裔人士可在网上申请 PSA 证件。",
        "need_h": "我需要哪种证件？",
        "need": [("出国旅行", "护照", "passport"),
                 ("银行、雇主、学校、SZF 或 AOV 要求提供登记证明", "户籍摘录（uittreksel）", "extracts"),
                 ("证明您是苏里南人", "国籍证明", "extracts"),
                 ("在国外结婚、继承或移民", "经认证的出生或结婚证书", "extracts"),
                 ("身份证丢失、过期或年满16岁", "身份证", "idcard"),
                 ("开车，或驾照即将到期", "驾照", "licence"),
                 ("住在国外的苏里南裔人士，想免签证、免入境费回国", "PSA 证件", "psa")],
        "off_h": "帕拉马里博的民政局办事处",
        "off_intro": [("p", "护照、身份证、户籍摘录和证书在您住址所属的 Bureau voor Burgerzaken（BvB）办理。总部：Mr. J. "
                            "Lachmonstraat 170，总机 " + _TEL + "，咨询 " + _INFO + "。")],
        "off_after": [("note", "每个区都有自己的办事处，地址见 " + X(BZ + "/", "burgerzaken.gov.sr") + "。网上未公布办公时间：请先打电话，并留意网站上的停办通知。")],
        "secs": [
            ("出发前须知", [
                ("ul", [
                    "请携带文件原件，窗口不接受复印件。",
                    "先确认身份证有效：办护照、网上下载户籍摘录和领取驾照都需要它。",
                    "保留好每张收据。办护照时，收据同时是取件凭证。",
                    "确认民政局登记的是您现在的电话号码：护照办好后会发短信通知。",
                    "国外签发的文件须加附海牙认证或经领事认证，非荷兰语的还需翻译。民政局公布了"
                    + X(TRANSL, "宣誓翻译名单") + "。",
                ]),
            ]),
        ],
        "faq": [
            ("在苏里南去哪里办护照或身份证？", "在您户籍所在的 Bureau voor Burgerzaken 办理，它隶属于民政局（Directoraat Burgerzaken，原 CBB）。总部位于帕拉马里博 Mr. J. Lachmonstraat 170。"),
            ("CBB 现在还叫 CBB 吗？", "现在叫民政局（Directoraat Burgerzaken，DBZ），但很多人仍称 CBB。各地办事处叫 Bureau voor Burgerzaken（BvB）。"),
            ("可以在网上办证吗？", "部分可以。持有数字身份的成年人可下载户籍摘录和国籍证明。驾照换证通过 rijbewijzen.gov.sr，PSA 证件通过 psa.gov.sr。护照和身份证须本人到场申请。"),
        ],
    },
    "fr": {
        "title": "Documents officiels au Suriname : passeport, carte d'identité",
        "desc": "Passeport, carte d'identité, extrait, acte de naissance, permis ou document PSA du Suriname : où aller, quoi apporter, tarifs et délais.",
        "h1": "Documents officiels au Suriname",
        "sub": "Où aller, quoi apporter et combien ça coûte, vérifié auprès des sources officielles.",
        "short": "La plupart des papiers viennent du <b>Directoraat Burgerzaken</b> (l'ancien CBB) : passeports, cartes "
                 "d'identité, extraits et actes, au Bureau voor Burgerzaken où vous êtes inscrit. Les permis de "
                 "conduire relèvent de la police, surtout en ligne. Les personnes d'origine surinamaise à l'étranger "
                 "demandent le document PSA en ligne.",
        "need_h": "De quel document ai-je besoin ?",
        "need": [("Voyager à l'étranger", "Passeport", "passport"),
                 ("Une banque, un employeur, une école, le SZF ou l'AOV demande une preuve d'inscription", "Extrait (uittreksel)", "extracts"),
                 ("Prouver que vous êtes surinamais", "Déclaration de nationalité", "extracts"),
                 ("Mariage, succession ou immigration à l'étranger", "Acte de naissance ou de mariage légalisé", "extracts"),
                 ("Carte perdue, expirée, ou vous avez 16 ans", "Carte d'identité", "idcard"),
                 ("Conduire, ou votre permis expire bientôt", "Permis de conduire", "licence"),
                 ("Vous vivez à l'étranger, êtes d'origine surinamaise et voulez venir sans visa ni taxe d'entrée", "Document PSA", "psa")],
        "off_h": "Bureaux de Burgerzaken à Paramaribo",
        "off_intro": [("p", "Passeports, cartes d'identité, extraits et actes se font au Bureau voor Burgerzaken (BvB) "
                            "de votre adresse. Siège : Mr. J. Lachmonstraat 170, standard " + _TEL
                            + ", information " + _INFO + ".")],
        "off_after": [("note", "Chaque district a son bureau ; les adresses sont sur "
                       + X(BZ + "/", "burgerzaken.gov.sr") + ". Les horaires ne sont pas publiés en ligne : appelez "
                       "avant de vous déplacer et consultez le site pour les fermetures.")],
        "secs": [
            ("Avant d'y aller", [
                ("ul", [
                    "Apportez les documents originaux. Les copies ne suffisent pas au guichet.",
                    "Vérifiez d'abord que votre carte d'identité est valable : elle est exigée pour un passeport, pour "
                    "les extraits en ligne et pour retirer un permis.",
                    "Gardez tous les reçus. Pour un passeport, le reçu sert aussi de bon de retrait.",
                    "Vérifiez que Burgerzaken a votre numéro de téléphone actuel : vous recevez un SMS quand votre "
                    "passeport est prêt.",
                    "Les documents étrangers doivent être apostillés ou légalisés, et traduits s'ils ne sont pas en "
                    "néerlandais. Burgerzaken publie une " + X(TRANSL, "liste de traducteurs assermentés") + ".",
                ]),
            ]),
        ],
        "faq": [
            ("Où faire un passeport ou une carte d'identité au Suriname ?",
             "Au Bureau voor Burgerzaken où vous êtes inscrit, qui dépend du Directoraat Burgerzaken (l'ancien CBB). Le "
             "siège est au Mr. J. Lachmonstraat 170, à Paramaribo."),
            ("Le CBB s'appelle-t-il toujours CBB ?",
             "Il s'appelle désormais Directoraat Burgerzaken (DBZ), mais beaucoup disent encore CBB. Les bureaux "
             "s'appellent Bureau voor Burgerzaken (BvB)."),
            ("Puis-je faire mes démarches en ligne ?",
             "En partie. Les adultes ayant une identité numérique téléchargent leur extrait et leur déclaration de "
             "nationalité. Le renouvellement du permis passe par rijbewijzen.gov.sr et le document PSA par psa.gov.sr. "
             "Passeports et cartes d'identité se demandent en personne."),
        ],
    },
    "pt": {
        "title": "Documentos oficiais no Suriname: passaporte, identidade e mais",
        "desc": "Passaporte, identidade, extrato, certidão de nascimento, carteira de motorista ou PSA do Suriname: onde ir, o que levar, taxas e prazos.",
        "h1": "Documentos oficiais no Suriname",
        "sub": "Onde ir, o que levar e quanto custa, conferido nas fontes oficiais.",
        "short": "A maioria dos documentos é emitida pelo <b>Directoraat Burgerzaken</b> (o antigo CBB): passaportes, "
                 "carteiras de identidade, extratos e certidões, no Bureau voor Burgerzaken onde você está registrado. "
                 "A carteira de motorista é com a polícia, quase tudo on-line. Pessoas de origem surinamesa no "
                 "exterior pedem o documento PSA on-line.",
        "need_h": "De qual documento eu preciso?",
        "need": [("Viajar para o exterior", "Passaporte", "passport"),
                 ("Banco, empregador, escola, SZF ou AOV pede comprovante de registro", "Extrato (uittreksel)", "extracts"),
                 ("Provar que você é surinamês", "Declaração de nacionalidade", "extracts"),
                 ("Casamento, herança ou imigração no exterior", "Certidão de nascimento ou casamento legalizada", "extracts"),
                 ("Perdeu a identidade, venceu ou vai fazer 16", "Carteira de identidade", "idcard"),
                 ("Dirigir, ou a carteira de motorista está para vencer", "Carteira de motorista", "licence"),
                 ("Mora no exterior, tem origem surinamesa e quer vir sem visto nem taxa de entrada", "Documento PSA", "psa")],
        "off_h": "Escritórios da Burgerzaken em Paramaribo",
        "off_intro": [("p", "Passaportes, identidades, extratos e certidões são feitos no Bureau voor Burgerzaken (BvB) "
                            "do seu endereço. Sede: Mr. J. Lachmonstraat 170, central " + _TEL
                            + ", informações " + _INFO + ".")],
        "off_after": [("note", "Cada distrito tem seu escritório; os endereços estão em "
                       + X(BZ + "/", "burgerzaken.gov.sr") + ". Os horários não são publicados na internet: ligue antes "
                       "de ir e confira o site para fechamentos.")],
        "secs": [
            ("Antes de ir", [
                ("ul", [
                    "Leve os documentos originais. Cópias não bastam no balcão.",
                    "Confira antes se sua carteira de identidade está válida: ela é exigida para o passaporte, para os "
                    "extratos on-line e para retirar a carteira de motorista.",
                    "Guarde todos os recibos. No passaporte, o recibo também é o comprovante de retirada.",
                    "Veja se a Burgerzaken tem seu telefone atual: você recebe um SMS quando o passaporte fica pronto.",
                    "Documentos do exterior precisam de apostila ou legalização, e tradução se não estiverem em "
                    "holandês. A Burgerzaken publica uma " + X(TRANSL, "lista de tradutores juramentados") + ".",
                ]),
            ]),
        ],
        "faq": [
            ("Onde tiro passaporte ou carteira de identidade no Suriname?",
             "No Bureau voor Burgerzaken onde você está registrado, ligado ao Directoraat Burgerzaken (o antigo CBB). A "
             "sede fica na Mr. J. Lachmonstraat 170, em Paramaribo."),
            ("O CBB ainda se chama CBB?",
             "Agora é Directoraat Burgerzaken (DBZ), mas muita gente ainda diz CBB. Os escritórios se chamam Bureau "
             "voor Burgerzaken (BvB)."),
            ("Dá para resolver documentos on-line?",
             "Em parte. Adultos com identidade digital baixam o extrato e a declaração de nacionalidade. A renovação "
             "da carteira de motorista é por rijbewijzen.gov.sr e o documento PSA por psa.gov.sr. Passaporte e "
             "identidade são pedidos pessoalmente."),
        ],
    },
}
