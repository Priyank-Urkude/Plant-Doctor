"""Disease knowledge base for Plant Doctor (English / Hindi / Marathi).

Remedies are general guidance only. Always follow the pesticide label and
local agriculture-officer / KVK advice.
"""

LANGS = {"English": "en", "हिन्दी": "hi", "मराठी": "mr"}

CROPS = {
    "corn":   {"emoji": "🌽", "en": "Corn (Maize)",          "hi": "मक्का",        "mr": "मका"},
    "pepper": {"emoji": "🫑", "en": "Bell Pepper (Capsicum)", "hi": "शिमला मिर्च",   "mr": "ढोबळी मिरची"},
    "potato": {"emoji": "🥔", "en": "Potato",                "hi": "आलू",          "mr": "बटाटा"},
    "tomato": {"emoji": "🍅", "en": "Tomato",                "hi": "टमाटर",        "mr": "टोमॅटो"},
}

# keyword (found in the label text, lower case) -> disease key. Order matters.
_KEYWORDS = [
    ("healthy", "healthy"),
    ("cercospora", "gray_leaf_spot"), ("gray", "gray_leaf_spot"),
    ("rust", "common_rust"),
    ("northern", "northern_blight"),
    ("bacterial", "bacterial_spot"),
    ("early", "early_blight"),
    ("late_blight", "late_blight"), ("late blight", "late_blight"),
    ("mold", "leaf_mold"),
    ("septoria", "septoria"),
    ("spider", "spider_mites"),
    ("target", "target_spot"),
    ("yellow", "ylcv"), ("curl", "ylcv"),
    ("mosaic", "mosaic"),
]


def parse_label(label: str):
    """'Tomato___Late_blight' -> ('tomato', 'late_blight')."""
    n = label.lower()
    crop = next((c for c in CROPS if n.startswith(c)), None)
    disease = next((d for k, d in _KEYWORDS if k in n), None)
    return crop, disease


def _t(en, hi, mr):
    return {"en": en, "hi": hi, "mr": mr}


