def translate(text: str, target_lang: str) -> str:
    translations = {
        "te": {  # Telugu
            #crop recommendations
            "Rice is recommended because High rainfall & humidity.": "అధిక వర్షపాతం మరియు తేమ కారణంగా బియ్యం సిఫార్సు చేయబడింది.",
            "Wheat is recommended because Alluvial soil supports wheat in winter.": "శీతాకాలంలో గోధుమలకు అనుకూలమైన అల్యూవియల్ మట్టి కారణంగా గోధుమలు సిఫార్సు చేయబడింది.",
            "Cotton is recommended because Black soil is ideal for cotton in monsoon.": "మాన్సూన్‌లో నల్ల మట్టి పత్తికి అనుకూలంగా ఉండటంతో పత్తి సిఫార్సు చేయబడింది.",
            "Groundnut is recommended because Red soil favors groundnut in summer.": "ఎరుపు మట్టి వేసవిలో వేరుశనగకు అనుకూలంగా ఉండటంతో వేరుశనగ సిఫార్సు చేయబడింది.",
            "Cashew is recommended because Laterite soil suits cashew in monsoon.": "మాన్సూన్‌లో లేటరైట్ మట్టి జీడిపప్పుకు అనుకూలంగా ఉండటంతో జీడిపప్పు సిఫార్సు చేయబడింది.",
            "Bajra is recommended because Desert soil supports bajra in arid conditions.": "ఎడారి మట్టి పొడి పరిస్థితుల్లో బజ్రాకు అనుకూలంగా ఉండటంతో బజ్రా సిఫార్సు చేయబడింది.",
            "Tea is recommended because Mountain soil is suitable for tea in summer.": "వేసవిలో పర్వత మట్టి టీకి అనుకూలంగా ఉండటంతో టీ సిఫార్సు చేయబడింది.",
            "Tomato is recommended because Moderate conditions.": "మధ్యస్థ పరిస్థితుల కారణంగా టమోటా సిఫార్సు చేయబడింది.",
            "Maize is recommended because Versatile crop for mixed conditions.": "మిశ్రమ పరిస్థితులకు అనువైన పంట కావడంతో మక్కజొన్న సిఫార్సు చేయబడింది.",
            "Sugarcane is recommended because Clay soil retains moisture for sugarcane.": "కలిమట్టి తేమను నిలుపుకోవడం వల్ల చెరకు సిఫార్సు చేయబడింది.",
            "Potato is recommended because Sandy soil is good for potato in cool season.": "చల్లని కాలంలో ఇసుక మట్టి బంగాళాదుంపకు అనుకూలంగా ఉండటంతో బంగాళాదుంప సిఫార్సు చేయబడింది.",
            "Vegetables are recommended because Peaty soil is rich in organic matter.": "పీట్ మట్టి సేంద్రియ పదార్థాలతో సమృద్ధిగా ఉండటంతో కూరగాయలు సిఫార్సు చేయబడింది.",
            #farming tips
            "Tip: Ensure proper irrigation": "💧 సరైన నీటిపారుదల చేయండి",
            "Tip: Rotate with legumes for soil health": "🌱 నేల ఆరోగ్యం కోసం పప్పు పంటలతో మారుస్తూ సాగు చేయండి",
            "Tip: Use organic fertilizers": "🌿 సేంద్రియ ఎరువులు ఉపయోగించండి",
            "Tip: Protect crops from pests": "🪲 పంటలను పురుగుల నుండి రక్షించండి",
            "Tip: Harvest at the right time": "⏳ సరైన సమయంలో కోత చేయండి",
            "Tip: Maintain soil moisture": "💦 నేల తేమను నిలుపుకోండి"
        },
        "hi": {  # Hindi
            #crop recommendations
            "Rice is recommended because High rainfall & humidity.": "अधिक वर्षा और आर्द्रता के कारण चावल की सिफारिश की जाती है।",
            "Wheat is recommended because Alluvial soil supports wheat in winter.": "सर्दियों में गेहूं के लिए उपयुक्त जलोढ़ मिट्टी के कारण गेहूं की सिफारिश की जाती है।",
            "Cotton is recommended because Black soil is ideal for cotton in monsoon.": "मानसून में काली मिट्टी कपास के लिए उपयुक्त होने के कारण कपास की सिफारिश की जाती है।",
            "Groundnut is recommended because Red soil favors groundnut in summer.": "गर्मी में लाल मिट्टी मूंगफली के लिए उपयुक्त होने के कारण मूंगफली की सिफारिश की जाती है।",
            "Cashew is recommended because Laterite soil suits cashew in monsoon.": "मानसून में लेटेराइट मिट्टी काजू के लिए उपयुक्त होने के कारण काजू की सिफारिश की जाती है।",
            "Bajra is recommended because Desert soil supports bajra in arid conditions.": "रेगिस्तानी मिट्टी शुष्क परिस्थितियों में बाजरा के लिए उपयुक्त होने के कारण बाजरा की सिफारिश की जाती है।",
            "Tea is recommended because Mountain soil is suitable for tea in summer.": "गर्मी में पहाड़ी मिट्टी चाय के लिए उपयुक्त होने के कारण चाय की सिफारिश की जाती है।",
            "Tomato is recommended because Moderate conditions.": "मध्यम परिस्थितियों के कारण टमाटर की सिफारिश की जाती है।",
            "Maize is recommended because Versatile crop for mixed conditions.": "मिश्रित परिस्थितियों के लिए उपयुक्त होने के कारण मक्का की सिफारिश की जाती है।",
            "Sugarcane is recommended because Clay soil retains moisture for sugarcane.": "काली मिट्टी नमी बनाए रखने के कारण गन्ने की सिफारिश की जाती है।",
            "Potato is recommended because Sandy soil is good for potato in cool season.": "ठंडे मौसम में रेतीली मिट्टी आलू के लिए उपयुक्त होने के कारण आलू की सिफारिश की जाती है।",
            "Vegetables are recommended because Peaty soil is rich in organic matter.": "पीट मिट्टी सेंद्रिय पदार्थों से भरपूर होने के कारण सब्जियों की सिफारिश की जाती है।",
            #farming tips
            "Tip: Ensure proper irrigation": "💧 उचित सिंचाई सुनिश्चित करें",
            "Tip: Rotate with legumes for soil health": "🌱 मिट्टी के स्वास्थ्य के लिए दलहनों के साथ फसल चक्र अपनाएं",
            "Tip: Use organic fertilizers": "🌿 जैविक खाद का उपयोग करें",
            "Tip: Protect crops from pests": "🪲 फसलों को कीटों से बचाएं",
            "Tip: Harvest at the right time": "⏳ सही समय पर कटाई करें",
            "Tip: Maintain soil moisture": "💦 मिट्टी की नमी बनाए रखें"
        }
    }
    return translations.get(target_lang, {}).get(text, text)


