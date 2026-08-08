import datetime
import json
import os
import random
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
import webbrowser
import tkinter as tk
from tkinter import messagebox
from tkinter import TclError

validletters = ['B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'M', 'N', 'P', 'Q', 'R', 'T', 'V', 'W', 'X', 'Y', 'Z', '2', '3', '4', '6', '7', '8', '9']
INVALID_CODES_FILE = "invalid_codes.json"
SEED_INVALID_CODES_FILE = "seed_invalid_codes.txt"
GIVEAWAY_SOURCES_FILE = "giveaway_sources.txt"
SCRIPT_NAME = os.path.basename(__file__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKING_DIR = SCRIPT_DIR
WORKSPACE_DIR_NAME = f"{os.path.splitext(SCRIPT_NAME)[0]}_workspace"
WORKSPACE_DIR = os.path.join(SCRIPT_DIR, WORKSPACE_DIR_NAME)
REQUIRED_RUNTIME_FILES = [INVALID_CODES_FILE, SEED_INVALID_CODES_FILE, GIVEAWAY_SOURCES_FILE]
ERROR_CODES_FILE = "error_codes.txt"

LANGUAGE_OPTIONS = {
    "en": ("English", "English (United States)"),
    "en-GB": ("English (UK)", "English (United Kingdom)"),
    "tlh": ("Klingon", "Klingon (tlhIngan Hol)"),
    "sjn": ("Sindarin", "Sindarin"),
    "mis": ("Dothraki", "Dothraki"),
    "qya": ("High Valyrian", "High Valyrian"),
    "nv": ("Na'vi", "Na'vi"),
    "es": ("Español", "Español (España)"),
    "es-MX": ("Español (México)", "Español (México)"),
    "fr": ("Français", "Français (France)"),
    "fr-CA": ("Français (Canada)", "Français (Canada)"),
    "de": ("Deutsch", "Deutsch (Deutschland)"),
    "de-AT": ("Deutsch (Österreich)", "Deutsch (Österreich)"),
    "it": ("Italiano", "Italiano (Italia)"),
    "pt": ("Português", "Português (Portugal)"),
    "pt-BR": ("Português (Brasil)", "Português (Brasil)"),
    "nl": ("Nederlands", "Nederlands (Nederland)"),
    "nl-BE": ("Nederlands (België)", "Nederlands (België)"),
    "ru": ("Русский", "Русский (Россия)"),
    "uk": ("Українська", "Українська (Україна)"),
    "pl": ("Polski", "Polski (Polska)"),
    "cs": ("Čeština", "Čeština (Česko)"),
    "hu": ("Magyar", "Magyar (Magyarország)"),
    "ro": ("Română", "Română (România)"),
    "bg": ("Български", "Български (България)"),
    "sv": ("Svenska", "Svenska (Sverige)"),
    "no": ("Norsk", "Norsk (Norge)"),
    "da": ("Dansk", "Dansk (Danmark)"),
    "fi": ("Suomi", "Suomi (Suomi)"),
    "el": ("Ελληνικά", "Ελληνικά (Ελλάδα)"),
    "tr": ("Türkçe", "Türkçe (Türkiye)"),
    "ar": ("العربية", "العربية (السعودية)"),
    "he": ("עברית", "עברית (ישראל)"),
    "hi": ("हिंदी", "हिंदी (भारत)"),
    "bn": ("বাংলা", "বাংলা (বাংলাদেশ)"),
    "ta": ("தமிழ்", "தமிழ் (இந்தியா)"),
    "te": ("తెలుగు", "తెలుగు (భారతదేశం)"),
    "zh-CN": ("中文（简体）", "中文（中国）"),
    "zh-TW": ("中文（繁體）", "中文（台灣）"),
    "ja": ("日本語", "日本語（日本）"),
    "ko": ("한국어", "한국어（대한민국)"),
    "vi": ("Tiếng Việt", "Tiếng Việt (Việt Nam)"),
    "th": ("ไทย", "ไทย (ประเทศไทย)"),
    "id": ("Bahasa Indonesia", "Bahasa Indonesia"),
    "ms": ("Bahasa Melayu", "Bahasa Melayu"),
    "ur": ("اردو", "اردو (پاکستان)"),
    "fa": ("فارسی", "فارسی (ایران)"),
    "sr": ("Српски", "Српски (Србија)"),
    "hr": ("Hrvatski", "Hrvatski (Hrvatska)"),
    "sk": ("Slovenčina", "Slovenčina (Slovensko)"),
    "sl": ("Slovenščina", "Slovenščina (Slovenija)"),
    "et": ("Eesti", "Eesti (Eesti)"),
    "lv": ("Latviešu", "Latviešu (Latvija)"),
    "lt": ("Lietuvių", "Lietuvių (Lietuva)"),
    "is": ("Íslenska", "Íslenska (Ísland)"),
    "ca": ("Català", "Català (Espanya)"),
    "eu": ("Euskara", "Euskara"),
    "gl": ("Galego", "Galego"),
    "az": ("Azərbaycanca", "Azərbaycanca"),
    "kk": ("Қазақша", "Қазақша"),
    "ky": ("Кыргызча", "Кыргызча"),
    "uz": ("Oʻzbekcha", "Oʻzbekcha"),
    "mn": ("Монгол", "Монгол"),
    "ne": ("नेपाली", "नेपाली"),
    "si": ("සිංහල", "සිංහල"),
    "my": ("မြန်မာ", "မြန်မာ"),
    "km": ("ភាសាខ្មែរ", "ភាសាខ្មែរ"),
    "lo": ("ລາວ", "ລາວ"),
    "hy": ("Հայերեն", "Հայերեն"),
    "ka": ("ქართული", "ქართული"),
    "am": ("አማርኛ", "አማርኛ"),
    "sw": ("Kiswahili", "Kiswahili"),
    "yo": ("Yorùbá", "Yorùbá"),
    "zu": ("isiZulu", "isiZulu"),
    "xh": ("isiXhosa", "isiXhosa"),
    "af": ("Afrikaans", "Afrikaans"),
    "sq": ("Shqip", "Shqip"),
    "cy": ("Cymraeg", "Cymraeg"),
    "ga": ("Gaeilge", "Gaeilge"),
    "mt": ("Malti", "Malti"),
}

FICTIONAL_TRANSLATIONS = {
    "tlh": {
        "welcome": "nuqneH, Minecraft code checker",
        "welcome_sub": "DaH script chu' terminalvo' Windows PC Daq yItlhut.",
        "language_prompt": "yIchoH language code (for example en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "tlhIngan Hol vIghajbe'pu'. English yIghoS.",
        "language_list": "QumwI' Holpu':",
        "prompt_amount": "Enter the number of codes you want to generate:",
        "invalid_amount": "Please enter a valid whole number.",
        "no_input": "No input received. Please run the script again and enter a number.",
        "stopped": "Stopped by user.",
        "signin_title": "Microsoft lo'laH",
        "signin_window_title": "Microsoft lo'laH",
        "signin_message": "Microsoft lo'laH, gha' Guest mode yIghoS, bIHaD?",
        "signin_button": "qel",
        "signin_help": "tlhIngan Hol vIghajbe' puqloD, qel pa' HolDaq yIghoS.",
        "signin_hint": "nugh: qel pa' HolDaq yIghoS, gha' English version yIghoS.",
        "continue_button": "yIghoS",
        "guest_button": "Guest mode",
        "source_label": "Giveaway sources yIghoS (optional):",
        "source_hint": "Giveaway codes or links yIghoS, line per line.",
        "save_sources": "sources yIghoS",
        "source_saved": "Giveaway sources were saved, and duplicates were removed.",
        "existing_sources_label": "Existing sources:",
        "no_sources_yet": "No giveaway sources saved yet.",
        "signin_browser_title": "qel",
        "signin_browser_message": "qel pa' Daq yIghoS, gha' Continue yIghoS.",
        "closed_title": "Closed",
        "closed_message": "You closed the sign-in window manually. Please reopen it and continue.",
        "saved_title": "Saved",
        "saved_message": "Giveaway sources were saved, and duplicates were removed.",
        "results_title": "Code Results",
        "copy_button": "Copy",
        "copy_success_title": "Copied",
        "copy_success_message": "Code copied to clipboard.",
        "copy_error_title": "Error",
        "copy_error_message": "Could not copy the code.",
        "unexpected_error_title": "Qagh ghaH",
        "unexpected_error_message": "Qagh ghaH.\nError code yIghoS:",
        "fictional_header": "Fun fictional-language translations:",
        "fictional_intro": "A small joke section for famous fictional languages with translations.",
    },
    "sjn": {
        "signin_title": "Microsoft lehtan",
        "signin_window_title": "Microsoft lehtan",
        "signin_message": "Lehtan Microsoft, o lehtan guest mode, amin na.",
        "signin_button": "Lehtan",
        "continue_button": "Lennad",
        "guest_button": "Guest mode",
        "source_label": "Add giveaway sources now (optional):",
        "source_hint": "Enter giveaway codes or links here, one per line.",
        "save_sources": "Save sources",
        "source_saved": "Giveaway sources were saved, and duplicates were removed.",
        "existing_sources_label": "Existing sources:",
        "no_sources_yet": "No giveaway sources saved yet.",
        "signin_browser_title": "Lehtan",
        "signin_browser_message": "Please complete the sign-in in the browser window, then click Continue.",
        "closed_title": "Closed",
        "closed_message": "You closed the sign-in window manually. Please reopen it and continue.",
        "saved_title": "Saved",
        "saved_message": "Giveaway sources were saved, and duplicates were removed.",
        "unexpected_error_title": "Lúth ior",
        "unexpected_error_message": "Lúth ior.\nPlease note this error code:",
    },
    "mis": {
        "signin_title": "Microsoft qiya",
        "signin_window_title": "Microsoft qiya",
        "signin_message": "Qiya Microsoft, or guest mode if you do not want to sign in.",
        "signin_button": "Qiya",
        "continue_button": "Lekh",
        "guest_button": "Guest mode",
        "signin_browser_title": "Qiya",
        "unexpected_error_title": "M'ath ches",
        "unexpected_error_message": "M'ath ches.\nPlease note this error code:",
    },
    "qya": {
        "signin_title": "Microsoft omenta",
        "signin_window_title": "Microsoft omenta",
        "signin_message": "Omenta Microsoft, or guest mode if you do not want to sign in.",
        "signin_button": "Omenta",
        "continue_button": "Tolo",
        "guest_button": "Guest mode",
        "signin_browser_title": "Omenta",
        "unexpected_error_title": "Mára ná",
        "unexpected_error_message": "Mára ná.\nPlease note this error code:",
    },
    "nv": {
        "signin_title": "Microsoft sleyku",
        "signin_window_title": "Microsoft sleyku",
        "signin_message": "Sleyku Microsoft, or guest mode if you do not want to sign in.",
        "signin_button": "Sleyku",
        "continue_button": "Trr",
        "guest_button": "Guest mode",
        "signin_browser_title": "Sleyku",
        "unexpected_error_title": "Kaltxì",
        "unexpected_error_message": "Kaltxì.\nPlease note this error code:",
    },
}

TRANSLATIONS = {
    "en": {
        "welcome": "Minecraft code checker",
        "welcome_sub": "This script can be run from the terminal on any Windows PC.",
        "language_prompt": "Choose a language code (for example en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Language not recognized. Using English.",
        "language_list": "Available languages:",
        "prompt_amount": "Enter the number of codes you want to generate:",
        "invalid_amount": "Please enter a valid whole number.",
        "no_input": "No input received. Please run the script again and enter a number.",
        "stopped": "Stopped by user.",
        "signin_title": "Microsoft Sign In",
        "signin_window_title": "Microsoft sign-in",
        "signin_window_title_fictional": "Microsoft sign-in",
        "signin_message": "Sign in with Microsoft, or use Guest mode if you do not want to sign in.",
        "signin_button": "Open sign-in page",
        "signin_help": "If your language is not English, you can open the sign-in page in your native language or choose the English version.",
        "signin_hint": "Recommended: open the sign-in page in your own country/language version, or use the English version if preferred.",
        "continue_button": "Continue after sign-in",
        "guest_button": "Guest mode",
        "source_label": "Add giveaway sources now (optional):",
        "source_hint": "Enter giveaway codes or links here, one per line.",
        "save_sources": "Save sources",
        "source_saved": "Giveaway sources were saved, and duplicates were removed.",
        "existing_sources_label": "Existing sources:",
        "no_sources_yet": "No giveaway sources saved yet.",
        "signin_browser_title": "Sign in",
        "signin_browser_message": "Please complete the sign-in in the browser window, then click Continue.",
        "closed_title": "Closed",
        "closed_message": "You closed the sign-in window manually. Please reopen it and continue.",
        "saved_title": "Saved",
        "saved_message": "Giveaway sources were saved, and duplicates were removed.",
        "results_title": "Code Results",
        "copy_button": "Copy",
        "copy_success_title": "Copied",
        "copy_success_message": "Code copied to clipboard.",
        "copy_error_title": "Error",
        "copy_error_message": "Could not copy the code.",
        "unexpected_error_title": "Unexpected issue",
        "unexpected_error_message": "An unexpected error occurred.\nPlease note this error code:",
        "signin_window_title_fictional": "Microsoft sign-in",
        "fictional_header": "Fun fictional-language translations:",
        "fictional_intro": "A small joke section for famous fictional languages with translations.",
    },
    "es": {
        "welcome": "Comprobador de códigos de Minecraft",
        "welcome_sub": "Este script se puede ejecutar desde la terminal en cualquier PC con Windows.",
        "language_prompt": "Elige un código de idioma (por ejemplo en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Idioma no reconocido. Se usará el inglés.",
        "language_list": "Idiomas disponibles:",
        "prompt_amount": "Introduce cuántos códigos quieres generar:",
        "invalid_amount": "Introduce un número entero válido.",
        "no_input": "No se recibió entrada. Vuelve a ejecutar el script e introduce un número.",
        "stopped": "Detenido por el usuario.",
        "signin_title": "Iniciar sesión en Microsoft",
        "signin_message": "Inicia sesión con Microsoft o usa el modo invitado si no quieres iniciar sesión.",
        "signin_button": "Abrir la página de inicio de sesión",
        "signin_help": "Si tu idioma no es el inglés, puedes abrir la página de inicio de sesión en tu idioma o elegir la versión en inglés.",
        "signin_hint": "Recomendado: abre la página de inicio de sesión en la versión de tu país o idioma, o usa la versión en inglés si lo prefieres.",
        "continue_button": "Continuar después de iniciar sesión",
        "guest_button": "Modo invitado",
        "source_label": "Añade fuentes de sorteos ahora (opcional):",
        "save_sources": "Guardar fuentes",
        "source_saved": "Las fuentes de sorteos se guardaron y se eliminaron los duplicados.",
        "results_title": "Resultados de códigos",
        "copy_button": "Copiar",
        "copy_success": "Código copiado al portapapeles.",
        "copy_error": "No se pudo copiar el código.",
        "fictional_header": "Traducciones divertidas de idiomas ficticios:",
        "fictional_intro": "Una pequeña sección divertida para lenguajes ficticios famosos con traducciones.",
    },
    "fr": {
        "welcome": "Vérificateur de codes Minecraft",
        "welcome_sub": "Ce script peut être exécuté depuis le terminal sur n'importe quel PC Windows.",
        "language_prompt": "Choisissez un code de langue (par exemple en, es, fr, de, ja, zh-CN) : ",
        "language_invalid": "Langue non reconnue. Utilisation de l'anglais.",
        "language_list": "Langues disponibles :",
        "prompt_amount": "Entrez le nombre de codes que vous souhaitez générer :",
        "invalid_amount": "Veuillez entrer un nombre entier valide.",
        "no_input": "Aucune saisie reçue. Relancez le script et entrez un nombre.",
        "stopped": "Arrêté par l'utilisateur.",
        "signin_title": "Connexion Microsoft",
        "signin_message": "Connectez-vous avec Microsoft, ou utilisez le mode invité si vous ne souhaitez pas vous connecter.",
        "signin_button": "Ouvrir la page de connexion",
        "signin_help": "Si votre langue n'est pas l'anglais, vous pouvez ouvrir la page de connexion dans votre langue native ou choisir la version anglaise.",
        "signin_hint": "Recommandé : ouvrez la page de connexion dans la version de votre pays ou de votre langue, ou utilisez la version anglaise si vous préférez.",
        "continue_button": "Continuer après la connexion",
        "guest_button": "Mode invité",
        "source_label": "Ajouter des sources de cadeaux maintenant (facultatif) :",
        "save_sources": "Enregistrer les sources",
        "source_saved": "Les sources de cadeaux ont été enregistrées et les doublons ont été supprimés.",
        "results_title": "Résultats des codes",
        "copy_button": "Copier",
        "copy_success": "Code copié dans le presse-papiers.",
        "copy_error": "Impossible de copier le code.",
        "fictional_header": "Traductions amusantes de langues fictives :",
        "fictional_intro": "Une petite section amusante pour des langues fictives célèbres avec traductions.",
    },
    "de": {
        "welcome": "Minecraft-Code-Prüfer",
        "welcome_sub": "Dieses Skript kann über das Terminal auf jedem Windows-PC ausgeführt werden.",
        "language_prompt": "Wähle einen Sprachcode (zum Beispiel en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Sprache wurde nicht erkannt. Englisch wird verwendet.",
        "language_list": "Verfügbare Sprachen:",
        "prompt_amount": "Gib die Anzahl der zu erzeugenden Codes ein:",
        "invalid_amount": "Bitte gib eine gültige ganze Zahl ein.",
        "no_input": "Keine Eingabe erhalten. Bitte starte das Skript erneut und gib eine Zahl ein.",
        "stopped": "Vom Benutzer gestoppt.",
        "signin_title": "Microsoft-Anmeldung",
        "signin_message": "Melde dich mit Microsoft an oder nutze den Gastmodus, wenn du dich nicht anmelden möchtest.",
        "signin_button": "Anmeldeseite öffnen",
        "signin_help": "Wenn deine Sprache nicht Englisch ist, kannst du die Anmeldeseite in deiner Muttersprache oder die englische Version öffnen.",
        "signin_hint": "Empfohlen: Öffne die Anmeldeseite in der Version deines Landes oder deiner Sprache oder nutze die englische Version, wenn du möchtest.",
        "continue_button": "Nach der Anmeldung fortfahren",
        "guest_button": "Gastmodus",
        "source_label": "Gib jetzt Giveaway-Quellen an (optional):",
        "save_sources": "Quellen speichern",
        "source_saved": "Giveaway-Quellen wurden gespeichert und Duplikate entfernt.",
        "results_title": "Code-Ergebnisse",
        "copy_button": "Kopieren",
        "copy_success": "Code in die Zwischenablage kopiert.",
        "copy_error": "Der Code konnte nicht kopiert werden.",
        "fictional_header": "Spaßige Übersetzungen aus erfundenen Sprachen:",
        "fictional_intro": "Ein kleiner Spaß-Abschnitt für bekannte erfundene Sprachen mit Übersetzungen.",
    },
    "it": {
        "welcome": "Controllore dei codici Minecraft",
        "welcome_sub": "Questo script può essere eseguito dal terminale su qualsiasi PC Windows.",
        "language_prompt": "Scegli un codice lingua (ad esempio en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Lingua non riconosciuta. Verrà usato l'inglese.",
        "language_list": "Lingue disponibili:",
        "prompt_amount": "Inserisci il numero di codici che vuoi generare:",
        "invalid_amount": "Inserisci un numero intero valido.",
        "no_input": "Nessun input ricevuto. Esegui lo script di nuovo e inserisci un numero.",
        "stopped": "Interrotto dall'utente.",
        "signin_title": "Accesso Microsoft",
        "signin_message": "Accedi con Microsoft oppure usa la modalità ospite se non vuoi accedere.",
        "signin_button": "Apri la pagina di accesso",
        "signin_help": "Se la tua lingua non è l'inglese, puoi aprire la pagina di accesso nella tua lingua o scegliere la versione inglese.",
        "signin_hint": "Consigliato: apri la pagina di accesso nella versione del tuo paese o della tua lingua, oppure usa la versione inglese se preferisci.",
        "continue_button": "Continua dopo l'accesso",
        "guest_button": "Modalità ospite",
        "source_label": "Aggiungi fonti di giveaway ora (facoltativo):",
        "save_sources": "Salva fonti",
        "source_saved": "Le fonti dei giveaway sono state salvate e i duplicati rimossi.",
        "results_title": "Risultati dei codici",
        "copy_button": "Copia",
        "copy_success": "Codice copiato negli appunti.",
        "copy_error": "Impossibile copiare il codice.",
        "fictional_header": "Traduzioni divertenti di lingue immaginarie:",
        "fictional_intro": "Una piccola sezione divertente per lingue immaginarie famose con traduzioni.",
    },
    "pt": {
        "welcome": "Verificador de códigos Minecraft",
        "welcome_sub": "Este script pode ser executado no terminal em qualquer PC com Windows.",
        "language_prompt": "Escolha um código de idioma (por exemplo en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Idioma não reconhecido. Usando inglês.",
        "language_list": "Idiomas disponíveis:",
        "prompt_amount": "Digite quantos códigos você quer gerar:",
        "invalid_amount": "Por favor, digite um número inteiro válido.",
        "no_input": "Nenhuma entrada recebida. Execute o script novamente e digite um número.",
        "stopped": "Parado pelo usuário.",
        "signin_title": "Entrar no Microsoft",
        "signin_message": "Entre com o Microsoft ou use o modo convidado se não quiser iniciar sessão.",
        "signin_button": "Abrir página de login",
        "signin_help": "Se o seu idioma não for inglês, pode abrir a página de login na sua língua nativa ou escolher a versão em inglês.",
        "signin_hint": "Recomendado: abra a página de login na versão do seu país ou idioma, ou use a versão em inglês se preferir.",
        "continue_button": "Continuar após o login",
        "guest_button": "Modo convidado",
        "source_label": "Adicione fontes de giveaways agora (opcional):",
        "save_sources": "Salvar fontes",
        "source_saved": "As fontes de giveaways foram salvas e os duplicados removidos.",
        "results_title": "Resultados dos códigos",
        "copy_button": "Copiar",
        "copy_success": "Código copiado para a área de transferência.",
        "copy_error": "Não foi possível copiar o código.",
        "fictional_header": "Traduções divertidas de línguas fictícias:",
        "fictional_intro": "Uma pequena seção divertida para línguas fictícias conhecidas com traduções.",
    },
    "ru": {
        "welcome": "Проверка кодов Minecraft",
        "welcome_sub": "Этот скрипт можно запускать из терминала на любом ПК с Windows.",
        "language_prompt": "Выберите код языка (например en, es, fr, de, ja, zh-CN): ",
        "language_invalid": "Язык не распознан. Используется английский.",
        "language_list": "Доступные языки:",
        "prompt_amount": "Введите количество кодов, которое хотите сгенерировать:",
        "invalid_amount": "Пожалуйста, введите действительное целое число.",
        "no_input": "Ввод не получен. Запустите скрипт снова и введите число.",
        "stopped": "Остановлено пользователем.",
        "signin_title": "Вход в Microsoft",
        "signin_message": "Войдите через Microsoft или используйте гостевой режим, если не хотите входить.",
        "signin_button": "Открыть страницу входа",
        "signin_help": "Если ваш язык не английский, вы можете открыть страницу входа на родном языке или выбрать английскую версию.",
        "signin_hint": "Рекомендуется: откройте страницу входа в версии вашей страны или языка, или используйте английскую версию, если хотите.",
        "continue_button": "Продолжить после входа",
        "guest_button": "Гостевой режим",
        "source_label": "Добавьте источники раздач сейчас (по желанию):",
        "save_sources": "Сохранить источники",
        "source_saved": "Источники раздач сохранены, дубликаты удалены.",
        "results_title": "Результаты кодов",
        "copy_button": "Копировать",
        "copy_success": "Код скопирован в буфер обмена.",
        "copy_error": "Не удалось скопировать код.",
        "fictional_header": "Весёлые переводы вымышленных языков:",
        "fictional_intro": "Небольшой юмористический раздел для известных вымышленных языков с переводами.",
    },
    "ja": {
        "welcome": "Minecraftコードチェッカー",
        "welcome_sub": "このスクリプトは、Windows搭載の任意のPCでターミナルから実行できます。",
        "language_prompt": "言語コードを選択してください（例: en, es, fr, de, ja, zh-CN）：",
        "language_invalid": "言語が認識できませんでした。英語を使用します。",
        "language_list": "利用可能な言語:",
        "prompt_amount": "生成したいコードの数を入力してください:",
        "invalid_amount": "有効な整数を入力してください。",
        "no_input": "入力がありませんでした。スクリプトを再実行して、数字を入力してください。",
        "stopped": "ユーザーによって停止されました。",
        "signin_title": "Microsoftサインイン",
        "signin_message": "Microsoftでサインインするか、サインインしたくない場合はゲストモードを使用してください。",
        "signin_button": "サインインページを開く",
        "signin_help": "言語が英語でない場合は、母国語のサインインページを開くか、英語版を選択できます。",
        "signin_hint": "おすすめ: お住まいの国や言語の版でサインインページを開くか、好みなら英語版を使ってください。",
        "continue_button": "サインイン後に続行",
        "guest_button": "ゲストモード",
        "source_label": "今すぐギブアウェイの情報を追加（任意）:",
        "save_sources": "ソースを保存",
        "source_saved": "ギブアウェイの情報が保存され、重複は削除されました。",
        "results_title": "コード結果",
        "copy_button": "コピー",
        "copy_success": "コードをクリップボードにコピーしました。",
        "copy_error": "コードをコピーできませんでした。",
        "fictional_header": "架空の言語の面白い翻訳:",
        "fictional_intro": "翻訳付きの有名な架空の言語のちょっとしたジョーク紹介です。",
    },
    "zh-CN": {
        "welcome": "Minecraft 代码检查器",
        "welcome_sub": "此脚本可在任何 Windows PC 的终端中运行。",
        "language_prompt": "请选择语言代码（例如 en、es、fr、de、ja、zh-CN）：",
        "language_invalid": "无法识别该语言。将使用英语。",
        "language_list": "可用语言：",
        "prompt_amount": "请输入您想生成的代码数量：",
        "invalid_amount": "请输入有效的整数。",
        "no_input": "未收到输入。请再次运行脚本并输入数字。",
        "stopped": "已被用户停止。",
        "signin_title": "微软登录",
        "signin_message": "使用 Microsoft 登录，或者如果您不想登录，请使用访客模式。",
        "signin_button": "打开登录页面",
        "signin_help": "如果您的语言不是英文，您可以打开您母语版本的登录页面，或选择英文版本。",
        "signin_hint": "推荐：使用您所在国家或语言对应版本的登录页面；如果您更喜欢，也可以使用英文版本。",
        "continue_button": "登录后继续",
        "guest_button": "访客模式",
        "source_label": "现在添加赠品来源（可选）：",
        "save_sources": "保存来源",
        "source_saved": "赠品来源已保存，重复项已删除。",
        "results_title": "代码结果",
        "copy_button": "复制",
        "copy_success": "代码已复制到剪贴板。",
        "copy_error": "无法复制代码。",
        "fictional_header": "虚构语言的有趣翻译：",
        "fictional_intro": "一个为知名虚构语言配上翻译的小笑话板块。",
    },
}


def normalize_language_code(code):
    if not code:
        return "en"
    normalized = code.strip().lower().replace("_", "-")
    if normalized in LANGUAGE_OPTIONS:
        return normalized
    base = normalized.split("-", 1)[0]
    if base in LANGUAGE_OPTIONS:
        return base
    aliases = {
        "klingon": "tlh",
        "tlh": "tlh",
        "sindarin": "sjn",
        "sjn": "sjn",
        "dothraki": "mis",
        "mis": "mis",
        "valyrian": "qya",
        "qya": "qya",
        "navi": "nv",
        "nv": "nv",
        "en-us": "en",
        "en-gb": "en-GB",
        "es-es": "es",
        "es-mx": "es-MX",
        "fr-fr": "fr",
        "fr-ca": "fr-CA",
        "de-de": "de",
        "de-at": "de-AT",
        "it-it": "it",
        "pt-pt": "pt",
        "pt-br": "pt-BR",
        "nl-nl": "nl",
        "nl-be": "nl-BE",
        "ru-ru": "ru",
        "uk-ua": "uk",
        "pl-pl": "pl",
        "cs-cz": "cs",
        "hu-hu": "hu",
        "ro-ro": "ro",
        "bg-bg": "bg",
        "sv-se": "sv",
        "no-no": "no",
        "da-dk": "da",
        "fi-fi": "fi",
        "el-gr": "el",
        "tr-tr": "tr",
        "ar-sa": "ar",
        "he-il": "he",
        "hi-in": "hi",
        "bn-bd": "bn",
        "ta-in": "ta",
        "te-in": "te",
        "zh-cn": "zh-CN",
        "zh-tw": "zh-TW",
        "ja-jp": "ja",
        "ko-kr": "ko",
        "vi-vn": "vi",
        "th-th": "th",
        "id-id": "id",
        "ms-my": "ms",
        "ur-pk": "ur",
        "fa-ir": "fa",
        "sr-rs": "sr",
        "hr-hr": "hr",
        "sk-sk": "sk",
        "sl-si": "sl",
        "et-ee": "et",
        "lv-lv": "lv",
        "lt-lt": "lt",
        "is-is": "is",
        "ca-es": "ca",
        "eu-es": "eu",
        "gl-es": "gl",
        "az-az": "az",
        "kk-kz": "kk",
        "ky-kg": "ky",
        "uz-uz": "uz",
        "mn-mn": "mn",
        "ne-np": "ne",
        "si-lk": "si",
        "my-mm": "my",
        "km-kh": "km",
        "lo-la": "lo",
        "hy-am": "hy",
        "ka-ge": "ka",
        "am-et": "am",
        "sw-ke": "sw",
        "yo-ng": "yo",
        "zu-za": "zu",
        "xh-za": "xh",
        "af-za": "af",
        "sq-al": "sq",
        "cy-gb": "cy",
        "ga-ie": "ga",
        "mt-mt": "mt",
    }
    return aliases.get(normalized, normalized if normalized in LANGUAGE_OPTIONS else "en")


def translate_single_text_with_live_service(text, target_language, source_language="en"):
    if not text:
        return text
    if target_language in {"en", "en-us", "en-gb"}:
        return text
    if source_language in {"en", "en-us", "en-gb"} and target_language in {"en", "en-us", "en-gb"}:
        return text

    try:
        encoded_text = urllib.parse.quote(text)
        target = normalize_language_code(target_language)
        source = normalize_language_code(source_language)
        url = (
            "https://translate.googleapis.com/translate_a/single"
            f"?client=gtx&sl={source}&tl={target}&dt=t&q={encoded_text}"
        )
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
        if isinstance(payload, list) and len(payload) > 0 and isinstance(payload[0], list):
            translated_parts = [part[0] for part in payload[0] if part and part[0]]
            if translated_parts:
                return "".join(translated_parts)
    except Exception:
        pass
    return text


def translate_text_with_live_service(text, target_language, source_language="en"):
    if not text:
        return text

    target = normalize_language_code(target_language)
    source = normalize_language_code(source_language)
    if target in {"en", "en-us", "en-gb"}:
        return text
    if source in {"en", "en-us", "en-gb"} and target in {"en", "en-us", "en-gb"}:
        return text

    translated_parts = []
    last_end = 0
    for match in re.finditer(r"\w+|[^\w\s]", text):
        token = match.group(0)
        start = match.start()
        if start > last_end:
            translated_parts.append(text[last_end:start])

        if re.fullmatch(r"[A-Za-z]+", token):
            translated_token = translate_single_text_with_live_service(token, target, source)
            if token.isupper():
                translated_token = translated_token.upper()
            elif token.istitle():
                translated_token = translated_token.title()
            translated_parts.append(translated_token or token)
        else:
            translated_parts.append(token)

        last_end = match.end()

    if last_end < len(text):
        translated_parts.append(text[last_end:])

    return "".join(translated_parts)


def get_text(key, language_code="en"):
    normalized = normalize_language_code(language_code)
    if normalized in FICTIONAL_TRANSLATIONS and key in FICTIONAL_TRANSLATIONS[normalized]:
        return FICTIONAL_TRANSLATIONS[normalized][key]
    if normalized in TRANSLATIONS and key in TRANSLATIONS[normalized]:
        return TRANSLATIONS[normalized][key]
    base = normalized.split("-", 1)[0]
    if base in FICTIONAL_TRANSLATIONS and key in FICTIONAL_TRANSLATIONS[base]:
        return FICTIONAL_TRANSLATIONS[base][key]
    if base in TRANSLATIONS and key in TRANSLATIONS[base]:
        return TRANSLATIONS[base][key]

    english_text = TRANSLATIONS["en"][key]
    if normalized != "en":
        translated = translate_text_with_live_service(english_text, normalized, "en")
        if translated:
            return translated
    return english_text


def select_language(default="en"):
    print(get_text("language_list", default))
    for code in sorted(LANGUAGE_OPTIONS):
        print(f"- {code}: {LANGUAGE_OPTIONS[code][1]}")
    choice = input(get_text("language_prompt", default)).strip()
    if not choice:
        return normalize_language_code(default)
    normalized = normalize_language_code(choice)
    if normalized == "en" and choice.lower() not in {"en", "english", ""}:
        print(get_text("language_invalid", default))
    return normalized


def print_fictional_language_jokes(language_code="en"):
    print(get_text("fictional_header", language_code))
    print(get_text("fictional_intro", language_code))
    examples = [
        ("Klingon", "Hello", "nuqneH"),
        ("Sindarin", "Well met", "Mae govannen"),
        ("Dothraki", "Ride your horse", "Hash yer dothrae"),
        ("High Valyrian", "All men must die", "Valar morghulis"),
        ("Na'vi", "I see you", "Oel ngati kameie"),
    ]
    for name, english_phrase, translated_phrase in examples:
        translated_display = translated_phrase
        if normalize_language_code(language_code) != "en":
            translated_display = translate_text_with_live_service(translated_phrase, language_code, "en")
        print(f"- {name}: {english_phrase} -> {translated_display}")


def get_runtime_dir(preferred_dir=None):
    global WORKING_DIR

    candidate_dirs = []
    if preferred_dir:
        candidate_dirs.append(preferred_dir)
    if WORKING_DIR:
        candidate_dirs.append(WORKING_DIR)
    candidate_dirs.extend([
        os.path.join(os.path.expanduser("~"), "minecraft_code_checker"),
        os.path.dirname(os.path.abspath(__file__)),
    ])

    seen = set()
    for candidate in candidate_dirs:
        normalized = os.path.abspath(candidate)
        if normalized in seen:
            continue
        seen.add(normalized)
        try:
            os.makedirs(normalized, exist_ok=True)
            test_file = os.path.join(normalized, ".write_test")
            with open(test_file, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(test_file)
            WORKING_DIR = normalized
            return normalized
        except Exception:
            continue

    WORKING_DIR = os.path.abspath(os.path.expanduser("~"))
    return WORKING_DIR


def resolve_runtime_path(file_path):
    if os.path.isabs(file_path):
        return file_path
    return os.path.join(get_runtime_dir(), os.path.basename(file_path))


def prepare_working_directory():
    global WORKING_DIR

    if not os.path.isdir(SCRIPT_DIR):
        return WORKING_DIR

    entries = [entry for entry in os.listdir(SCRIPT_DIR) if entry not in {".", ".."}]
    allowed_entries = {SCRIPT_NAME, *REQUIRED_RUNTIME_FILES}
    needs_isolation = any(entry not in allowed_entries for entry in entries)

    if not needs_isolation:
        WORKING_DIR = get_runtime_dir(SCRIPT_DIR)
        os.chdir(WORKING_DIR)
        return WORKING_DIR

    os.makedirs(WORKSPACE_DIR, exist_ok=True)

    for file_name in [SCRIPT_NAME, *REQUIRED_RUNTIME_FILES]:
        source_path = os.path.join(SCRIPT_DIR, file_name)
        destination_path = os.path.join(WORKSPACE_DIR, file_name)

        if os.path.exists(source_path) and os.path.isfile(source_path):
            try:
                shutil.copy2(source_path, destination_path)
            except Exception:
                pass
        elif not os.path.exists(destination_path):
            with open(destination_path, "w", encoding="utf-8") as handle:
                if file_name == INVALID_CODES_FILE:
                    handle.write("{}\n")
                elif file_name == SEED_INVALID_CODES_FILE:
                    handle.write("# Add known invalid codes here, one per line\n")
                elif file_name == GIVEAWAY_SOURCES_FILE:
                    handle.write("# Add public giveaway codes or links here, one per line\n")

    WORKING_DIR = get_runtime_dir(WORKSPACE_DIR)
    os.chdir(WORKING_DIR)
    print(f"Working folder prepared: {WORKING_DIR}")
    return WORKING_DIR


def generate_error_code():
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    suffix = f"{random.randint(1000, 9999)}"
    return f"ERR-{timestamp}-{suffix}"


def save_error_code(code, context=""):
    try:
        error_path = resolve_runtime_path(ERROR_CODES_FILE)
        with open(error_path, "a", encoding="utf-8") as handle:
            handle.write(f"{code}\t{context or 'unexpected error'}\n")
        return code
    except Exception:
        return code


def handle_runtime_error(exc, context="", language_code="en"):
    code = save_error_code(generate_error_code(), context)
    try:
        messagebox.showerror(
            get_text("unexpected_error_title", language_code),
            get_text("unexpected_error_message", language_code) + "\n" + code,
        )
    except Exception:
        print(f"{get_text('unexpected_error_message', language_code)} Error code: {code}")
    return code


def safe_destroy_window(window):
    try:
        if window is not None and hasattr(window, "winfo_exists") and window.winfo_exists():
            window.destroy()
    except TclError:
        pass


def ensure_tk_root():
    try:
        existing_root = tk._default_root
        if existing_root is not None and hasattr(existing_root, "winfo_exists") and existing_root.winfo_exists():
            return existing_root
    except Exception:
        pass

    root = tk.Tk()
    root.withdraw()
    return root


def generate_code(length=25, amount=1):
    return [''.join(random.choices(validletters, k=length)) for _ in range(amount)]


def ensure_file_exists(file_path, default_content=""):
    resolved_path = resolve_runtime_path(file_path)
    if not os.path.exists(resolved_path):
        directory = os.path.dirname(resolved_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        with open(resolved_path, "w", encoding="utf-8") as file:
            file.write(default_content)
    return resolved_path


def initialize_environment():
    seed_path = ensure_file_exists(SEED_INVALID_CODES_FILE, "# Add known invalid codes here, one per line\n")
    invalid_path = ensure_file_exists(INVALID_CODES_FILE, "{}\n")
    giveaway_path = ensure_file_exists(GIVEAWAY_SOURCES_FILE, "# Add public giveaway codes or links here, one per line\n")

    try:
        with open(invalid_path, "r", encoding="utf-8") as file:
            json.load(file)
    except Exception:
        with open(invalid_path, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=2)

    try:
        with open(giveaway_path, "r", encoding="utf-8") as file:
            file.read()
    except Exception:
        ensure_file_exists(GIVEAWAY_SOURCES_FILE, "# Add public giveaway codes or links here, one per line\n")

    return seed_path, invalid_path, giveaway_path


def load_seed_invalid_codes(file_path=SEED_INVALID_CODES_FILE):
    resolved_path = ensure_file_exists(file_path, "# Add known invalid codes here, one per line\n")

    invalid_codes = {}
    try:
        with open(resolved_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                cleaned = line.replace("-", "").upper()
                invalid_codes[cleaned] = "seeded invalid code"
    except Exception:
        ensure_file_exists(file_path, "# Add known invalid codes here, one per line\n")
    return invalid_codes


def load_invalid_codes():
    invalid_codes = load_seed_invalid_codes()
    invalid_path = ensure_file_exists(INVALID_CODES_FILE, "{}\n")

    try:
        with open(invalid_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, dict):
                invalid_codes.update({code.upper(): reason for code, reason in data.items()})
    except Exception:
        with open(invalid_path, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=2)
        return invalid_codes

    return invalid_codes


def save_invalid_code(code, reason):
    invalid_path = ensure_file_exists(INVALID_CODES_FILE, "{}\n")
    try:
        invalid_codes = load_invalid_codes()
        invalid_codes[code.upper()] = reason
        with open(invalid_path, "w", encoding="utf-8") as file:
            json.dump(invalid_codes, file, indent=2)
    except Exception:
        ensure_file_exists(INVALID_CODES_FILE, "{}\n")
        with open(invalid_path, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=2)


def load_giveaway_codes(file_path=GIVEAWAY_SOURCES_FILE):
    resolved_path = ensure_file_exists(file_path, "# Add public giveaway codes or links here, one per line\n")
    codes = []

    with open(resolved_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            cleaned = line.replace("-", "").upper()
            if re.fullmatch(r"[BCDFGHJKLMNPQRSTVWXYZ2346789]{25}", cleaned):
                codes.append(cleaned)
    return codes


def save_giveaway_codes(codes, file_path=GIVEAWAY_SOURCES_FILE):
    resolved_path = ensure_file_exists(file_path, "# Add public giveaway codes or links here, one per line\n")
    unique_codes = []
    seen = set()
    try:
        for code in codes:
            cleaned = code.strip().replace("-", "").upper()
            if cleaned and cleaned not in seen and re.fullmatch(r"[BCDFGHJKLMNPQRSTVWXYZ2346789]{25}", cleaned):
                seen.add(cleaned)
                unique_codes.append(cleaned)

        with open(resolved_path, "w", encoding="utf-8") as file:
            for code in unique_codes:
                file.write(code + "\n")
    except Exception:
        ensure_file_exists(file_path, "# Add public giveaway codes or links here, one per line\n")
        with open(resolved_path, "w", encoding="utf-8") as file:
            for code in unique_codes:
                file.write(code + "\n")

    return unique_codes


def generate_unique_codes(length=25, amount=1):
    invalid_codes = load_invalid_codes()
    seen_codes = set()
    generated_count = 0

    for code in load_giveaway_codes():
        normalized = code.upper().replace("-", "")
        if len(normalized) == length and normalized not in invalid_codes and normalized not in seen_codes:
            seen_codes.add(normalized)
            generated_count += 1
            yield normalized
            if generated_count >= amount:
                return

    attempts = 0
    while generated_count < amount and attempts < max(amount * 1000, 100000):
        candidate = ''.join(random.choices(validletters, k=length))
        if candidate not in invalid_codes and candidate not in seen_codes:
            seen_codes.add(candidate)
            generated_count += 1
            yield candidate
        attempts += 1


def login_to_microsoft(language_code="en"):
    try:
        root = tk.Tk()
    except Exception as exc:
        handle_runtime_error(exc, "login_window")
        return False

    root.title(get_text("signin_title", language_code))
    root.update_idletasks()
    if normalize_language_code(language_code) != "en":
        time.sleep(0.2)
    root.geometry("560x500")
    root.resizable(False, False)
    root.attributes("-topmost", True)

    def guest_mode():
        os.environ["SKIP_LOGIN"] = "1"
        root.destroy()
        root.quit()

    def open_browser_login():
        webbrowser.open("https://login.live.com/")
        messagebox.showinfo(
            get_text("signin_browser_title", language_code),
            get_text("signin_browser_message", language_code),
        )
        continue_btn.config(state="normal")

    def proceed_after_login():
        root.destroy()
        root.quit()

    def save_giveaway_sources():
        text = source_text.get("1.0", tk.END).strip()
        existing_codes = load_giveaway_codes()
        separated_entries = re.split(r"[\n,\s]+", text)
        new_codes = [entry for entry in separated_entries if entry.strip()]
        combined_codes = existing_codes + new_codes
        saved_codes = save_giveaway_codes(combined_codes)
        source_text.delete("1.0", tk.END)
        source_text.insert(tk.END, "\n".join(saved_codes))
        messagebox.showinfo(get_text("saved_title", language_code), get_text("saved_message", language_code))

    def on_close():
        messagebox.showerror(get_text("closed_title", language_code), get_text("closed_message", language_code))
        safe_destroy_window(root)
        raise SystemExit(1)

    label = tk.Label(root, text=get_text("signin_window_title", language_code), font=("Segoe UI", 13, "bold"))
    label.pack(pady=(18, 8))

    info = tk.Label(
        root,
        text=get_text("signin_message", language_code),
        font=("Segoe UI", 10),
        wraplength=480,
    )
    info.pack(pady=(0, 8))

    help_label = tk.Label(
        root,
        text=get_text("signin_help", language_code),
        font=("Segoe UI", 9),
        wraplength=480,
        justify=tk.LEFT,
    )
    help_label.pack(pady=(0, 6))

    hint_label = tk.Label(
        root,
        text=get_text("signin_hint", language_code),
        font=("Segoe UI", 9),
        wraplength=480,
        justify=tk.LEFT,
    )
    hint_label.pack(pady=(0, 8))

    open_btn = tk.Button(root, text=get_text("signin_button", language_code), command=open_browser_login, width=22)
    open_btn.pack(pady=4)

    continue_btn = tk.Button(root, text=get_text("continue_button", language_code), command=proceed_after_login, width=22, state="disabled")
    continue_btn.pack(pady=4)

    guest_btn = tk.Button(root, text=get_text("guest_button", language_code), command=guest_mode, width=22)
    guest_btn.pack(pady=4)

    source_label = tk.Label(root, text=get_text("source_label", language_code), font=("Segoe UI", 10))
    source_label.pack(pady=(10, 4))

    source_hint_label = tk.Label(root, text=get_text("source_hint", language_code), font=("Segoe UI", 9), wraplength=480, justify=tk.LEFT)
    source_hint_label.pack(pady=(0, 4))

    existing_codes = load_giveaway_codes()
    existing_text = "\n".join(existing_codes) if existing_codes else get_text("no_sources_yet", language_code)
    existing_label = tk.Label(root, text=get_text("existing_sources_label", language_code) + "\n" + existing_text, font=("Segoe UI", 9), justify=tk.LEFT, wraplength=480)
    existing_label.pack(pady=(0, 6))

    source_frame = tk.Frame(root)
    source_frame.pack(fill=tk.X, padx=20, pady=(0, 8))

    source_text = tk.Text(source_frame, height=7, width=56, wrap=tk.WORD)
    source_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    source_scrollbar = tk.Scrollbar(source_frame, orient=tk.VERTICAL, command=source_text.yview)
    source_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    source_text.configure(yscrollcommand=source_scrollbar.set)

    button_frame = tk.Frame(root)
    button_frame.pack(pady=(0, 8))

    save_btn = tk.Button(button_frame, text=get_text("save_sources", language_code), command=save_giveaway_sources, width=16)
    save_btn.pack(side=tk.LEFT, padx=4)

    root.protocol("WM_DELETE_WINDOW", on_close)
    try:
        root.mainloop()
    finally:
        safe_destroy_window(root)

    return True


def is_strict_code_format(code):
    return bool(re.fullmatch(r"[BCDFGHJKLMNPQRSTVWXYZ2346789]{25}", code))


def extract_invalid_reason(html):
    lower_html = html.lower()

    if "already redeemed" in lower_html or "redeemed" in lower_html:
        return "already redeemed"
    if "expired" in lower_html:
        return "expired"
    if "not found" in lower_html or "could not be found" in lower_html:
        return "not found"
    if "invalid" in lower_html:
        return "invalid code"
    if "not redeemable" in lower_html or "cannot be redeemed" in lower_html:
        return "not redeemable"

    return "unknown reason"


def validate_minecraft_code(code):
    normalized_code = code.upper().replace("-", "")
    invalid_codes = load_invalid_codes()

    if normalized_code in invalid_codes:
        return False, invalid_codes[normalized_code]

    if not is_strict_code_format(normalized_code):
        reason = "format is invalid"
        save_invalid_code(normalized_code, reason)
        return False, reason

    try:
        url = f"https://www.minecraft.net/en-us/redeem?code={urllib.parse.quote(normalized_code)}"
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0",
                "Accept-Language": "en-US,en;q=0.9",
            },
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            html = response.read().decode("utf-8", errors="ignore")
    except Exception as exc:
        reason = f"request failed: {exc}"
        save_invalid_code(normalized_code, reason)
        return False, reason

    reason = extract_invalid_reason(html)
    if reason != "unknown reason":
        save_invalid_code(normalized_code, reason)
        return False, reason

    if "successful" in html.lower() or "code accepted" in html.lower() or "redeem" in html.lower() and "error" not in html.lower():
        return True, "valid"

    return False, "needs manual review"


def format_code(code):
    return '-'.join(code[i:i + 5] for i in range(0, len(code), 5))


def label_code(code, is_valid, reason):
    if is_valid:
        return f"{format_code(code)} [VALID]"
    return f"{format_code(code)} [INVALID: {reason}]"


def copy_to_clipboard(text):
    try:
        root = ensure_tk_root()
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update_idletasks()
        return True
    except Exception:
        return False


def show_results(results, language_code="en"):
    result_window = tk.Tk()
    result_window.title(get_text("results_title", language_code))
    result_window.geometry("760x480")
    result_window.resizable(True, True)

    frame = tk.Frame(result_window)
    frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    canvas = tk.Canvas(frame, borderwidth=0, highlightthickness=0)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    canvas.bind("<Enter>", lambda event: canvas.focus_set())

    for index, (code, is_valid, reason) in enumerate(results, start=1):
        row = tk.Frame(scrollable_frame)
        row.pack(fill=tk.X, pady=4)

        label = tk.Label(row, text=f"{index}. {format_code(code)} [{reason if not is_valid else 'VALID'}]", justify=tk.LEFT, wraplength=620)
        label.pack(side=tk.LEFT, fill=tk.X, expand=True)

        def copy_this_code(code_to_copy):
            if copy_to_clipboard(code_to_copy):
                messagebox.showinfo(get_text("copy_success_title", language_code), get_text("copy_success_message", language_code))
            else:
                messagebox.showerror(get_text("copy_error_title", language_code), get_text("copy_error_message", language_code))

        copy_btn = tk.Button(row, text=get_text("copy_button", language_code), command=lambda code_to_copy=code: copy_this_code(code_to_copy))
        copy_btn.pack(side=tk.RIGHT)

    try:
        result_window.mainloop()
    finally:
        safe_destroy_window(result_window)


def main():
    language_code = select_language()
    if normalize_language_code(language_code) != "en":
        time.sleep(0.2)
    print(get_text("welcome", language_code))
    print(get_text("welcome_sub", language_code))
    print_fictional_language_jokes(language_code)

    try:
        prepare_working_directory()
        initialize_environment()

        if os.environ.get("SKIP_LOGIN", "").lower() not in {"1", "true", "yes"}:
            login_to_microsoft(language_code)

        try:
            amount = int(input(get_text("prompt_amount", language_code)))
        except ValueError:
            print(get_text("invalid_amount", language_code))
            return 0
        except EOFError:
            print(get_text("no_input", language_code))
            return 0

        results = []
        for index, code in enumerate(generate_unique_codes(25, amount), start=1):
            print(f"{index}/{amount} {format_code(code)} [CHECKING...]", end="\r", flush=True)
            is_valid, reason = validate_minecraft_code(code)
            result = label_code(code, is_valid, reason)
            print(f"{index}/{amount} {result}", flush=True)
            results.append((code, is_valid, reason))

            # If a valid code is found, stop generating further codes and show a window
            if is_valid:
                try:
                    messagebox.showinfo(
                        get_text("results_title", language_code),
                        f"Found valid code #{index}: {format_code(code)}",
                    )
                except Exception:
                    # Fall back to console output if GUI cannot be shown
                    print(f"Found valid code #{index}: {format_code(code)}")
                break

        show_results(results, language_code)
        return 0
    except KeyboardInterrupt:
        print(get_text("stopped", language_code))
        return 2
    except Exception as exc:
        handle_runtime_error(exc, "main", language_code)
        return 1


if __name__ == "__main__":
    sys.exit(main())