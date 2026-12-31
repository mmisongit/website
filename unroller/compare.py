"""Comparison pages for unroller.app/compare/. build.py renders them with the guide template.

Rules: the first H2 is the question a buyer types, answered in about 100 words, and it names when the other
app is the better pick. Competitor facts come only from their App Store listing (US) and carry the month they
were checked in. Re-check them, and update "modified", whenever a page is refreshed.
"""

CHECKED = "November 2026"
CHECKED_ROUNDUP = "December 2026"

COMPARE_INDEX = {
    "title": "Photo Cleaner App Comparisons | Unroller",
    "description": "Honest comparisons of iPhone photo cleaner apps: what each one does well, what it costs and when another app fits you better.",
    "h1": "Compare iPhone photo cleaner apps",
    "intro": "Side-by-side comparisons of apps that help you clean up your iPhone photos. Each page says when the other app is the better choice. Competitor details come from their App Store listings and are dated.",
}

COMPARISONS = [
    {
        "slug": "best-swipe-photo-cleaner-apps",
        "title": "Best Swipe Photo Cleaner Apps for iPhone (2026)",
        "description": "Four iPhone apps that let you swipe left to delete and right to keep, compared on features, iOS version and price, with when each one is the best pick.",
        "h1": "The best swipe photo cleaner apps for iPhone in 2026",
        "card": "Unroller, Swipewipe, Slidebox and Clever Cleaner compared: which swipe app fits storage, memories, albums or a small budget.",
        "published": "2026-12-07",
        "modified": "2026-12-28",
        "intro": [
            "The best swipe photo cleaner apps for iPhone are Unroller, Swipewipe, Slidebox and Clever Cleaner. All four show your photos one at a time so you can swipe left to delete and right to keep. Pick Unroller to get storage back month by month, Swipewipe if you also want memories features, Slidebox to sort photos into albums, and Clever Cleaner for the cheapest one-time purchase plus automatic scans. We make Unroller, so this page says for every app when it is the better choice than ours.",
        ],
        "sections": [
            {
                "h2": "Which swipe photo cleaner app is best?",
                "paras": [
                    "It depends on what you want from the cleanup. If your iPhone storage is full and you want to go through your whole library once, Unroller fits best: it crosses off each month you finish, can start with your largest files and compresses videos you keep. If you enjoy looking back at old photos, Swipewipe has On This Day, a photo map and streaks. If you want to file photos into albums while you swipe, Slidebox is built for exactly that. If you want a free app with daily limits, or the lowest one-time price, Clever Cleaner is the pick, and its automatic scan finds duplicates for you. If you'd rather not swipe at all, see the last section.",
                ],
            },
            {
                "h2": "Swipe photo cleaner apps side by side",
                "table": {
                    "caption": f"Based on each app's US App Store listing, checked in {CHECKED_ROUNDUP}.",
                    "head": ["", "Unroller", "Swipewipe", "Slidebox", "Clever Cleaner"],
                    "rows": [
                        ["Swipe to keep or delete", "Yes", "Yes", "Yes", "Yes, Swipe mode"],
                        ["Month by month progress", "Yes, finished months are crossed off", "Yes", "Not in its listing", "Not in its listing"],
                        ["Largest files first", "Yes, the Largest Files category", "Not in its listing", "Not in its listing", "Large videos by size"],
                        ["Similar photos", "Yes", "Yes, plus blurry shots", "Yes, compare and pick", "Yes, picks the best shot"],
                        ["Video compressor", "Yes", "Not in its listing", "Not in its listing", "Yes"],
                        ["Sort into albums", "Yes, from the swipe screen", "Not in its listing", "Yes, the core of the app", "Not in its listing"],
                        ["On This Day, photo map", "No", "Yes", "No", "No"],
                        ["Requires", "iOS 17 or later", "iOS 18 or later", "iOS 15 or later", "iOS 16 or later"],
                        ["US App Store rating", "4.7 from about 180 ratings", "4.7 from about 106,000 ratings", "4.8 from about 16,800 ratings", "4.8 from about 86,000 ratings"],
                        ["Price", "First 15 deletions free, then $39.99 a year, $6.99 a week or $59.99 once", "Weekly plans from $3.99 to $9.99, a yearly plan at $29.99", "Weekly, monthly and yearly plans with no free trial; lifetime unlock listed at $29.99 or $49.99", "Free within daily limits; $6.99 a week with a 3-day trial, or $19.99 once"],
                    ],
                },
            },
            {
                "h2": "Unroller: best for getting storage back",
                "paras": [
                    "Unroller works through your library one month at a time and crosses off each month you finish, so a camera roll of 20,000 photos turns into a list you can actually complete. Instead of starting at the oldest photo, you can open a category such as Largest Files, which lists the files that take up the most space, or Screenshots, Live Photos and photos that are not in any album. Photos you swipe left wait in a review list, so nothing is deleted until you confirm.",
                    "Swiping and sorting are free, and so are your first 15 deletions. After that, Pro costs $39.99 a year, $6.99 a week or $59.99 once. Unroller is the youngest app here, with far fewer ratings than the others, so you are trying something less proven.",
                ],
                "figure": ("en-months.jpg", "Unroller month list with finished months crossed out", "Unroller crosses off each month you finish."),
                "cta": True,
            },
            {
                "h2": "Swipewipe: best for looking back at your photos",
                "paras": [
                    "Swipewipe also swipes month by month, and it treats the cleanup as a trip through your memories. On This Day shows photos from the same date in earlier years, with a home screen widget and streaks, and the photo map shows your library by place. AI enhancement can sharpen old or blurry shots before you decide. It is the most rated swipe app in the US App Store. It needs iOS 18 and sells weekly and yearly plans. More in [Swipewipe vs Unroller](/compare/swipewipe-vs-unroller/).",
                ],
            },
            {
                "h2": "Slidebox: best for sorting photos into albums",
                "paras": [
                    "Slidebox was one of the first swipe photo apps, and it is still the fastest way to file photos into albums: you swipe through your photos and tap an album to move each one there, with undo and favorites along the way. It runs on iOS 15, so it also fits older iPhones. It sells subscriptions without a free trial and a lifetime unlock. More in [Slidebox alternatives](/compare/slidebox-alternatives/).",
                ],
            },
            {
                "h2": "Clever Cleaner: best free option",
                "paras": [
                    "Clever Cleaner is mainly an automatic cleaner: it finds duplicates and similar photos, picks the best shot, sorts large videos and screenshots and compresses media. Swipe mode is one tool among these. You can use it for free within daily limits, and its one-time purchase of $19.99 is the lowest in this list. CleverFiles says all processing happens on your iPhone.",
                    "Choose it if duplicates are your main problem or your budget is tight. Choose a dedicated swipe app if you want to work through the whole library in order.",
                ],
            },
            {
                "h2": "If you'd rather not swipe at all",
                "paras": [
                    "CleanMy®Phone, the app that used to be called Gemini Photos, scans your library and groups blurry photos, screenshots, large videos and duplicates, so you review lists instead of single photos. It is sold as a subscription with a three-day trial; see [Gemini Photos alternatives](/compare/gemini-photos-alternatives/).",
                    "The Photos app is free and handles two jobs well: the Duplicates album under Utilities merges exact copies, and the Screenshots album lets you delete all screenshots at once. Our guides on [deleting duplicates](/guides/delete-duplicate-photos-iphone/) and [deleting all screenshots](/guides/delete-all-screenshots-iphone/) show how.",
                ],
            },
            {
                "h2": "How we compared these apps",
                "paras": [
                    "We make Unroller. Details about the other apps come only from their US App Store listings, checked in December 2026, including features, iOS version, ratings and the in-app purchases they list. When a listing doesn't mention a feature, the table says so instead of guessing. Prices change often and can differ by country, so check the App Store before you buy.",
                ],
            },
        ],
        "faq": [
            ("Is there an app like Tinder for deleting photos?",
             "Yes. Unroller, Swipewipe and Slidebox show your photos one at a time, and you swipe to keep or delete, like on Tinder. Clever Cleaner has the same idea as its Swipe mode."),
            ("Is there a free swipe photo cleaner?",
             "Clever Cleaner is free within daily limits. Unroller lets you swipe and sort your whole library for free, and your first 15 deletions are free too. The Photos app is free but has no swipe mode."),
            ("Which swipe photo cleaner has a one-time purchase?",
             "Clever Cleaner lists a lifetime purchase at $19.99, Unroller at $59.99 and Slidebox at $29.99 or more. Swipewipe lists only weekly and yearly plans."),
            ("Which swipe photo cleaner works on iOS 17?",
             "Unroller, Slidebox and Clever Cleaner run on iOS 17. Swipewipe needs iOS 18 or later."),
            ("Are photos deleted right away when I swipe left?",
             "No. In all of these apps, deleted photos go to Recently Deleted in the Photos app, where you can restore them for 30 days. Empty it to get the storage back right away."),
        ],
        "related": ["swipewipe-vs-unroller", "slidebox-alternatives", "photo-cleaner-no-subscription", "clean-up-camera-roll-fast"],
    },
    {
        "slug": "photo-cleaner-no-subscription",
        "group": "no-subscription",
        "title": "iPhone Photo Cleaner Apps Without a Subscription",
        "description": "Which iPhone photo cleaner apps you can buy once instead of paying every week: one-time prices, what you get for free and when a plan is cheaper.",
        "h1": "iPhone photo cleaner apps without a subscription",
        "card": "Clever Cleaner, Unroller and Slidebox sell a one-time purchase; Swipewipe and CleanMy®Phone mainly sell plans. Prices and free options compared.",
        "published": "2026-12-14",
        "modified": "2026-12-28",
        "intro": [
            "Three well-known iPhone photo cleaners sell a one-time purchase instead of only a subscription: Clever Cleaner for $19.99, Unroller for $59.99 and Slidebox from $29.99, based on their US App Store listings in December 2026. Swipewipe and CleanMy®Phone are sold mainly as weekly, monthly or yearly plans. If you only need one cleanup, a free option may be enough: the Photos app handles duplicates and screenshots, Clever Cleaner is free within daily limits, and Unroller lets you delete your first 15 photos for free. We make Unroller, so each section says when another app is the better buy.",
        ],
        "sections": [
            {
                "h2": "Which photo cleaner app has a one-time purchase?",
                "paras": [
                    "Clever Cleaner has the cheapest one-time purchase at $19.99 and suits you if duplicates and similar shots are the main problem, because it finds them automatically. Unroller costs $59.99 once and suits you if you want to swipe through your whole library month by month and start with the files that take up the most space. Slidebox sells a lifetime unlock listed at $29.99 or $49.99 and is the best choice for sorting photos into albums. Swipewipe lists no one-time purchase, and CleanMy®Phone describes only subscriptions. A weekly plan adds up fast: at $6.99 a week, Clever Cleaner's plan costs more than its lifetime unlock after three weeks.",
                ],
            },
            {
                "h2": "One-time purchases and plans side by side",
                "table": {
                    "caption": f"Based on each app's US App Store listing, checked in {CHECKED_ROUNDUP}. Prices differ by country and change often.",
                    "head": ["", "One-time purchase", "Plans", "Free without paying"],
                    "rows": [
                        ["Clever Cleaner", "$19.99 lifetime", "$6.99 a week with a 3-day trial", "Yes, within daily limits"],
                        ["Unroller", "$59.99 lifetime", "$39.99 a year or $6.99 a week", "Swiping, sorting and your first 15 deletions"],
                        ["Slidebox", "Lifetime unlock listed at $29.99 or $49.99", "Weekly, monthly and yearly, no free trial", "Not in its listing"],
                        ["CleanMy®Phone", "An item called Unlimited access at $34.99; the description mentions only plans", "$36.99 a year or $7.99 a month, 3-day trial", "Not in its listing"],
                        ["Swipewipe", "Not in its listing", "Weekly plans from $3.99 to $9.99, $29.99 a year", "Not in its listing"],
                        ["Photos app", "Free, built in", "None", "Duplicates and screenshots in bulk"],
                    ],
                },
            },
            {
                "h2": "Clever Cleaner: the cheapest one-time purchase",
                "paras": [
                    "Clever Cleaner scans your library for duplicates and similar photos, picks the best shot of each group, sorts large videos and screenshots and compresses media. It also has a Swipe mode for going through photos one at a time. You can use it for free within daily limits, and the lifetime purchase removes them for $19.99. CleverFiles says all processing happens on your iPhone. Pick it if you want the lowest price and an automatic scan.",
                ],
            },
            {
                "h2": "Unroller: one purchase for a full swipe cleanup",
                "paras": [
                    "Unroller shows your photos one at a time and works through your library month by month, crossing off each month you finish. The Largest Files category shows your 25 largest photos and videos, and a video compressor shrinks the clips you keep. You can also [find your largest files without an extra app](/guides/sort-iphone-photos-by-size/). Photos you swipe left wait in a review list until you confirm.",
                    "Swiping and sorting are free, and so are your first 15 deletions, so you can see whether the app fits before you pay. Pro then costs $59.99 once, or $39.99 a year or $6.99 a week if you prefer a plan. Unroller has far fewer ratings than the other apps here, so it is the less proven choice.",
                ],
                "figure": ("en-categories.jpg", "Unroller categories, with Largest Files still labeled Big Size in this older version", "Start with the Largest Files category to free the most space first. It was called Big Size when this screenshot was taken."),
                "cta": True,
            },
            {
                "h2": "Slidebox: a lifetime unlock for album sorting",
                "paras": [
                    "Slidebox is built around albums: you swipe through photos and tap an album to file each one, with undo and favorites. Its listing shows two lifetime unlocks, at $29.99 and $49.99, next to plans without a free trial, so check which one the app offers you. It runs on iOS 15 and later. More in [Slidebox alternatives](/compare/slidebox-alternatives/).",
                ],
            },
            {
                "h2": "Apps sold mainly as subscriptions",
                "paras": [
                    "Swipewipe sells weekly plans from $3.99 to $9.99 and a yearly plan at $29.99, and its listing mentions no one-time purchase. It adds memories features such as On This Day and a photo map; see [Swipewipe vs Unroller](/compare/swipewipe-vs-unroller/). CleanMy®Phone, formerly Gemini Photos, describes a yearly plan with a three-day trial. Its list of in-app purchases also shows an item called Unlimited access at $34.99, but the description doesn't explain it, so check in the app before you count on it. More in [Gemini Photos alternatives](/compare/gemini-photos-alternatives/).",
                ],
            },
            {
                "h2": "Free ways to clean up without buying anything",
                "paras": [
                    "The Photos app does two jobs for free. On iOS 16 and later, the Duplicates album under Utilities merges exact copies, and the Screenshots album lets you select and delete all screenshots at once. Our guides on [deleting duplicates](/guides/delete-duplicate-photos-iphone/) and [deleting all screenshots](/guides/delete-all-screenshots-iphone/) walk through both. Whatever you use, deleted photos first go to Recently Deleted, so empty it to get the storage back right away.",
                ],
            },
            {
                "h2": "Is a one-time purchase worth it?",
                "paras": [
                    "If you keep cleaning up every few months, yes: a lifetime unlock pays for itself within a few months compared with a weekly plan. At $6.99 a week, Unroller's weekly plan costs more than its $59.99 lifetime purchase after nine weeks. If you only need one big cleanup and finish it within a week or two, the weekly plan can be cheaper; cancel in your Apple Account settings right after the cleanup.",
                ],
            },
        ],
        "faq": [
            ("Which iPhone photo cleaner app has no subscription?",
             "Clever Cleaner, Unroller and Slidebox sell a one-time purchase besides their plans. In the US App Store in December 2026 they cost $19.99, $59.99 and from $29.99."),
            ("Is there a free photo cleaner app for iPhone?",
             "The Photos app is free and handles duplicates and screenshots. Clever Cleaner is free within daily limits, and Unroller lets you swipe through your whole library and delete your first 15 photos for free."),
            ("Can I restore a one-time purchase on a new iPhone?",
             "Yes. A one-time purchase belongs to your Apple Account. Sign in with the same account on the new iPhone and use Restore Purchases in the app."),
            ("Do these apps upload my photos?",
             "CleverFiles says Clever Cleaner works fully on the device, and MacPaw says the same about CleanMy®Phone. Unroller sorts your library on the iPhone and never uploads photos or videos."),
        ],
        "related": ["best-swipe-photo-cleaner-apps", "swipewipe-vs-unroller", "gemini-photos-alternatives"],
    },
    {
        "slug": "foto-cleaner-ohne-abo",
        "lang": "de",
        "group": "no-subscription",
        "footer_label": "Foto-Cleaner ohne Abo",
        "title": "Foto-Cleaner fürs iPhone ohne Abo: Apps im Vergleich",
        "description": "Welche iPhone-Apps zum Fotos-Aufräumen du einmal kaufen kannst statt jede Woche zu zahlen: Einmalpreise, was gratis geht und wann ein Abo günstiger ist.",
        "h1": "Foto-Cleaner fürs iPhone ohne Abo",
        "card": "Clever Cleaner, Unroller und Slidebox gibt es als Einmalkauf, Swipewipe und CleanMy®Phone vor allem im Abo. Preise und Gratis-Wege im Vergleich.",
        "published": "2026-12-14",
        "modified": "2026-12-28",
        "intro": [
            "Drei bekannte Apps zum Aufräumen der iPhone-Fotos gibt es als Einmalkauf statt nur im Abo: Clever Cleaner für 22,99 €, Unroller für 69,99 € und Slidebox ab 34,99 €, laut ihren Einträgen im deutschen App Store im Dezember 2026. Swipewipe und CleanMy®Phone verkaufen vor allem Wochen-, Monats- oder Jahresabos. Wenn du nur einmal gründlich aufräumen willst, reicht vielleicht ein Gratis-Weg: Die Fotos-App erledigt Duplikate und Bildschirmfotos, Clever Cleaner ist innerhalb von Tageslimits kostenlos, und mit Unroller löschst du die ersten 15 Fotos gratis. Wir entwickeln Unroller, deshalb steht bei jeder App, wann sie der bessere Kauf ist.",
        ],
        "sections": [
            {
                "h2": "Welche Foto-Aufräum-App gibt es ohne Abo?",
                "paras": [
                    "Clever Cleaner hat mit 22,99 € den günstigsten Einmalkauf und passt, wenn vor allem Duplikate und ähnliche Fotos stören, weil die App sie automatisch findet. Unroller kostet einmalig 69,99 € und passt, wenn du deine ganze Mediathek Monat für Monat per Wischen durchgehen und mit den größten Dateien anfangen willst. Slidebox bietet eine lebenslange Freischaltung für 34,99 € oder 59,99 € und ist die beste Wahl, um Fotos beim Wischen in Alben zu sortieren. Swipewipe nennt keinen Einmalkauf, und CleanMy®Phone beschreibt nur Abos. Ein Wochenabo summiert sich schnell: Bei 7,99 € pro Woche kostet das Abo von Clever Cleaner nach drei Wochen mehr als der Einmalkauf.",
                ],
            },
            {
                "h2": "Einmalkauf und Abos im Vergleich",
                "table": {
                    "caption": "Laut dem Eintrag jeder App im deutschen App Store, geprüft im Dezember 2026. Preise ändern sich oft.",
                    "head": ["", "Einmalkauf", "Abos", "Kostenlos"],
                    "rows": [
                        ["Clever Cleaner", "22,99 € für immer", "7,99 € pro Woche mit 3 Tagen Testphase", "Ja, innerhalb von Tageslimits"],
                        ["Unroller", "69,99 € für immer", "44,99 € im Jahr oder 7,99 € pro Woche", "Wischen, Sortieren und die ersten 15 Löschungen"],
                        ["Slidebox", "Lebenslang für 34,99 € oder 59,99 € gelistet", "Wochen-, Monats- und Jahresabos", "Nicht im Eintrag"],
                        ["CleanMy®Phone", "Ein Kauf namens Unlimited access für 39,99 €; die Beschreibung nennt nur Abos", "39,99 € im Jahr oder 8,99 € im Monat, 3 Tage Testphase", "Nicht im Eintrag"],
                        ["Swipewipe", "Nicht im Eintrag", "Wochenabos von 3,99 € bis 9,99 €, 29,49 € im Jahr", "Nicht im Eintrag"],
                        ["Fotos-App", "Kostenlos, eingebaut", "Keine", "Duplikate und Bildschirmfotos auf einmal"],
                    ],
                },
            },
            {
                "h2": "Clever Cleaner: der günstigste Einmalkauf",
                "paras": [
                    "Clever Cleaner durchsucht deine Mediathek nach Duplikaten und ähnlichen Fotos, wählt in jeder Gruppe das beste Bild aus, sortiert große Videos und Bildschirmfotos und komprimiert Medien. Dazu kommt ein Wisch-Modus, mit dem du Fotos einzeln durchgehst. Innerhalb von Tageslimits ist die App kostenlos, der Einmalkauf für 22,99 € hebt die Limits auf. Laut Hersteller CleverFiles läuft alles auf dem iPhone. Nimm sie, wenn du den niedrigsten Preis und einen automatischen Scan willst.",
                ],
            },
            {
                "h2": "Unroller: einmal kaufen, alles per Wischen aufräumen",
                "paras": [
                    "Unroller zeigt dir deine Fotos einzeln und geht deine Mediathek Monat für Monat durch; jeden fertigen Monat streicht die App ab. Auf Wunsch zeigt dir Unroller zuerst die Fotos und Videos, die am meisten Platz brauchen, damit schon die ersten Wischer viel Speicher freigeben, und ein Video-Kompressor verkleinert die Clips, die du behalten willst. Was du nach links wischst, landet erst in einer Prüfliste und wird erst gelöscht, wenn du bestätigst.",
                    "Wischen und Sortieren sind kostenlos, die ersten 15 Löschungen auch, so siehst du vor dem Kauf, ob die App zu dir passt. Danach kostet Pro einmalig 69,99 €, oder 44,99 € im Jahr bzw. 7,99 € pro Woche. Unroller hat deutlich weniger Bewertungen als die anderen Apps hier und ist damit die weniger erprobte Wahl.",
                ],
                "figure": ("de-categories.jpg", "Unroller-Kategorien, darunter die größten Dateien und Fotos ohne Album", "Fang mit den größten Dateien an, dann gibst du am schnellsten Speicher frei."),
                "cta": True,
            },
            {
                "h2": "Slidebox: lebenslange Freischaltung zum Sortieren in Alben",
                "paras": [
                    "Slidebox ist für Alben gebaut: Du wischst durch deine Fotos und tippst auf ein Album, um jedes Foto dort abzulegen, mit Rückgängig und Favoriten. Der Eintrag zeigt zwei lebenslange Freischaltungen für 34,99 € und 59,99 € neben Wochen-, Monats- und Jahresabos; welche dir angeboten wird, siehst du in der App. Slidebox läuft ab iOS 15.",
                ],
            },
            {
                "h2": "Apps, die es vor allem im Abo gibt",
                "paras": [
                    "Swipewipe verkauft Wochenabos von 3,99 € bis 9,99 € und ein Jahresabo für 29,49 €; einen Einmalkauf nennt der Eintrag nicht. Dafür hat die App Erinnerungs-Funktionen wie „An diesem Tag“ und eine Fotokarte. CleanMy®Phone, früher Gemini Photos, beschreibt ein Jahresabo mit drei Tagen Testphase. In der Liste der In-App-Käufe steht zusätzlich ein Kauf namens Unlimited access für 39,99 €, den die Beschreibung nicht erklärt; prüfe das in der App, bevor du dich darauf verlässt.",
                ],
            },
            {
                "h2": "Gratis aufräumen, ohne etwas zu kaufen",
                "paras": [
                    "Die Fotos-App erledigt zwei Aufgaben kostenlos. Ab iOS 16 fasst das Album Duplikate unter Sonstiges exakte Kopien zusammen, und im Album Bildschirmfotos kannst du alle Screenshots auf einmal auswählen und löschen. Egal womit du aufräumst: Gelöschte Fotos landen zuerst in Zuletzt gelöscht. Leere diesen Ordner, dann bekommst du den Speicher sofort zurück.",
                ],
            },
            {
                "h2": "Lohnt sich ein Einmalkauf?",
                "paras": [
                    "Wenn du alle paar Monate aufräumst, ja: Eine lebenslange Freischaltung rechnet sich gegenüber einem Wochenabo nach wenigen Monaten. Bei 7,99 € pro Woche kostet das Wochenabo von Unroller nach neun Wochen mehr als der Einmalkauf für 69,99 €. Wenn du nur einmal gründlich aufräumen willst und in ein bis zwei Wochen fertig bist, kann das Wochenabo günstiger sein; kündige das Abo nach dem Aufräumen in den Einstellungen deines Apple Accounts.",
                ],
            },
        ],
        "faq": [
            ("Welche Foto-Aufräum-App fürs iPhone gibt es ohne Abo?",
             "Clever Cleaner, Unroller und Slidebox bieten neben Abos einen Einmalkauf an. Im deutschen App Store kosten sie im Dezember 2026 22,99 €, 69,99 € und ab 34,99 €."),
            ("Gibt es eine kostenlose App zum Fotos-Aufräumen?",
             "Die Fotos-App ist kostenlos und erledigt Duplikate und Bildschirmfotos. Clever Cleaner ist innerhalb von Tageslimits gratis, und mit Unroller wischst du durch deine ganze Mediathek und löschst die ersten 15 Fotos kostenlos."),
            ("Kann ich einen Einmalkauf auf ein neues iPhone mitnehmen?",
             "Ja. Ein Einmalkauf gehört zu deinem Apple Account. Melde dich auf dem neuen iPhone mit demselben Account an und tippe in der App auf Kauf wiederherstellen."),
            ("Gibt es eine App, mit der man Fotos per Wischen löschen kann?",
             "Ja. Unroller, Swipewipe und Slidebox zeigen dir Fotos einzeln: nach links wischen zum Löschen, nach rechts zum Behalten. Clever Cleaner hat dafür einen Wisch-Modus."),
        ],
        "related": ["iphone-duplikate-loeschen", "iphone-fotos-nach-groesse-sortieren"],
    },
    {
        "slug": "swipewipe-vs-unroller",
        "title": "Swipewipe vs Unroller: Which Swipe Photo Cleaner?",
        "description": "Swipewipe and Unroller both let you swipe through your iPhone photos month by month. Where each one is better, what they cost and who should pick which.",
        "h1": "Swipewipe vs Unroller: which swipe photo cleaner should you use?",
        "card": "Both apps swipe month by month. Swipewipe adds memories features, Unroller focuses on storage and offers a lifetime purchase.",
        "published": "2026-11-30",
        "modified": "2026-12-28",
        "intro": [
            "Swipewipe and Unroller clean up your iPhone photos the same basic way: swipe left to delete, right to keep, one month at a time. Pick Swipewipe if you also want features around your memories, such as On This Day with a widget and streaks, a photo map and AI photo enhancement. Pick Unroller if your main goal is storage: it lists your largest files first, compresses videos, runs on iOS 17 and offers a one-time lifetime purchase.",
        ],
        "sections": [
            {
                "h2": "Which is better, Swipewipe or Unroller?",
                "paras": [
                    "For most people, the deciding question is why you are cleaning up. If you want to enjoy old photos along the way, Swipewipe is the better app. It has far more ratings, a daily On This Day view, a map of where your photos were taken and a bookmark for photos you want to decide on later. If your iPhone storage is full and you want the space back with the fewest swipes, Unroller fits better, because it can start with the photos and videos that take up the most space. Unroller also runs on iOS 17, while Swipewipe needs iOS 18.",
                ],
            },
            {
                "h2": "Swipewipe and Unroller side by side",
                "table": {
                    "caption": f"Based on each app's US App Store listing, checked in {CHECKED}.",
                    "head": ["", "Swipewipe", "Unroller"],
                    "rows": [
                        ["Swipe to keep or delete", "Yes, right to keep, left to delete", "Yes, right to keep, left to delete"],
                        ["Month by month", "Yes", "Yes, finished months are crossed off"],
                        ["Largest files first", "Not in its listing", "Yes, the Largest Files category"],
                        ["Similar photos", "Yes, plus blurry shots", "Yes, duplicate and similar finder"],
                        ["Video compressor", "Not in its listing", "Yes"],
                        ["On This Day, widget, streaks", "Yes", "No"],
                        ["Photo map", "Yes", "No"],
                        ["AI photo enhancement", "Yes", "No"],
                        ["Decide later", "Yes, bookmark a photo", "No, but deletions wait in a review list"],
                        ["Requires", "iOS 18 or later", "iOS 17 or later"],
                        ["US App Store rating", "4.7 from about 105,000 ratings", "4.7 from about 180 ratings"],
                        ["Price", "Weekly plans from $3.99 to $9.99, a yearly plan at $29.99", "First 15 deletions free, then $39.99 a year, $6.99 a week or $59.99 once"],
                    ],
                },
            },
            {
                "h2": "Where Swipewipe is the better choice",
                "paras": [
                    "Swipewipe treats cleanup as a way to look back at your photos. On This Day shows what you took on this date in earlier years, and the widget brings it to your home screen. Streaks reward you for coming back every day. The photo map shows your library by place, and AI enhancement can sharpen old or blurry pictures before you decide to keep them.",
                    "It is also the more established app. With about 105,000 ratings in the US App Store, many more people have tested it than Unroller. And if you plan to pay for a full year, its listed yearly plan at $29.99 costs less than Unroller's $39.99.",
                ],
            },
            {
                "h2": "Where Unroller is the better choice",
                "paras": [
                    "Unroller is built around one number: how much storage you get back. The Largest Files category sorts your photos and videos by file size, so the first few swipes can free gigabytes. The counter shows how much space the photos you marked take up, and the video compressor shrinks the clips you want to keep. See [how to find your largest photos](/guides/sort-iphone-photos-by-size/) for the full approach.",
                    "You can also buy it once. Your first 15 deletions are free, and Pro is available as a one-time purchase of $59.99, so you are not tied to a weekly or yearly plan. Unroller works on iOS 17, which matters if your iPhone can't update to iOS 18.",
                ],
                "figure": ("en-categories.jpg", "Unroller categories, with Largest Files still labeled Big Size in this older version", "Start with the Largest Files category to free the most space first. It was called Big Size when this screenshot was taken."),
                "cta": True,
            },
            {
                "h2": "What both apps have in common",
                "paras": [
                    "Both apps work on the photo library you already have in the Photos app. A photo you delete in either app goes to Recently Deleted, where you can restore it for 30 days. If iCloud Photos is turned on, the deletion also reaches your other devices and iCloud. Empty Recently Deleted when you are done, or the storage won't come back right away; [this guide](/guides/iphone-storage-full-after-deleting-photos/) explains why.",
                    "You can also try both. They don't conflict, and each one only changes what you swipe away.",
                ],
            },
        ],
        "faq": [
            ("Is Swipewipe free?",
             "Swipewipe is free to download and sells weekly plans and a yearly plan inside the app. Its App Store listing doesn't say how much you can do without paying, so check in the app before you start a large cleanup."),
            ("Does Unroller work on older iPhones?",
             "Unroller needs iOS 17 or later. Swipewipe needs iOS 18 or later, so on an iPhone that stops at iOS 17, Unroller is the one that installs."),
            ("Can I switch from Swipewipe to Unroller?",
             "Yes. Both apps use your normal photo library, so there is nothing to move. Your progress inside Swipewipe doesn't carry over, but photos you already deleted stay deleted."),
            ("Which app frees up more storage?",
             "Both free the same space for the same photos. Unroller can show you the largest files first, so you usually reach a big number with fewer decisions."),
        ],
        "related": ["best-swipe-photo-cleaner-apps", "photo-cleaner-no-subscription", "slidebox-alternatives", "sort-iphone-photos-by-size"],
    },
    {
        "slug": "slidebox-alternatives",
        "title": "Slidebox Alternatives for Cleaning Up iPhone Photos",
        "description": "Looking for an app like Slidebox? How Unroller, Swipewipe, CleanMy®Phone and the Photos app compare, and when Slidebox is still the best pick.",
        "h1": "Slidebox alternatives: other ways to clean up your iPhone photos",
        "card": "When Slidebox is still the right app, and which alternative fits if you care more about storage, memories or automatic scans.",
        "published": "2026-11-30",
        "modified": "2026-12-28",
        "intro": [
            "The closest alternatives to Slidebox are Unroller and Swipewipe, which also let you swipe through photos one at a time. Unroller suits you if you want storage back and like to work month by month. Swipewipe adds memories features such as On This Day. If you would rather have an app scan for clutter automatically, look at CleanMy®Phone. And if your main job is sorting photos into albums, Slidebox itself is still the best tool for it.",
        ],
        "sections": [
            {
                "h2": "What is the best alternative to Slidebox?",
                "paras": [
                    "It depends on why you use Slidebox. Slidebox is built around albums: you swipe through photos and tap an album to file each one, with undo and favorites along the way. No alternative does that better, so if album sorting is your goal, stay with it. If you mostly use Slidebox to delete photos and free storage, Unroller is the better fit, because it finds your largest files, compresses videos and tracks which months you have finished. If you want reminders of old photos, try Swipewipe. If you don't want to look at every photo, CleanMy®Phone scans for you.",
                ],
            },
            {
                "h2": "Slidebox and Unroller side by side",
                "table": {
                    "caption": f"Based on each app's US App Store listing, checked in {CHECKED}.",
                    "head": ["", "Slidebox", "Unroller"],
                    "rows": [
                        ["Swipe through photos", "Yes", "Yes, right to keep, left to delete"],
                        ["Sort into albums while swiping", "Yes, the core of the app", "Yes, from the swipe screen"],
                        ["Undo and favorites", "Yes", "Yes"],
                        ["Similar photos", "Yes, compare and pick", "Yes, duplicate and similar finder"],
                        ["Month by month progress", "Not in its listing", "Yes, finished months are crossed off"],
                        ["Largest files first", "Not in its listing", "Yes, the Largest Files category"],
                        ["Video compressor", "Not in its listing", "Yes"],
                        ["Requires", "iOS 15 or later", "iOS 17 or later"],
                        ["US App Store rating", "4.8 from about 16,800 ratings", "4.7 from about 180 ratings"],
                        ["Price", "$4.99 a month or $49.99 a year, no free trial; lifetime unlock available", "First 15 deletions free, then $39.99 a year, $6.99 a week or $59.99 once"],
                    ],
                },
            },
            {
                "h2": "Unroller: for getting storage back",
                "paras": [
                    "Unroller shows one photo at a time and works through your library month by month, crossing off each month you finish. Instead of starting at the oldest photo, you can open a category such as Screenshots, Live Photos, photos that are not in any album, or Largest Files, which lists the files that take up the most space. The photos you swipe left wait in a review list, so nothing is deleted until you confirm.",
                    "Swiping, sorting and your first 15 deletions are free. After that, Pro costs $39.99 a year, $6.99 a week or $59.99 once. Choose Unroller over Slidebox if your iPhone storage is full and filing photos into albums is not the point.",
                ],
                "figure": ("en-months.jpg", "Unroller month list with finished months crossed out", "Unroller crosses off each month you finish."),
                "cta": True,
            },
            {
                "h2": "Swipewipe: for looking back at your photos",
                "paras": [
                    "Swipewipe also works month by month with left and right swipes. On top of that it has On This Day with a home screen widget and streaks, a photo map and AI enhancement for old or blurry photos. It needs iOS 18 or later and sells weekly plans and a yearly plan. See [Swipewipe vs Unroller](/compare/swipewipe-vs-unroller/) for a direct comparison.",
                ],
            },
            {
                "h2": "CleanMy®Phone: for automatic scans",
                "paras": [
                    "CleanMy®Phone, the app MacPaw used to call Gemini Photos, doesn't make you swipe through everything. It scans your library and groups blurry photos, old screenshots, large videos and duplicates, so you review a list instead. It also merges duplicate contacts. It is sold as a subscription with a three-day trial. More in [Gemini Photos alternatives](/compare/gemini-photos-alternatives/).",
                ],
            },
            {
                "h2": "The Photos app: free, for duplicates and screenshots",
                "paras": [
                    "Before you pay for any app, check what Photos already does. On iOS 16 and later, the Duplicates album under Utilities merges exact copies, and the Screenshots album lets you select and delete all screenshots at once. It has no swiping and no sorting by size. Our guides on [deleting duplicates](/guides/delete-duplicate-photos-iphone/) and [deleting all screenshots](/guides/delete-all-screenshots-iphone/) walk through both.",
                ],
            },
        ],
        "faq": [
            ("Is there a free alternative to Slidebox?",
             "The Photos app is free and handles exact duplicates and screenshots in bulk. Unroller lets you swipe through and sort your whole library for free, and your first 15 deletions are free too."),
            ("Does Slidebox have a free trial?",
             "No. Slidebox's App Store listing says its monthly and yearly subscriptions have no free trial. It also offers a one-time purchase that unlocks the full version."),
            ("Can Unroller sort photos into albums like Slidebox?",
             "Yes, you can add a photo to an album from the swipe screen. Slidebox is still faster if filing every photo into albums is your main goal."),
            ("Will I lose anything if I switch from Slidebox?",
             "No. Slidebox and Unroller both work on your normal photo library, so albums you made in Slidebox stay in the Photos app."),
        ],
        "related": ["best-swipe-photo-cleaner-apps", "photo-cleaner-no-subscription", "swipewipe-vs-unroller", "clean-up-camera-roll-fast"],
    },
    {
        "slug": "gemini-photos-alternatives",
        "title": "Gemini Photos Alternatives (Now CleanMy®Phone)",
        "description": "Gemini Photos is now called CleanMy®Phone. What it does today, what it costs and which alternatives fit if you'd rather swipe through your photos yourself.",
        "h1": "Gemini Photos alternatives, now that it's called CleanMy®Phone",
        "card": "Gemini Photos was renamed CleanMy®Phone. When it's still the best pick, and which app fits if you want to decide photo by photo.",
        "published": "2026-11-30",
        "modified": "2026-12-28",
        "intro": [
            "Gemini Photos still exists, under a new name: MacPaw renamed it CleanMy®Phone. It scans your library for blurry shots, screenshots, large videos and duplicates and lets you clean them up from a list. If you'd rather decide about each photo yourself, the main alternatives are Unroller and Swipewipe, which show your photos one at a time so you can swipe to keep or delete. For exact duplicates only, the free Duplicates album in the Photos app may be enough.",
        ],
        "sections": [
            {
                "h2": "What is the best alternative to Gemini Photos?",
                "paras": [
                    "If you liked Gemini Photos for its automatic scan, the best choice is CleanMy®Phone itself, because it is the same app with more features: it also merges duplicate contacts, converts Live Photos to still images and sorts your library into AI categories. Pick Unroller instead if automatic suggestions miss the photos you actually want gone, such as old memes, receipts or a hundred photos from one evening. Swiping through a month at a time catches those, and you can start with the largest files. Unroller also offers a one-time purchase, while CleanMy®Phone is sold as a subscription.",
                ],
            },
            {
                "h2": "CleanMy®Phone and Unroller side by side",
                "table": {
                    "caption": f"Based on each app's US App Store listing, checked in {CHECKED}.",
                    "head": ["", "CleanMy®Phone", "Unroller"],
                    "rows": [
                        ["How you clean up", "Automatic scan, then review groups", "Swipe through photos one at a time"],
                        ["Duplicates and similar photos", "Yes", "Yes"],
                        ["Blurry photos", "Yes", "No"],
                        ["Largest files first", "Large videos group", "Yes, the Largest Files category for photos and videos"],
                        ["Video compressor", "Yes", "Yes"],
                        ["Month by month progress", "Not in its listing", "Yes, finished months are crossed off"],
                        ["Contacts cleanup", "Yes, merges duplicate contacts", "No"],
                        ["Live Photos to still images", "Yes", "No"],
                        ["Requires", "iOS 17 or later", "iOS 17 or later"],
                        ["US App Store rating", "4.6 from about 22,900 ratings", "4.7 from about 180 ratings"],
                        ["Price", "Subscription with a 3-day trial; listed at $36.99 a year or $7.99 a month", "First 15 deletions free, then $39.99 a year, $6.99 a week or $59.99 once"],
                    ],
                },
            },
            {
                "h2": "Where CleanMy®Phone is the better choice",
                "paras": [
                    "CleanMy®Phone saves you from looking at every photo. Its scan finds blurry shots, old screenshots, large videos and duplicates, and its AI categories such as Travel, Pets or Documents make a big library easier to browse. It also cleans duplicate contacts, which Unroller doesn't do, and you can mark photos as Sensitive so cleanups skip them. MacPaw says the app works fully on the device and doesn't upload your photos.",
                    "If you have tens of thousands of photos and mostly want the obvious clutter gone, that automatic approach is faster than swiping.",
                ],
            },
            {
                "h2": "Where Unroller is the better choice",
                "paras": [
                    "Automatic scans only find what looks like clutter. Most camera rolls are full of photos that are sharp and unique but no longer needed: parking spots, product photos, twenty shots of the same sunset. Unroller shows them one at a time, so a decision takes a second, and you work month by month until the whole library is done. Start with the Largest Files category to free the most space first.",
                    "You can also buy Unroller once. Swiping is free, the first 15 deletions are free, and Pro is available as a one-time purchase of $59.99 instead of a subscription.",
                ],
                "figure": ("en-delete.jpg", "Unroller with a photo swiped left to delete", "Swipe left to delete, right to keep."),
                "cta": True,
            },
            {
                "h2": "Other alternatives",
                "paras": [
                    "Swipewipe is another swipe app, with On This Day, a photo map and AI enhancement; see [Swipewipe vs Unroller](/compare/swipewipe-vs-unroller/). Slidebox is the best choice if you want to sort photos into albums; see [Slidebox alternatives](/compare/slidebox-alternatives/).",
                    "For exact duplicates, you may not need an app at all. On iOS 16 and later, the Photos app collects them in the Duplicates album under Utilities, where you can merge them in one go. [This guide](/guides/delete-duplicate-photos-iphone/) shows how, and what to do about near-identical shots it misses.",
                ],
            },
        ],
        "faq": [
            ("Is Gemini Photos still available?",
             "Yes, under a new name. MacPaw renamed Gemini Photos to CleanMy®Phone. If you had a Gemini Photos subscription, you find it in the same app."),
            ("Is CleanMy®Phone free?",
             "It is free to download. To use all features you need a subscription, which starts with a three-day free trial."),
            ("Is there a one-time purchase alternative to CleanMy®Phone?",
             "Unroller offers Pro as a one-time purchase of $59.99 in the US, besides yearly and weekly plans. Slidebox also sells a one-time unlock."),
            ("Do these apps upload my photos?",
             "MacPaw says CleanMy®Phone works fully on the device. Unroller also sorts your library on the iPhone and never uploads photos or videos."),
        ],
        "related": ["best-swipe-photo-cleaner-apps", "photo-cleaner-no-subscription", "swipewipe-vs-unroller", "delete-duplicate-photos-iphone"],
    },
]