UI_STRINGS = {
    "English": {
        "title": "🌾 Smart Farmer Assistant",
        "choose_language": "Choose language",
        "choose_soil": "Choose soil type",
        "soil_options": [
            "Alluvial soil", "Black soil", "Red soil", "Laterite soil",
            "Desert soil", "Mountain soil", "Sandy soil", "Clay soil",
            "Loamy soil", "Peaty soil"
        ],
        "choose_season": "Choose season/month",
        "season_options": [
            "January","February","March","April","May","June",
            "July","August","September","October","November","December"
        ],
        "quick_city": "Quick select city",
        "city_options": ["Vijayawada","Visakhapatnam","Hyderabad","Delhi","Chennai","Mumbai"],
        "custom_city": "Or type another city",
        "button": "Get Recommendation",
        "weather": "Weather",
        "recommendation": "Recommendation",
        "advice": "Advice",
        "weather_labels": ["Temperature", "Humidity", "Rain Chance"]
    },
    "Telugu": {
        "title": "🌾 స్మార్ట్ రైతు సహాయకుడు",
        "choose_language": "భాషను ఎంచుకోండి",
        "choose_soil": "మట్టి రకం ఎంచుకోండి",
        "soil_options": [
            "అల్యూవియల్ మట్టి","నల్ల మట్టి","ఎరుపు మట్టి","లేటరైట్ మట్టి",
            "ఎడారి మట్టి","పర్వత మట్టి","ఇసుక మట్టి","కలిమట్టి",
            "లోమీ మట్టి","పీట్ మట్టి"
        ],
        "choose_season": "ఋతువు/నెల ఎంచుకోండి",
        "season_options": [
            "జనవరి","ఫిబ్రవరి","మార్చి","ఏప్రిల్","మే","జూన్",
            "జూలై","ఆగస్టు","సెప్టెంబర్","అక్టోబర్","నవంబర్","డిసెంబర్"
        ],
        "quick_city": "త్వరిత నగర ఎంపిక",
        "city_options": ["విజయవాడ","విశాఖపట్నం","హైదరాబాద్","ఢిల్లీ","చెన్నై","ముంబై"],
        "custom_city": "లేదా మరో నగరాన్ని టైప్ చేయండి",
        "button": "సిఫార్సు పొందండి",
        "weather": "వాతావరణం",
        "recommendation": "సిఫార్సు",
        "advice": "సలహా",
        "weather_labels": ["ఉష్ణోగ్రత", "తేమ", "వర్షం అవకాశం"]
    },
    "Hindi": {
        "title": "🌾 स्मार्ट किसान सहायक",
        "choose_language": "भाषा चुनें",
        "choose_soil": "मिट्टी का प्रकार चुनें",
        "soil_options": [
            "जलोढ़ मिट्टी","काली मिट्टी","लाल मिट्टी","लेटेराइट मिट्टी",
            "रेगिस्तानी मिट्टी","पर्वतीय मिट्टी","रेतीली मिट्टी","चिकनी मिट्टी",
            "दोमट मिट्टी","पीट मिट्टी"
        ],
        "choose_season": "ऋतु/महीना चुनें",
        "season_options": [
            "जनवरी","फरवरी","मार्च","अप्रैल","मई","जून",
            "जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"
        ],
        "quick_city": "त्वरित शहर चयन",
        "city_options": ["विजयवाड़ा","विशाखापत्तनम","हैदराबाद","दिल्ली","चेन्नई","मुंबई"],
        "custom_city": "या कोई अन्य शहर टाइप करें",
        "button": "सिफारिश प्राप्त करें",
        "weather": "मौसम",
        "recommendation": "सिफारिश",
        "advice": "सलाह",
        "weather_labels": ["तापमान", "आर्द्रता", "वर्षा संभावना"]
    }
}
SOIL_MAP = {
    "Telugu": {
        "అల్యూవియల్ మట్టి": "Alluvial soil",
        "నల్ల మట్టి": "Black soil",
        "ఎరుపు మట్టి": "Red soil",
        "లేటరైట్ మట్టి": "Laterite soil",
        "ఎడారి మట్టి": "Desert soil",
        "పర్వత మట్టి": "Mountain soil",
        "ఇసుక మట్టి": "Sandy soil",
        "కలిమట్టి": "Clay soil",
        "లోమీ మట్టి": "Loamy soil",
        "పీట్ మట్టి": "Peaty soil"
    },
    "Hindi": {
        "जलोढ़ मिट्टी": "Alluvial soil",
        "काली मिट्टी": "Black soil",
        "लाल मिट्टी": "Red soil",
        "लेटेराइट मिट्टी": "Laterite soil",
        "रेगिस्तानी मिट्टी": "Desert soil",
        "पर्वतीय मिट्टी": "Mountain soil",
        "रेतीली मिट्टी": "Sandy soil",
        "चिकनी मिट्टी": "Clay soil",
        "दोमट मिट्टी": "Loamy soil",
        "पीट मिट्टी": "Peaty soil"
    }
}

