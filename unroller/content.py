"""Landing page copy for unroller.app. build.py renders it; edit text here, not in the HTML."""

APP_ID = "6739699580"
SITE = "https://unroller.app"
# Provider token from App Store Connect (Analytics > Campaigns). With it, every App Store link carries a
# campaign token (ct, max 40 characters), so installs show up per page under Analytics > Campaigns.
PROVIDER_TOKEN = "127515296"

# IndexNow key (public by design): Bing, and through it ChatGPT search and Copilot, learn about changed pages
# right after a deploy. build.py publishes it at /{INDEXNOW_KEY}.txt; .github/workflows/indexnow.yml submits.
INDEXNOW_KEY = "9a8389a71be0620930c565fa48a1e245"

# One sentence that says what Unroller is. Use it word for word on the site, in llms.txt, the App Store
# promotional text and directory profiles (AlternativeTo, Product Hunt), so every source tells the same story.
ONE_LINER = ("Unroller is an iPhone app that cleans up your photo library by swiping: "
             "left to delete, right to keep, one month at a time.")

# Prices on the main paywall (offering value_first_weekly_v1: annual, weekly, lifetime; no monthly plan). Check with `asc subscriptions pricing summary` and
# `asc iap pricing summary` whenever prices change, and update PRICES_AS_OF with them.
PRICES_AS_OF = "December 2026"
PRICING_EN = ("Swiping, sorting and your stats are free, and so are your first 15 deletions. After that, deleting "
              "and the extra tools need Unroller Pro. As of " + PRICES_AS_OF + ", Pro costs $39.99 a year, $6.99 a "
              "week or $59.99 once for lifetime access in the US. Some offers in the app differ, and the app "
              "always shows your price before you buy. You can cancel a subscription in your Apple Account settings.")
PRICING_DE = ("Wischen, Sortieren und deine Statistik sind kostenlos, die ersten 15 Löschungen auch. Danach brauchst "
              "du zum Löschen und für die Zusatz-Tools Unroller Pro. Stand " + PRICES_AS_OF.replace("December", "Dezember") + " kostet Pro in "
              "Deutschland 44,99 € im Jahr, 7,99 € pro Woche oder einmalig 69,99 € für immer. Manche Angebote in der "
              "App weichen davon ab, und die App zeigt dir deinen Preis immer vor dem Kauf. Ein Abo kündigst du in "
              "den Einstellungen deines Apple Accounts.")