DISEASES = {
    "healthy": {
        "name": _t("Healthy", "स्वस्थ पत्ती", "निरोगी पान"),
        "cause": _t("None: the leaf looks healthy", "कोई रोग नहीं: पत्ती स्वस्थ दिख रही है", "रोग नाही: पान निरोगी दिसते"),
        "symptoms": _t("No spots, mould or discolouration found on this leaf.",
                       "इस पत्ती पर कोई धब्बे, फफूंद या रंग बदलाव नहीं मिला।",
                       "या पानावर डाग, बुरशी किंवा रंग बदल आढळला नाही."),
        "steps": _t(
            ["Keep up regular watering and balanced fertiliser.",
             "Check leaves every few days, especially after rain.",
             "Avoid overhead watering and keep plants spaced for airflow."],
            ["नियमित सिंचाई और संतुलित खाद देते रहें।",
             "हर कुछ दिन में पत्तियों की जाँच करें, खासकर बारिश के बाद।",
             "ऊपर से पानी देने से बचें और हवा के लिए पौधों के बीच जगह रखें।"],
            ["नियमित पाणी आणि संतुलित खत देत राहा.",
             "दर काही दिवसांनी पानांची तपासणी करा, विशेषतः पावसानंतर.",
             "वरून पाणी देणे टाळा आणि हवा खेळती राहण्यासाठी झाडांमध्ये अंतर ठेवा."]),
    },
    "late_blight": {
        "name": _t("Late Blight", "लेट ब्लाइट (पछेती झुलसा)", "लेट ब्लाइट (उशिरा येणारा करपा)"),
        "cause": _t("Water mould (fungus-like)", "जलीय फफूंद जैसा रोगाणु", "बुरशीसारखा सूक्ष्मजीव (जलीय बुरशी)"),
        "symptoms": _t(
            "Large, dark, water-soaked patches that spread fast; white mould may appear under the leaf in damp weather.",
            "बड़े, गहरे, पानी से भीगे धब्बे जो तेज़ी से फैलते हैं; नमी में पत्ती के नीचे सफेद फफूंद दिख सकती है।",
            "मोठे, गडद, पाणी भिजल्यासारखे डाग जे वेगाने पसरतात; दमट हवामानात पानाच्या खालच्या बाजूला पांढरी बुरशी दिसू शकते."),
        "steps": _t(
            ["Act fast: in cool, humid weather it can destroy a field within days.",
             "Uproot and destroy infected plants; do not leave them in the field.",
             "Spray metalaxyl + mancozeb; use mancozeb alone as a preventive spray."],
            ["तुरंत कदम उठाएँ: ठंडे, नम मौसम में यह कुछ ही दिनों में खेत बर्बाद कर सकता है।",
             "संक्रमित पौधों को उखाड़कर नष्ट करें; उन्हें खेत में न छोड़ें।",
             "मेटालैक्सिल + मैंकोज़ेब का छिड़काव करें; बचाव के लिए केवल मैंकोज़ेब छिड़कें।"],
            ["त्वरित कृती करा: थंड, दमट हवामानात हा रोग काही दिवसांत शेत उद्ध्वस्त करू शकतो.",
             "बाधित झाडे उपटून नष्ट करा; ती शेतात सोडू नका.",
             "मेटालॅक्सिल + मॅन्कोझेब फवारा; प्रतिबंधासाठी फक्त मॅन्कोझेब फवारा."]),
    },
    "early_blight": {
        "name": _t("Early Blight", "अर्ली ब्लाइट (अगेती झुलसा)", "अर्ली ब्लाइट (लवकर येणारा करपा)"),
        "cause": _t("Fungus (Alternaria)", "फफूंद (अल्टरनेरिया)", "बुरशी (अल्टरनेरिया)"),
        "symptoms": _t(
            "Brown spots with ring-like (target) patterns, usually on older leaves first; leaves may yellow and drop.",
            "भूरे धब्बे जिनमें छल्लेदार (निशाने जैसा) पैटर्न होता है, आमतौर पर पहले पुरानी पत्तियों पर; पत्तियाँ पीली होकर गिर सकती हैं।",
            "तपकिरी डाग ज्यात कड्यांचा (निशाण्यासारखा) नमुना दिसतो, सहसा आधी जुन्या पानांवर; पाने पिवळी होऊन गळू शकतात."),
        "steps": _t(
            ["Remove and destroy badly affected leaves.",
             "Spray mancozeb or chlorothalonil as per the label; repeat every 7–10 days.",
             "Water at the base, avoid wetting leaves, and rotate crops next season."],
            ["ज़्यादा प्रभावित पत्तियों को तोड़कर नष्ट करें।",
             "लेबल के अनुसार मैंकोज़ेब या क्लोरोथैलोनिल का छिड़काव करें; हर 7–10 दिन में दोहराएँ।",
             "पानी जड़ के पास दें, पत्तियाँ गीली न करें और अगले मौसम में फसल चक्र अपनाएँ।"],
            ["जास्त बाधित पाने काढून नष्ट करा.",
             "लेबलनुसार मॅन्कोझेब किंवा क्लोरोथॅलोनिल फवारा; दर ७–१० दिवसांनी पुन्हा करा.",
             "पाणी बुडाशी द्या, पाने ओली करू नका आणि पुढील हंगामात पीक फेरपालट करा."]),
    },
    "bacterial_spot": {
        "name": _t("Bacterial Spot", "बैक्टीरियल स्पॉट (जीवाणु धब्बा)", "बॅक्टेरियल स्पॉट (जिवाणूजन्य ठिपके)"),
        "cause": _t("Bacteria (Xanthomonas)", "जीवाणु (ज़ैंथोमोनास)", "जिवाणू (झँथोमोनास)"),
        "symptoms": _t(
            "Small, dark, water-soaked spots that may have a yellow halo; spots can dry and tear, and fruit may get rough scabs.",
            "छोटे, गहरे, पानी से भीगे धब्बे जिनके चारों ओर पीला घेरा हो सकता है; धब्बे सूखकर फट सकते हैं और फलों पर खुरदरे दाग पड़ सकते हैं।",
            "लहान, गडद, पाणी भिजल्यासारखे ठिपके ज्यांच्याभोवती पिवळे वलय असू शकते; ठिपके वाळून फाटू शकतात आणि फळांवर खरबरीत डाग पडू शकतात."),
        "steps": _t(
            ["Remove infected leaves and do not touch wet plants.",
             "Spray copper oxychloride (with streptocycline if advised locally) as per the label.",
             "Use clean seed, avoid overhead watering and disinfect tools."],
            ["संक्रमित पत्तियाँ हटाएँ और गीले पौधों को न छुएँ।",
             "लेबल के अनुसार कॉपर ऑक्सीक्लोराइड का छिड़काव करें (स्थानीय सलाह हो तो स्ट्रेप्टोसाइक्लिन के साथ)।",
             "साफ़ बीज इस्तेमाल करें, ऊपर से पानी देने से बचें और औज़ार कीटाणुरहित करें।"],
            ["बाधित पाने काढा आणि ओल्या झाडांना हात लावू नका.",
             "लेबलनुसार कॉपर ऑक्सिक्लोराइड फवारा (स्थानिक सल्ला असल्यास स्ट्रेप्टोसायक्लिनसह).",
             "स्वच्छ बियाणे वापरा, वरून पाणी देणे टाळा आणि अवजारे निर्जंतुक करा."]),
    },
    "leaf_mold": {
        "name": _t("Leaf Mold", "लीफ मोल्ड (पत्ती फफूंद)", "लीफ मोल्ड (पानावरील बुरशी)"),
        "cause": _t("Fungus (Passalora fulva)", "फफूंद (पैसालोरा फुल्वा)", "बुरशी (पॅसालोरा फुल्वा)"),
        "symptoms": _t(
            "Pale green or yellow spots on top of the leaf and olive-grey velvety mould underneath, mostly in humid conditions.",
            "पत्ती के ऊपर हल्के हरे या पीले धब्बे और नीचे जैतूनी-स्लेटी मखमली फफूंद, खासकर नमी में।",
            "पानाच्या वरच्या बाजूला फिकट हिरवे किंवा पिवळे डाग आणि खाली ऑलिव्ह-राखाडी मखमली बुरशी, विशेषतः दमट वातावरणात."),
        "steps": _t(
            ["Improve airflow: prune lower leaves and space plants.",
             "Reduce humidity; water in the morning and keep leaves dry.",
             "Spray chlorothalonil or mancozeb as per the label if it spreads."],
            ["हवा का प्रवाह बढ़ाएँ: निचली पत्तियाँ छाँटें और पौधों में दूरी रखें।",
             "नमी कम करें; सुबह पानी दें और पत्तियाँ सूखी रखें।",
             "फैलने पर लेबल के अनुसार क्लोरोथैलोनिल या मैंकोज़ेब छिड़कें।"],
            ["हवा खेळती ठेवा: खालची पाने छाटा आणि झाडांमध्ये अंतर ठेवा.",
             "आर्द्रता कमी करा; सकाळी पाणी द्या आणि पाने कोरडी ठेवा.",
             "रोग पसरल्यास लेबलनुसार क्लोरोथॅलोनिल किंवा मॅन्कोझेब फवारा."]),
    },
    "septoria": {
        "name": _t("Septoria Leaf Spot", "सेप्टोरिया पत्ती धब्बा", "सेप्टोरिया पानावरील ठिपके"),
        "cause": _t("Fungus (Septoria lycopersici)", "फफूंद (सेप्टोरिया लाइकोपर्सिकी)", "बुरशी (सेप्टोरिया लायकोपर्सिकी)"),
        "symptoms": _t(
            "Many small round spots with grey-white centres and dark edges, mostly on lower leaves; leaves yellow and drop.",
            "कई छोटे गोल धब्बे जिनका केंद्र स्लेटी-सफेद और किनारे गहरे होते हैं, ज़्यादातर निचली पत्तियों पर; पत्तियाँ पीली होकर गिरती हैं।",
            "अनेक लहान गोल ठिपके ज्यांचा मध्यभाग राखाडी-पांढरा आणि कडा गडद असतात, बहुतेक खालच्या पानांवर; पाने पिवळी होऊन गळतात."),
        "steps": _t(
            ["Remove infected lower leaves and destroy them.",
             "Spray mancozeb or chlorothalonil as per the label every 7–10 days.",
             "Avoid wetting leaves; mulch the soil and rotate crops."],
            ["संक्रमित निचली पत्तियाँ हटाकर नष्ट करें।",
             "लेबल के अनुसार हर 7–10 दिन में मैंकोज़ेब या क्लोरोथैलोनिल छिड़कें।",
             "पत्तियाँ गीली न करें; मिट्टी पर मल्चिंग करें और फसल चक्र अपनाएँ।"],
            ["बाधित खालची पाने काढून नष्ट करा.",
             "लेबलनुसार दर ७–१० दिवसांनी मॅन्कोझेब किंवा क्लोरोथॅलोनिल फवारा.",
             "पाने ओली करू नका; जमिनीवर आच्छादन करा आणि पीक फेरपालट करा."]),
    },
    "spider_mites": {
        "name": _t("Spider Mites", "स्पाइडर माइट (मकड़ी)", "स्पायडर माइट (कोळी)"),
        "cause": _t("Tiny sap-sucking mites (a pest)", "रस चूसने वाले सूक्ष्म माइट (कीट)", "रस शोषणारे सूक्ष्म कोळी (कीड)"),
        "symptoms": _t(
            "Tiny yellow or white speckles and fine webbing under the leaves; leaves turn bronze, dry and fall in hot, dry weather.",
            "छोटे पीले या सफेद दाने और पत्तियों के नीचे बारीक जाला; गर्म, सूखे मौसम में पत्तियाँ काँसे जैसी होकर सूखती और गिरती हैं।",
            "लहान पिवळे किंवा पांढरे ठिपके आणि पानांच्या खाली बारीक जाळे; उष्ण, कोरड्या हवामानात पाने कांस्य रंगाची होऊन वाळतात व गळतात."),
        "steps": _t(
            ["Spray water forcefully under the leaves to wash mites off.",
             "Use neem oil or a miticide (e.g. abamectin or wettable sulphur) as per the label.",
             "Avoid dusty, water-stressed conditions and remove heavily infested leaves."],
            ["माइट हटाने के लिए पत्तियों के नीचे तेज़ पानी की धार छोड़ें।",
             "लेबल के अनुसार नीम तेल या माइटनाशक (जैसे एबामेक्टिन या घुलनशील गंधक) इस्तेमाल करें।",
             "धूल और पानी की कमी से बचें तथा बहुत प्रभावित पत्तियाँ हटा दें।"],
            ["कोळी धुवून काढण्यासाठी पानांच्या खालच्या बाजूला जोरात पाण्याचा फवारा मारा.",
             "लेबलनुसार कडुनिंब तेल किंवा कोळीनाशक (उदा. अबामेक्टिन किंवा पाण्यात मिसळणारे गंधक) वापरा.",
             "धूळ आणि पाण्याचा ताण टाळा आणि जास्त प्रादुर्भाव झालेली पाने काढा."]),
    },
    "target_spot": {
        "name": _t("Target Spot", "टारगेट स्पॉट (निशाना धब्बा)", "टार्गेट स्पॉट (निशाणासारखे ठिपके)"),
        "cause": _t("Fungus (Corynespora cassiicola)", "फफूंद (कोराइनेस्पोरा)", "बुरशी (कोरायनेस्पोरा)"),
        "symptoms": _t(
            "Brown spots with concentric rings (like a target) on leaves, stems and fruit; leaves may yellow and drop.",
            "पत्तियों, तनों और फलों पर भूरे धब्बे जिनमें गोल छल्ले (निशाने जैसे) होते हैं; पत्तियाँ पीली होकर गिर सकती हैं।",
            "पाने, खोड आणि फळांवर तपकिरी ठिपके ज्यात गोल कडी (निशाण्यासारखी) दिसतात; पाने पिवळी होऊन गळू शकतात."),
        "steps": _t(
            ["Remove infected leaves and fallen plant debris.",
             "Spray chlorothalonil or mancozeb as per the label and improve airflow.",
             "Water at the base and avoid crowding the plants."],
            ["संक्रमित पत्तियाँ और गिरे हुए पौध अवशेष हटाएँ।",
             "लेबल के अनुसार क्लोरोथैलोनिल या मैंकोज़ेब छिड़कें और हवा का प्रवाह बढ़ाएँ।",
             "पानी जड़ के पास दें और पौधों को घना न लगाएँ।"],
            ["बाधित पाने आणि पडलेला पालापाचोळा काढा.",
             "लेबलनुसार क्लोरोथॅलोनिल किंवा मॅन्कोझेब फवारा आणि हवा खेळती ठेवा.",
             "पाणी बुडाशी द्या आणि झाडे दाट लावू नका."]),
    },
    "ylcv": {
        "name": _t("Yellow Leaf Curl Virus", "पीला पत्ती मरोड़ वायरस", "पिवळा पर्णगुच्छ (लीफ कर्ल) विषाणू"),
        "cause": _t("Virus spread by whiteflies", "सफेद मक्खी से फैलने वाला वायरस", "पांढऱ्या माशीमुळे पसरणारा विषाणू"),
        "symptoms": _t(
            "Leaves curl upward and turn yellow, plants stay stunted and give few fruits.",
            "पत्तियाँ ऊपर की ओर मुड़कर पीली हो जाती हैं, पौधे बौने रहते हैं और फल कम लगते हैं।",
            "पाने वरच्या बाजूला गुंडाळून पिवळी होतात, झाडे खुजी राहतात आणि फळे कमी लागतात."),
        "steps": _t(
            ["There is no cure: uproot and destroy infected plants early.",
             "Control whiteflies with yellow sticky traps, neem oil or imidacloprid as per the label.",
             "Use virus-tolerant varieties and cover nurseries with insect-proof net."],
            ["इसका इलाज नहीं है: संक्रमित पौधों को जल्दी उखाड़कर नष्ट करें।",
             "पीले चिपचिपे जाल, नीम तेल या लेबल के अनुसार इमिडाक्लोप्रिड से सफेद मक्खी नियंत्रित करें।",
             "वायरस-सहनशील किस्में लगाएँ और नर्सरी को कीट-रोधी जाली से ढकें।"],
            ["यावर उपचार नाही: बाधित झाडे लवकर उपटून नष्ट करा.",
             "पिवळे चिकट सापळे, कडुनिंब तेल किंवा लेबलनुसार इमिडाक्लोप्रिडने पांढरी माशी नियंत्रित करा.",
             "विषाणू-सहनशील वाण लावा आणि रोपवाटिका कीटकरोधक जाळीने झाका."]),
    },
    "mosaic": {
        "name": _t("Mosaic Virus", "मोज़ेक वायरस", "मोझेक विषाणू"),
        "cause": _t("Virus (spreads by touch, tools and seed)", "वायरस (छूने, औज़ारों और बीज से फैलता है)", "विषाणू (स्पर्श, अवजारे आणि बियाण्यांमधून पसरतो)"),
        "symptoms": _t(
            "Light and dark green mottled patches, curled or distorted leaves and stunted growth.",
            "हल्के और गहरे हरे चितकबरे धब्बे, मुड़ी या विकृत पत्तियाँ और रुका हुआ विकास।",
            "फिकट आणि गडद हिरवे ठिपकेदार पट्टे, गुंडाळलेली किंवा विकृत पाने आणि खुंटलेली वाढ."),
        "steps": _t(
            ["There is no cure: remove and destroy infected plants.",
             "Wash hands and disinfect tools; avoid handling plants after tobacco.",
             "Control aphids and whiteflies and use certified, virus-free seed."],
            ["इसका इलाज नहीं है: संक्रमित पौधों को हटाकर नष्ट करें।",
             "हाथ धोएँ और औज़ार कीटाणुरहित करें; तंबाकू छूने के बाद पौधों को न छुएँ।",
             "माहू और सफेद मक्खी नियंत्रित करें तथा प्रमाणित, वायरस-मुक्त बीज इस्तेमाल करें।"],
            ["यावर उपचार नाही: बाधित झाडे काढून नष्ट करा.",
             "हात धुवा आणि अवजारे निर्जंतुक करा; तंबाखू हाताळल्यानंतर झाडांना हात लावू नका.",
             "मावा आणि पांढरी माशी नियंत्रित करा आणि प्रमाणित, विषाणूमुक्त बियाणे वापरा."]),
    },
    "gray_leaf_spot": {
        "name": _t("Gray Leaf Spot", "ग्रे लीफ स्पॉट (स्लेटी पत्ती धब्बा)", "ग्रे लीफ स्पॉट (राखाडी ठिपके)"),
        "cause": _t("Fungus (Cercospora)", "फफूंद (सर्कोस्पोरा)", "बुरशी (सर्कोस्पोरा)"),
        "symptoms": _t(
            "Long, narrow, rectangular grey-tan spots running along the leaf veins, mostly in warm, humid weather.",
            "पत्ती की नसों के साथ लंबे, पतले, आयताकार स्लेटी-भूरे धब्बे, खासकर गर्म और नम मौसम में।",
            "पानाच्या शिरांच्या दिशेने लांब, अरुंद, आयताकृती राखाडी-तपकिरी ठिपके, विशेषतः उष्ण व दमट हवामानात."),
        "steps": _t(
            ["Rotate crops and bury or remove old corn residue.",
             "Choose tolerant hybrids and avoid dense planting.",
             "If severe, spray a fungicide such as azoxystrobin or propiconazole as per the label."],
            ["फसल चक्र अपनाएँ और मक्का के पुराने अवशेष दबाएँ या हटाएँ।",
             "सहनशील संकर किस्में चुनें और घनी बुवाई से बचें।",
             "ज़्यादा प्रकोप हो तो लेबल के अनुसार एज़ॉक्सीस्ट्रोबिन या प्रोपिकोनाज़ोल जैसी फफूंदनाशक दवा छिड़कें।"],
            ["पीक फेरपालट करा आणि मक्याचे जुने अवशेष गाडा किंवा काढा.",
             "सहनशील संकरित वाण निवडा आणि दाट लागवड टाळा.",
             "प्रादुर्भाव जास्त असल्यास लेबलनुसार अझॉक्सिस्ट्रोबिन किंवा प्रोपिकोनॅझोलसारखे बुरशीनाशक फवारा."]),
    },
    "common_rust": {
        "name": _t("Common Rust", "कॉमन रस्ट (सामान्य रतुआ)", "कॉमन रस्ट (तांबेरा)"),
        "cause": _t("Fungus (Puccinia sorghi)", "फफूंद (पक्सीनिया सोर्घी)", "बुरशी (पक्सिनिया सोर्घी)"),
        "symptoms": _t(
            "Small reddish-brown powdery pustules on both sides of the leaf; heavily infected leaves dry out.",
            "पत्ती के दोनों ओर छोटे लाल-भूरे पाउडर जैसे उभार; ज़्यादा संक्रमित पत्तियाँ सूख जाती हैं।",
            "पानाच्या दोन्ही बाजूंना लहान लालसर-तपकिरी भुकटीसारखे फोड; जास्त बाधित पाने वाळतात."),
        "steps": _t(
            ["Plant resistant or tolerant hybrids.",
             "Spray mancozeb or a triazole fungicide (e.g. propiconazole) as per the label when pustules first appear.",
             "Avoid late sowing and remove volunteer corn plants nearby."],
            ["रोग-प्रतिरोधी या सहनशील संकर किस्में लगाएँ।",
             "फोड़े दिखते ही लेबल के अनुसार मैंकोज़ेब या ट्राइज़ोल फफूंदनाशक (जैसे प्रोपिकोनाज़ोल) छिड़कें।",
             "देर से बुवाई से बचें और आसपास अपने-आप उगे मक्का के पौधे हटाएँ।"],
            ["रोगप्रतिकारक किंवा सहनशील संकरित वाण लावा.",
             "फोड दिसताच लेबलनुसार मॅन्कोझेब किंवा ट्रायझोल बुरशीनाशक (उदा. प्रोपिकोनॅझोल) फवारा.",
             "उशिरा पेरणी टाळा आणि आजूबाजूची आपोआप उगवलेली मक्याची रोपे काढा."]),
    },
    "northern_blight": {
        "name": _t("Northern Leaf Blight", "नॉर्दर्न लीफ ब्लाइट (उत्तरी झुलसा)", "नॉर्दर्न लीफ ब्लाइट (पानांचा करपा)"),
        "cause": _t("Fungus (Exserohilum turcicum)", "फफूंद (एक्सरोहिलम टर्सिकम)", "बुरशी (एक्सेरोहिलम टर्सिकम)"),
        "symptoms": _t(
            "Long, cigar-shaped grey-green to tan lesions that can join together and burn large areas of the leaf.",
            "लंबे, सिगार जैसे स्लेटी-हरे से भूरे घाव जो जुड़कर पत्ती के बड़े हिस्से को झुलसा सकते हैं।",
            "लांब, सिगारसारखे राखाडी-हिरवे ते तपकिरी चट्टे जे एकत्र येऊन पानाचा मोठा भाग करपवू शकतात."),
        "steps": _t(
            ["Use resistant hybrids and rotate crops.",
             "Remove or bury infected crop residue after harvest.",
             "Spray mancozeb or propiconazole as per the label if the upper leaves are affected."],
            ["रोग-प्रतिरोधी संकर किस्में लगाएँ और फसल चक्र अपनाएँ।",
             "कटाई के बाद संक्रमित अवशेष हटाएँ या दबा दें।",
             "ऊपरी पत्तियाँ प्रभावित हों तो लेबल के अनुसार मैंकोज़ेब या प्रोपिकोनाज़ोल छिड़कें।"],
            ["रोगप्रतिकारक संकरित वाण लावा आणि पीक फेरपालट करा.",
             "काढणीनंतर बाधित अवशेष काढा किंवा गाडून टाका.",
             "वरची पाने बाधित झाल्यास लेबलनुसार मॅन्कोझेब किंवा प्रोपिकोनॅझोल फवारा."]),
    },
}

