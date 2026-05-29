from langdetect import detect_langs

languages = {
    "en": "English",
    "fr": "French",
    "es": "Spanish",
    "de": "German",
    "hi": "Hindi",
    "ta": "Tamil",
    "te": "Telugu",
    "so": "Somali"
}

text = input("Enter Text: ")

if len(text) < 15:
    print("Please enter a longer sentence.")

else:

    result = detect_langs(text)

    code = result[0].lang
    confidence = result[0].prob

    print(
        "Detected Language:",
        languages.get(code, code)
    )