SEASON_MAP = {
    "Telugu": {
        "జనవరి": "January","ఫిబ్రవరి": "February","మార్చి": "March","ఏప్రిల్": "April",
        "మే": "May","జూన్": "June","జూలై": "July","ఆగస్టు": "August",
        "సెప్టెంబర్": "September","అక్టోబర్": "October","నవంబర్": "November","డిసెంబర్": "December"
    },
    "Hindi": {
        "जनवरी": "January","फरवरी": "February","मार्च": "March","अप्रैल": "April",
        "मई": "May","जून": "June","जुलाई": "July","अगस्त": "August",
        "सितंबर": "September","अक्टूबर": "October","नवंबर": "November","दिसंबर": "December"
    }
}

CITY_MAP = {
    "Telugu": {
        "విజయవాడ": "Vijayawada","విశాఖపట్నం": "Visakhapatnam","హైదరాబాద్": "Hyderabad",
        "ఢిల్లీ": "Delhi","చెన్నై": "Chennai","ముంబై": "Mumbai"
    },
    "Hindi": {
        "विजयवाड़ा": "Vijayawada","विशाखापत्तनम": "Visakhapatnam","हैदराबाद": "Hyderabad",
        "दिल्ली": "Delhi","चेन्नई": "Chennai","मुंबई": "Mumbai"
    }
}