# Common texts that depend on the language only
UI = {
    "en": {
        "badges": ["📴 100% Offline", "🗣️ English · हिन्दी · मराठी", "💊 Disease + Remedy", "⚡ MobileNetV2 CNN"],
        "kicker": "AI · LEAF HEALTH SCANNER",
        "tagline": "Snap a leaf, know the disease: your offline AI crop doctor",
        "how": "✨ HOW IT WORKS",
        "steps": ["Snap or upload a leaf photo", "AI checks it right on your device", "Get the disease and its remedy"],
        "crops": "🌾 SUPPORTED CROPS",
        "more": "➕ More crops coming in the next version",
        "choose": "📸 HOW DO YOU WANT TO ADD THE LEAF PHOTO?",
        "opt_cam": "📷 Take a photo", "opt_up": "🖼️ Upload from gallery",
        "cam_label": "Take a photo of a single leaf", "up_label": "Choose a leaf photo (JPG / PNG)",
        "result": "🩺 RESULT",
        "detected": "⚠️ DISEASE DETECTED", "healthy": "✅ HEALTHY LEAF", "unsure": "🤔 NOT SURE",
        "confidence": "CONFIDENCE", "crop": "Crop", "cause": "Cause",
        "symptoms": "🔍 Symptoms", "todo": "💊 WHAT TO DO",
        "disclaimer": "ℹ️ Use any pesticide only at the dose written on its label. For serious cases, contact your local agriculture officer or Krishi Vigyan Kendra (KVK).",
        "download": "📄 Download report",
        "analysed": "⚡ Analysed in {ms} ms, fully offline",
        "footer": "Plant Doctor · EDI Project 1 · VIT Pune",
        "unsure_title": "Could not identify clearly",
        "unsure_text": "Retake the photo: one leaf, daylight, plain background, leaf filling most of the frame. Remember, only corn, bell pepper, potato and tomato leaves are supported.",
        "best_guess": "Best guess",
        "report_title": "Plant Doctor report",
    },
    "hi": {
        "badges": ["📴 100% ऑफ़लाइन", "🗣️ English · हिन्दी · मराठी", "💊 रोग + उपाय", "⚡ MobileNetV2 CNN"],
        "kicker": "AI · पत्ती स्वास्थ्य स्कैनर",
        "tagline": "पत्ती की फोटो लें, रोग जानें: आपका ऑफ़लाइन AI फसल डॉक्टर",
        "how": "✨ यह कैसे काम करता है",
        "steps": ["पत्ती की फोटो लें या अपलोड करें", "AI आपके डिवाइस पर ही जाँच करता है", "रोग और उसका उपाय पाएँ"],
        "crops": "🌾 समर्थित फसलें",
        "more": "➕ अगले संस्करण में और फसलें आएँगी",
        "choose": "📸 पत्ती की फोटो कैसे जोड़ना चाहते हैं?",
        "opt_cam": "📷 फोटो खींचें", "opt_up": "🖼️ गैलरी से अपलोड करें",
        "cam_label": "एक पत्ती की फोटो खींचें", "up_label": "पत्ती की फोटो चुनें (JPG / PNG)",
        "result": "🩺 नतीजा",
        "detected": "⚠️ रोग मिला", "healthy": "✅ स्वस्थ पत्ती", "unsure": "🤔 पक्का नहीं",
        "confidence": "भरोसा", "crop": "फसल", "cause": "कारण",
        "symptoms": "🔍 लक्षण", "todo": "💊 क्या करें",
        "disclaimer": "ℹ️ कोई भी कीटनाशक केवल लेबल पर लिखी मात्रा में ही इस्तेमाल करें। गंभीर स्थिति में अपने स्थानीय कृषि अधिकारी या कृषि विज्ञान केंद्र (KVK) से संपर्क करें।",
        "download": "📄 रिपोर्ट डाउनलोड करें",
        "analysed": "⚡ {ms} ms में जाँच पूरी, पूरी तरह ऑफ़लाइन",
        "footer": "Plant Doctor · EDI Project 1 · VIT Pune",
        "unsure_title": "साफ़ पहचान नहीं हो सकी",
        "unsure_text": "फोटो दोबारा लें: एक पत्ती, दिन की रोशनी, सादा पृष्ठभूमि और पत्ती फ्रेम में बड़ी दिखे। ध्यान रहे, केवल मक्का, शिमला मिर्च, आलू और टमाटर की पत्तियाँ समर्थित हैं।",
        "best_guess": "सबसे संभावित",
        "report_title": "Plant Doctor रिपोर्ट",
    },
    "mr": {
        "badges": ["📴 100% ऑफलाइन", "🗣️ English · हिन्दी · मराठी", "💊 रोग + उपाय", "⚡ MobileNetV2 CNN"],
        "kicker": "AI · पान आरोग्य स्कॅनर",
        "tagline": "पानाचा फोटो काढा, रोग ओळखा: तुमचा ऑफलाइन AI पीक डॉक्टर",
        "how": "✨ हे कसे काम करते",
        "steps": ["पानाचा फोटो काढा किंवा अपलोड करा", "AI तुमच्या डिव्हाइसवरच तपासते", "रोग आणि त्यावरील उपाय मिळवा"],
        "crops": "🌾 समर्थित पिके",
        "more": "➕ पुढील आवृत्तीत आणखी पिके येणार",
        "choose": "📸 पानाचा फोटो कसा जोडायचा आहे?",
        "opt_cam": "📷 फोटो काढा", "opt_up": "🖼️ गॅलरीतून अपलोड करा",
        "cam_label": "एका पानाचा फोटो काढा", "up_label": "पानाचा फोटो निवडा (JPG / PNG)",
        "result": "🩺 निकाल",
        "detected": "⚠️ रोग आढळला", "healthy": "✅ निरोगी पान", "unsure": "🤔 खात्री नाही",
        "confidence": "खात्री", "crop": "पीक", "cause": "कारण",
        "symptoms": "🔍 लक्षणे", "todo": "💊 काय करावे",
        "disclaimer": "ℹ️ कोणतेही कीटकनाशक फक्त लेबलवर लिहिलेल्या मात्रेतच वापरा. गंभीर प्रकरणांत स्थानिक कृषी अधिकारी किंवा कृषी विज्ञान केंद्र (KVK) यांच्याशी संपर्क साधा.",
        "download": "📄 अहवाल डाउनलोड करा",
        "analysed": "⚡ {ms} ms मध्ये तपासणी पूर्ण, पूर्णपणे ऑफलाइन",
        "footer": "Plant Doctor · EDI Project 1 · VIT Pune",
        "unsure_title": "स्पष्ट ओळख पटली नाही",
        "unsure_text": "फोटो पुन्हा काढा: एकच पान, दिवसाचा प्रकाश, साधी पार्श्वभूमी आणि पान फ्रेममध्ये मोठे दिसावे. लक्षात ठेवा, फक्त मका, ढोबळी मिरची, बटाटा आणि टोमॅटोची पाने समर्थित आहेत.",
        "best_guess": "सर्वाधिक शक्यता",
        "report_title": "Plant Doctor अहवाल",
    },
}