PAGES = {
    "en": {
        "path": "/",
        "html_lang": "en",
        "og_locale": "en_US",
        "store_country": "us",
        "campaign": "web-home-en",
        "title": "Swipe to Delete Photos & Clean Camera Roll | Unroller",
        "description": "Clean up your iPhone camera roll by swiping: left to delete, right to keep. Go month by month and find screenshots, duplicates and the largest files.",
        "nav": {"how": "How it works", "features": "Features", "faq": "FAQ", "support": "Support"},
        "switch": {"label": "Deutsch", "path": "/de/", "lang": "de"},
        "skip": "Skip to content",
        "h1": "Swipe to delete photos and clean up your camera roll",
        "lead": "Unroller shows your iPhone photos one at a time. Swipe left to delete, swipe right to keep, and watch the freed storage add up. You work through your library a month at a time, so a backlog of 20,000 photos turns into short sessions you actually finish.",
        "note": "Swiping, sorting and your first 15 deletions are free. After that, deleting and the extra tools need Unroller Pro.",
        "rating": "{rating} out of 5 on the US App Store ({count} ratings)",
        "badge_alt": "Download on the App Store",
        "hero_images": [
            ("en-keep.jpg", "Unroller screen with a photo swiped right and a green check mark to keep it"),
            ("en-delete.jpg", "Unroller screen with a photo swiped left and a red trash icon to delete it"),
        ],
        "how": {
            "h2": "How swiping through your photos works",
            "steps": [
                ("Pick where to start", "Choose a month, an album or a category such as Screenshots or Live Photos. Unroller remembers where you stopped."),
                ("Swipe left or right", "Left marks a photo for deletion and right keeps it. Your choices wait in a review list until you confirm them."),
                ("Confirm and free up space", "Check the photos you marked, then delete them in one go. They move to Recently Deleted in the Photos app, where you can restore them for 30 days."),
            ],
            "image": ("en-months.jpg", "Unroller month list with finished months crossed out"),
        },
        "features": {
            "h2": "Start where the mess is",
            "items": [
                ("Month by month", "Go through your library one month at a time. Finished months get crossed off the list."),
                ("Screenshots, Live Photos and more", "Jump straight to Screenshots, Live Photos, Favorites, photos that are not in any album, or a random mix."),
                ("Largest files first", "The Largest Files category shows the 25 photos and videos that take up the most space. Prefer Apple's own tools? See [how to sort iPhone photos by size](/guides/sort-iphone-photos-by-size/)."),
                ("Duplicates and similar photos", "The duplicate finder groups identical and similar shots, so you can keep one and delete the rest."),
                ("Videos, albums and PDFs", "Shrink large videos, clear out old albums, turn photos into a PDF or move private photos into a hidden folder."),
                ("Stats that keep you going", "See how many photos you reviewed, how much space you freed and how much of your library is done."),
            ],
            "images": [
                ("en-categories.jpg", "Unroller categories: All, Random, Big Size, Small Size, Not in Albums and Favorites"),
                ("en-tools.jpg", "Unroller tools with the duplicate detector and album cleaner"),
                ("en-stats.jpg", "Unroller statistics with deleted items and saved space"),
            ],
        },
        "privacy": {
            "h2": "Your photos stay on your iPhone",
            "text": "Unroller sorts your library on the device. Photos and videos are never uploaded, and the app has no ads. You can give it access to your whole library or only to the photos you select.",
            "link": "Read the privacy policy",
        },
        "pricing": {
            "h2": "Free to sort, Pro to keep deleting",
            "text": PRICING_EN + " Prefer to pay once? Compare [photo cleaner apps without a subscription](/compare/photo-cleaner-no-subscription/) or see the [best swipe photo cleaner apps](/compare/best-swipe-photo-cleaner-apps/).",
        },
        "faq_h2": "Questions about cleaning up iPhone photos",
        "faq": [
            ("How do I clean up my camera roll quickly?",
             "Work in small batches instead of the whole library at once. Start with what piles up fastest, such as screenshots and old videos, then go month by month. Swiping through photos one at a time is quicker than selecting them in a grid, because you only decide about one picture at a time.",
             "clean-up-camera-roll-fast"),
            ("Does deleting photos free up storage on iPhone?",
             "Yes, but not right away. Deleted photos stay in the Recently Deleted album for up to 30 days and keep using storage. Empty that album in the Photos app to get the space back immediately."),
            ("Why is my iPhone storage still full after deleting photos?",
             "Usually the photos are still in Recently Deleted, or iCloud Photos has not finished syncing the change. Empty Recently Deleted, restart the iPhone and check Settings > General > iPhone Storage again. If Photos is not the largest item there, apps or system data are using the space.",
             "iphone-storage-full-after-deleting-photos"),
            ("Can I sort iPhone photos by file size?",
             "Not in the Photos app, which has no sort by file size. Apple's Shortcuts app can build an album with your largest files first, and the Largest Files category in Unroller shows your 25 largest photos and videos. The guide explains [four ways to sort photos and videos by size](/guides/sort-iphone-photos-by-size/)."),
            ("How do I delete duplicate photos on iPhone?",
             "On iOS 16 and later, the Photos app collects exact duplicates in the Duplicates album under Utilities, where you can merge them. The duplicate finder in Unroller also groups similar photos, like several shots of the same scene, so you can keep one and delete the rest.",
             "delete-duplicate-photos-iphone"),
            ("How do I delete all screenshots on iPhone at once?",
             "Open the Screenshots album in Photos, tap Select, then Select All, and delete. If you want to keep a few, open the Screenshots category in Unroller and swipe through them instead.",
             "delete-all-screenshots-iphone"),
            ("Does Unroller delete photos from iCloud too?",
             "If iCloud Photos is turned on, a photo deleted on your iPhone is deleted on all your devices and in iCloud. Unroller uses the normal Photos deletion, so deleted items go to Recently Deleted first and can be restored for 30 days."),
            ("Is Unroller free?",
             "Partly. Swiping through and sorting your whole library is free, and so are your first 15 deletions. After that, deleting and the extra tools, such as the video compressor and the PDF converter, need Unroller Pro. In the US, Pro costs $39.99 a year, $6.99 a week or $59.99 once (as of December 2026)."),
            ("Are my photos uploaded anywhere?",
             "No. Unroller processes your photo library on your iPhone and never uploads photos or videos. The privacy policy has the details."),
        ],
        "cta": {"h2": "Start with one month", "text": "Pick last month, swipe through it and see how much space you get back."},
        "footer": {"support": "Support", "privacy": "Privacy", "terms": "Terms", "all": "All apps"},
    },
    "de": {
        "path": "/de/",
        "html_lang": "de",
        "og_locale": "de_DE",
        "store_country": "de",
        "campaign": "web-home-de",
        "title": "Fotos aussortieren per Wischen am iPhone | Unroller",
        "description": "Räum deine iPhone-Galerie per Wischen auf: links löschen, rechts behalten. Monat für Monat, dazu Bildschirmfotos, Duplikate und große Dateien finden.",
        "nav": {"how": "So geht’s", "features": "Funktionen", "faq": "FAQ", "support": "Support"},
        "switch": {"label": "English", "path": "/", "lang": "en"},
        "skip": "Zum Inhalt springen",
        "h1": "iPhone-Fotos aussortieren, einfach per Wischen",
        "lead": "Unroller zeigt dir deine Fotos einzeln. Nach links wischen löscht, nach rechts behält, und du siehst, wie viel Speicher frei wird. Du gehst die Mediathek Monat für Monat durch. So werden aus 20.000 Fotos kurze Runden, die du wirklich schaffst.",
        "note": "Wischen, Sortieren und deine ersten 15 Löschungen sind kostenlos. Danach brauchst du zum Löschen und für die Zusatz-Tools Unroller Pro.",
        "rating": "{rating} von 5 Sternen im deutschen App Store ({count} Bewertungen)",
        "badge_alt": "Download on the App Store",
        "hero_images": [
            ("de-keep.jpg", "Unroller-Bildschirm: Foto nach rechts gewischt, grünes Häkchen zum Behalten"),
            ("de-delete.jpg", "Unroller-Bildschirm: Foto nach links gewischt, roter Papierkorb zum Löschen"),
        ],
        "how": {
            "h2": "So funktioniert das Aussortieren",
            "steps": [
                ("Startpunkt wählen", "Wähle einen Monat, ein Album oder eine Kategorie wie Bildschirmfotos oder Live Photos. Unroller merkt sich, wo du aufgehört hast."),
                ("Nach links oder rechts wischen", "Links markiert ein Foto zum Löschen, rechts behält es. Deine Auswahl landet in einer Liste, die du vor dem Löschen prüfst."),
                ("Bestätigen und Speicher freigeben", "Prüf die markierten Fotos und lösch sie gesammelt. Sie landen im Album „Zuletzt gelöscht“ der Fotos-App und lassen sich dort 30 Tage lang wiederherstellen."),
            ],
            "image": ("de-months.jpg", "Unroller-Monatsliste mit abgehakten Monaten"),
        },
        "features": {
            "h2": "Fang da an, wo das Chaos ist",
            "items": [
                ("Monat für Monat", "Geh deine Mediathek Monat für Monat durch. Erledigte Monate werden durchgestrichen."),
                ("Bildschirmfotos, Live Photos und mehr", "Spring direkt zu Bildschirmfotos, Live Photos, Favoriten, Fotos ohne Album oder einer zufälligen Auswahl."),
                ("Größte Dateien zuerst", "Die Kategorie für große Dateien zeigt die Fotos und Videos, die am meisten Platz brauchen. So bringen die ersten Wischer den meisten Speicher."),
                ("Duplikate und ähnliche Fotos", "Der Duplikat-Finder gruppiert identische und ähnliche Aufnahmen, damit du eine behältst und den Rest löschst."),
                ("Videos, Alben und PDFs", "Verkleinere große Videos, räum alte Alben auf, mach aus Fotos ein PDF oder verschieb private Bilder in einen versteckten Ordner."),
                ("Statistiken, die motivieren", "Du siehst, wie viele Fotos du geprüft und wie viel Speicher du freigegeben hast und wie viel deiner Mediathek schon erledigt ist."),
            ],
            "images": [
                ("de-categories.jpg", "Unroller-Kategorien: Alle, Zufall, große und kleine Dateien, ohne Album und Favoriten"),
                ("de-tools.jpg", "Unroller-Werkzeuge mit Duplikat-Finder und Album-Aufräumer"),
                ("de-stats.jpg", "Unroller-Statistik mit gelöschten Fotos und freigegebenem Speicher"),
            ],
        },
        "privacy": {
            "h2": "Deine Fotos bleiben auf deinem iPhone",
            "text": "Unroller sortiert deine Mediathek direkt auf dem Gerät. Fotos und Videos werden nie hochgeladen, und es gibt keine Werbung. Du kannst Zugriff auf die ganze Mediathek oder nur auf ausgewählte Fotos geben.",
            "link": "Zur Datenschutzerklärung (Englisch)",
        },
        "pricing": {
            "h2": "Kostenlos sortieren, mit Pro weiter löschen",
            "text": PRICING_DE + " Du willst kein Abo? Hier findest du [Foto-Cleaner ohne Abo im Vergleich](/compare/foto-cleaner-ohne-abo/).",
        },
        "faq_h2": "Fragen zum Aufräumen der iPhone-Fotos",
        "faq": [
            ("Wie räume ich meine iPhone-Galerie schnell auf?",
             "In kleinen Runden statt alles auf einmal. Fang mit dem an, was sich am schnellsten ansammelt, etwa Bildschirmfotos und alte Videos, und geh dann Monat für Monat vor. Fotos einzeln zu wischen geht schneller als Auswählen im Raster, weil du immer nur über ein Bild entscheidest."),
            ("Wird der Speicher frei, wenn ich Fotos lösche?",
             "Ja, aber nicht sofort. Gelöschte Fotos bleiben bis zu 30 Tage im Album „Zuletzt gelöscht“ und belegen weiter Speicher. Leer dieses Album in der Fotos-App, dann ist der Platz sofort frei."),
            ("Warum ist der iPhone-Speicher voll, obwohl ich Fotos gelöscht habe?",
             "Meist liegen die Fotos noch in „Zuletzt gelöscht“, oder iCloud-Fotos hat die Änderung noch nicht synchronisiert. Leer das Album, starte das iPhone neu und sieh unter Einstellungen > Allgemein > iPhone-Speicher nach. Wenn Fotos dort nicht der größte Posten ist, belegen Apps oder Systemdaten den Platz."),
            ("Kann ich iPhone-Fotos nach Größe sortieren?",
             "In der Fotos-App gibt es keine Sortierung nach Dateigröße. Mit Apples App Kurzbefehle kannst du aber ein Album anlegen, das mit den größten Dateien beginnt, und in Unroller zeigt die Kategorie „Größte Dateien“ deine 25 größten Fotos und Videos. Der Ratgeber zeigt [vier Wege, iPhone-Fotos nach Größe zu sortieren](/guides/iphone-fotos-nach-groesse-sortieren/)."),
            ("Wie lösche ich Duplikate auf dem iPhone?",
             "Ab iOS 16 sammelt die Fotos-App exakte Duplikate im Album „Duplikate“, wo du sie zusammenführen kannst. Unroller gruppiert zusätzlich ähnliche Fotos, etwa mehrere Aufnahmen derselben Szene, damit du eine behältst und den Rest löschst. Schritt für Schritt: [Duplikate auf dem iPhone löschen](/guides/iphone-duplikate-loeschen/)."),
            ("Wie lösche ich alle Bildschirmfotos auf einmal?",
             "Öffne in der Fotos-App das Album „Bildschirmfotos“, tippe auf „Auswählen“, dann auf „Alle auswählen“, und lösch sie. Wenn du ein paar behalten willst, wisch sie stattdessen in Unroller in der Kategorie Bildschirmfotos durch."),
            ("Löscht Unroller Fotos auch aus iCloud?",
             "Wenn iCloud-Fotos aktiv ist, wird ein auf dem iPhone gelöschtes Foto auf allen Geräten und in iCloud gelöscht. Unroller nutzt das normale Löschen der Fotos-App. Gelöschte Bilder landen also zuerst in „Zuletzt gelöscht“ und lassen sich 30 Tage lang wiederherstellen."),
            ("Ist Unroller kostenlos?",
             "Teilweise. Die ganze Mediathek durchwischen und sortieren ist kostenlos, die ersten 15 Löschungen auch. Danach brauchst du zum Löschen und für Zusatz-Tools wie Video-Kompressor und PDF-Konverter Unroller Pro. In Deutschland kostet Pro 44,99 € im Jahr, 7,99 € pro Woche oder einmalig 69,99 € (Stand Dezember 2026). Welche anderen Apps es als Einmalkauf gibt, zeigt der Vergleich [Foto-Cleaner fürs iPhone ohne Abo](/compare/foto-cleaner-ohne-abo/)."),
            ("Werden meine Fotos hochgeladen?",
             "Nein. Unroller verarbeitet deine Mediathek auf dem iPhone und lädt keine Fotos oder Videos hoch. Details stehen in der Datenschutzerklärung."),
        ],
        "cta": {"h2": "Fang mit einem Monat an", "text": "Nimm dir den letzten Monat vor, wisch ihn durch und sieh, wie viel Speicher du zurückbekommst."},
        "footer": {"support": "Support", "privacy": "Datenschutz", "terms": "Nutzungsbedingungen", "all": "Alle Apps"},
    },
}
