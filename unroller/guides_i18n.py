"""Guides in other languages for unroller.app/guides/. build.py renders them next to the English ones.

Add a language only where the search volume supports it, and write from local keyword research instead of
translating. Pages with the same "group" are linked to each other with hreflang. System labels (action and menu
names) are the ones iOS 27 shows in that language.

Size guide, monthly searches (Google Ads, December 2026): Germany about 110 for photos and 90 for videos; Japan
about 210, 170 and 110 for the main phrasings. Spanish and French had 10 or fewer, so they have no page.

Duplicates guide, same source: Germany about 1,000 and 390 for the two main phrasings, Japan about 880 and 720.
"""

GUIDES_I18N = [
    {
        "slug": "iphone-fotos-nach-groesse-sortieren",
        "lang": "de",
        "group": "sort-by-size",
        "footer_label": "Fotos nach Größe sortieren",
        "title": "iPhone-Fotos und Videos nach Größe sortieren: 4 Wege",
        "description": "Die Fotos-App kann nicht nach Dateigröße sortieren, Apples Kurzbefehle-App schon. Vier Wege zu deinen größten Fotos und Videos, Schritt für Schritt.",
        "h1": "iPhone-Fotos und Videos nach Größe sortieren",
        "card": "Die Fotos-App kann nicht nach Dateigröße sortieren. Vier Wege zu den Fotos und Videos, die am meisten Platz brauchen.",
        "published": "2026-12-30",
        "intro": [
            "In der Fotos-App auf dem iPhone kannst du deine Mediathek nicht nach Dateigröße sortieren. Mit Apples kostenloser App Kurzbefehle geht es trotzdem: Drei Aktionen legen deine größten Fotos und Videos in ein Album, das größte zuerst. Außerdem kannst du im Album Videos nach langen Clips suchen, die Größe einer einzelnen Datei in den Infos nachsehen oder deine 25 größten Dateien in Unroller durchwischen.",
        ],
        "sections": [
            {
                "h2": "Vier Wege zu großen Fotos und Videos",
                "table": {
                    "caption": "Was jeder Weg kann und wo er aufhört",
                    "head": ["Weg", "Geht für", "Ergebnis", "Grenzen"],
                    "rows": [
                        ["1. Kurzbefehle", "Fotos und Videos", "Ein Album, sortiert nach Dateigröße", "Einmal einrichten; zeigt die Größe nicht an"],
                        ["2. Album Videos", "Nur Videos", "Alle Videos mit ihrer Länge", "Die Länge ist nur ein Hinweis auf die Größe"],
                        ["3. Infos", "Ein Foto oder Video", "Die genaue Dateigröße", "Immer nur eine Datei"],
                        ["4. Unroller", "Fotos und Videos", "Deine 25 größten Dateien zum Durchwischen", "Zusätzliche App; nach 15 kostenlosen Löschungen braucht Löschen Pro"],
                    ],
                },
            },
            {
                "h2": "1. Fotos und Videos mit Kurzbefehlen nach Größe sortieren",
                "paras": [
                    "Die App Kurzbefehle stammt von Apple. Der Trick: Du gibst deine Fotos an die Aktion „Dateien filtern“ weiter, denn „Fotos suchen“ kennt keine Dateigröße. Wir haben die Schritte unter iOS 27 auf Deutsch getestet; in anderen Versionen können die Namen leicht abweichen.",
                ],
                "steps": [
                    "Öffne Kurzbefehle und tippe auf +. Wenn du einen Kurzbefehl beschreiben sollst, tippe oben auf Bearbeiten.",
                    "Suche nach „Fotos suchen“ und füge die Aktion hinzu. Lass die Einstellungen, wie sie sind.",
                    "Suche nach „Dateien filtern“ und füge die Aktion darunter hinzu. Sie übernimmt die Fotos automatisch und heißt danach „Fotos filtern“.",
                    "Stell dort „Sortieren nach“ auf Dateigröße und „Reihenfolge“ auf Größte zuerst. Schalte „Beschränken“ ein und wähle die Anzahl, zum Beispiel 25.",
                    "Suche nach „Fotoalbum erstellen“, füge die Aktion hinzu und gib einen Albumnamen ein, etwa „Größte Dateien“.",
                    "Tippe auf die Wiedergabetaste und erlaube den Zugriff auf deine Fotos, falls iOS danach fragt. Danach findest du das Album in der Fotos-App.",
                ],
                "figure": ("de-shortcut-largest-files.jpg", "Kurzbefehl auf dem iPhone: Fotos suchen, dann nach Dateigröße filtern mit Größte zuerst, dann Fotoalbum erstellen", "Der fertige Kurzbefehl: Fotos suchen, nach Dateigröße filtern, Fotoalbum erstellen."),
                "after": [
                    "Nimm bei jedem Durchlauf einen neuen Albumnamen. In unserem Test hat der erste Durchlauf nur auf die Originale verwiesen. Ein zweiter mit demselben Namen hat echte Kopien in der Mediathek angelegt und damit mehr Speicher belegt.",
                    "Zum Aufräumen löschst du das Foto oder Video selbst. Wenn du es nur aus dem Album entfernst oder das Album löschst, bleibt die Datei in deiner Mediathek.",
                ],
            },
            {
                "h2": "2. Lange Videos im Album Videos finden",
                "paras": [
                    "Meistens sind es Videos, die den Speicher füllen. Eine Minute 4K-Video mit 60 Bildern pro Sekunde braucht im Format High Efficiency rund 400 MB, ein normales Foto nur wenige Megabyte. Tippe in der Fotos-App auf Sammlungen, scrolle zu Medienarten und öffne Videos.",
                    "Auf jedem Vorschaubild steht die Länge. Fang mit den langen Videos an, aber verlass dich nicht nur darauf: Ein kurzer 4K-Clip kann größer sein als ein langes Video in niedriger Auflösung.",
                ],
            },
            {
                "h2": "3. Dateigröße eines einzelnen Fotos anzeigen",
                "steps": [
                    "Öffne das Foto oder Video in der Fotos-App.",
                    "Wische nach oben oder tippe auf die Info-Taste (i).",
                    "Lies die Dateigröße neben der Auflösung und den Kameradaten ab.",
                ],
                "after": [
                    "So prüfst du eine verdächtige Datei am schnellsten. Praktisch ist das auch, um in deinem sortierten Album die genaue Größe nachzusehen.",
                ],
            },
            {
                "h2": "4. Die größten Dateien in Unroller durchwischen",
                "paras": [
                    "Unroller ist unsere eigene App, deshalb hier genau, was sie macht: Die Kategorie „Größte Dateien“ zeigt die 25 Fotos und Videos, die am meisten Platz brauchen, und du entscheidest über jede Datei einzeln. Wischen und die ersten 15 Löschungen sind kostenlos. Danach brauchst du zum Löschen Unroller Pro.",
                ],
                "steps": [
                    "Öffne Unroller und erlaube den Zugriff auf deine Fotos.",
                    "Tippe auf Kategorien und wähle Größte Dateien.",
                    "Wische nach links, was weg kann, und nach rechts, was bleibt. Der Zähler oben zeigt, wie viel Speicher du schon markiert hast.",
                    "Prüfe deine Auswahl und lösche sie. Die Dateien landen in „Zuletzt gelöscht“.",
                ],
                "figure": ("de-delete.jpg", "Unroller mit einem nach links gewischten Foto und einem Zähler für den markierten Speicher", "Der Zähler zeigt, wie viel Speicher du markiert hast, bevor etwas gelöscht wird."),
                "cta": True,
            },
            {
                "h2": "Nur iPhone-Videos nach Größe sortieren",
                "paras": [
                    "Nimm den Kurzbefehl aus Weg 1 und ändere eine Sache: Tippe in der Aktion „Fotos suchen“ auf „Filter hinzufügen“, ändere Album in Medienart und wähle Video. Gib dem Album einen neuen Namen, zum Beispiel „Größte Videos“, und starte den Kurzbefehl. Im Album liegen dann nur Videos, das größte zuerst.",
                ],
            },
            {
                "h2": "iCloud-Fotos nach Größe sortieren",
                "paras": [
                    "Wenn iCloud-Fotos eingeschaltet ist, zeigt die Fotos-App deine iCloud-Mediathek, und auch die lässt sich dort nicht nach Größe sortieren. Der Kurzbefehl ist auch hier einen Versuch wert. Getestet haben wir ihn mit Fotos, die auf dem iPhone gespeichert sind. Ist „iPhone-Speicher optimieren“ eingeschaltet, liegen viele Originale nur in iCloud. Prüfe dann ein paar Ergebnisse in den Infos, bevor du dich auf die Reihenfolge verlässt.",
                    "Denk daran: Was du aus iCloud-Fotos löschst, verschwindet auf allen deinen Geräten.",
                ],
            },
            {
                "h2": "Bevor du die großen Dateien löschst",
                "paras": [
                    "Kopiere lange Videos, die du vielleicht noch brauchst, vorher auf einen Computer oder eine externe Festplatte.",
                    "Gelöschte Dateien bleiben 30 Tage in „Zuletzt gelöscht“ und belegen so lange weiter Speicher. Öffne in der Fotos-App Sammlungen, scrolle zu Sonstige und leere „Zuletzt gelöscht“, dann ist der Platz sofort frei. Wenn du deine Fotos mit einer App aufräumen willst, ohne ein Abo abzuschließen, hilft dir der [Vergleich der Foto-Cleaner ohne Abo](/compare/foto-cleaner-ohne-abo/).",
                ],
            },
        ],
        "faq": [
            ("Kann man Fotos in der iPhone-Fotos-App nach Größe sortieren?",
             "Nein, eine Sortierung nach Dateigröße gibt es dort nicht. Du kannst die Größe einer einzelnen Datei in den Infos ansehen oder mit der App Kurzbefehle ein Album anlegen, in dem die größten Dateien zuerst kommen."),
            ("Wie finde ich große Dateien auf dem iPhone, die keine Fotos sind?",
             "Öffne Einstellungen > Allgemein > iPhone-Speicher. Dort siehst du, welche Apps am meisten Platz brauchen. Dokumente kannst du in der App Dateien innerhalb eines Ordners nach Größe sortieren."),
            ("Braucht das Album aus dem Kurzbefehl zusätzlichen Speicher?",
             "Beim ersten Durchlauf nicht: In unserem Test unter iOS 27 hat das Album nur auf die Originale verwiesen. Ein zweiter Durchlauf mit demselben Albumnamen hat Kopien angelegt. Nimm deshalb jedes Mal einen neuen Namen."),
            ("Wie werden meine iPhone-Videos in Zukunft kleiner?",
             "Wähle unter Einstellungen > Kamera > Formate die Option High Efficiency. Unter Einstellungen > Kamera > Video aufnehmen braucht 1080p mit 30 Bildern pro Sekunde deutlich weniger Platz als 4K mit 60."),
        ],
        "related": ["iphone-duplikate-loeschen", "foto-cleaner-ohne-abo"],
    },
    {
        "slug": "iphone-shashin-youryou-jun",
        "lang": "ja",
        "group": "sort-by-size",
        "title": "iPhoneの写真・動画を容量の大きい順に並べ替える4つの方法",
        "description": "iPhoneの「写真」アプリにはサイズ順の並べ替えがありません。Apple純正の「ショートカット」で容量の大きい順のアルバムを作る手順と、1枚ごとの容量の確認方法を紹介します。",
        "h1": "iPhoneの写真・動画を容量の大きい順（サイズ順）に並べ替える方法",
        "card": "「写真」アプリにはサイズ順の並べ替えがありません。容量の大きい写真や動画を見つける4つの方法を紹介します。",
        "published": "2026-12-30",
        "intro": [
            "iPhoneの「写真」アプリでは、写真や動画をファイルサイズ順に並べ替えることはできません。ただし、Apple純正の無料アプリ「ショートカット」を使えば、3つのアクションを組み合わせるだけで、容量の大きい順に並んだアルバムを作れます。ほかにも、「ビデオ」アルバムで長い動画を探す、情報画面で1枚ずつ容量を確認する、Unrollerで容量の大きい25件をスワイプして整理する、という方法があります。",
        ],
        "sections": [
            {
                "h2": "容量の大きい写真・動画を見つける4つの方法",
                "table": {
                    "caption": "それぞれの方法でできることと注意点",
                    "head": ["方法", "対象", "できること", "注意点"],
                    "rows": [
                        ["1. ショートカット", "写真と動画", "サイズ順のアルバムを作成", "最初に設定が必要。容量の数字は表示されない"],
                        ["2. 「ビデオ」アルバム", "動画のみ", "動画の長さを一覧で確認", "長さは容量の目安にしかならない"],
                        ["3. 情報画面", "写真や動画1件", "正確なファイルサイズを確認", "1件ずつしか見られない"],
                        ["4. Unroller", "写真と動画", "容量の大きい25件をスワイプで整理", "アプリの追加が必要。無料の削除は15件まで、以降はPro"],
                    ],
                },
            },
            {
                "h2": "1. ショートカットで写真を容量の大きい順に並べ替える",
                "paras": [
                    "「写真を検索」アクションの並び順序にはファイルサイズがないため、写真を「ファイルにフィルタを適用」アクションに渡すのがポイントです。以下の手順は日本語のiOS 27で確認しました。ほかのバージョンでは表示が少し異なる場合があります。",
                ],
                "steps": [
                    "「ショートカット」アプリを開き、「＋」をタップします。ショートカットの説明を入力する画面が出たら、右上の「編集」をタップします。",
                    "「写真を検索」を検索して追加します。設定はそのままで構いません。",
                    "「ファイルにフィルタを適用」を検索して追加します。直前の写真が自動的に入力され、表示が「写真にフィルタを適用」に変わります。",
                    "追加したアクションの「並び順序」を「ファイルサイズ」、「順序」を「大きい順」にします。「制限」をオンにして、取得する件数（例：25）を選びます。",
                    "「写真アルバムを作成」を検索して追加し、アルバム名（例：容量の大きい順）を入力します。",
                    "再生ボタンをタップします。写真へのアクセスを求められたら許可してください。完了したら「写真」アプリで新しいアルバムを開きます。",
                ],
                "figure": ("ja-shortcut-largest-files.jpg", "iPhoneの「ショートカット」アプリの画面。写真を検索し、ファイルサイズの大きい順にフィルタを適用して、写真アルバムを作成する", "完成したショートカット。写真を検索し、ファイルサイズの大きい順に並べて、アルバムを作成します。"),
                "after": [
                    "もう一度実行するときは、必ず新しいアルバム名に変えてください。テストでは、1回目は元の写真がアルバムに追加されただけでしたが、同じ名前で2回目を実行すると写真のコピーが作られ、その分ストレージを使いました。",
                    "容量を空けるには、写真や動画そのものを削除します。アルバムから外したり、アルバムを削除したりしても、ファイルはライブラリに残ります。",
                ],
            },
            {
                "h2": "2. 「ビデオ」アルバムで長い動画を探す",
                "paras": [
                    "ストレージを圧迫しているのは、たいてい動画です。4K・60fpsの動画は「高効率」でも1分で約400MBになりますが、写真は1枚数MB程度です。「写真」アプリで「コレクション」をタップし、「メディアタイプ」までスクロールして「ビデオ」を開きます。",
                    "サムネイルに動画の長さが表示されるので、長いものから確認しましょう。ただし、短い4K動画のほうが、画質の低い長い動画より大きいこともあります。",
                ],
            },
            {
                "h2": "3. 写真1枚の容量（ファイルサイズ）を確認する",
                "steps": [
                    "「写真」アプリで写真または動画を開きます。",
                    "上にスワイプするか、情報ボタン（i）をタップします。",
                    "解像度やカメラの情報と一緒に表示されるファイルサイズを確認します。",
                ],
                "after": [
                    "気になる1枚をすぐに調べたいときに便利です。ショートカットで作ったアルバムの写真も、この方法で正確な容量を確認できます。",
                ],
            },
            {
                "h2": "4. Unrollerで容量の大きい写真・動画をスワイプして整理する",
                "paras": [
                    "Unrollerは私たちが開発しているアプリです。カテゴリーの中に、容量の大きい写真と動画を25件まとめて表示する項目があり、1件ずつ残すか消すかを決められます。スワイプでの整理と最初の15件の削除は無料です。それ以降の削除にはUnroller Proが必要です。",
                ],
                "steps": [
                    "Unrollerを開き、写真へのアクセスを許可します。",
                    "カテゴリーから、容量の大きいファイルの項目を選びます。",
                    "不要なものは左へ、残すものは右へスワイプします。画面上部に、削除対象に選んだ容量が表示されます。",
                    "選んだ内容を確認して削除します。削除したファイルは「最近削除した項目」に移動します。",
                ],
                "cta": True,
            },
            {
                "h2": "iPhoneの動画だけを容量順に並べ替える",
                "paras": [
                    "方法1のショートカットを1か所だけ変更します。「写真を検索」アクションで「フィルタを追加」をタップし、「アルバム」を「メディアタイプ」に変えて、「ビデオ」を選びます。アルバム名も「容量の大きい動画」のように新しくして実行すると、動画だけが大きい順に並びます。",
                ],
            },
            {
                "h2": "iCloud写真をサイズ順に並べ替えられる？",
                "paras": [
                    "iCloud写真をオンにしている場合も、「写真」アプリにサイズ順の並べ替えはありません。ショートカットを試すことはできますが、私たちが確認したのはiPhone本体に保存された写真です。「iPhoneのストレージを最適化」がオンだと、オリジナルがiCloudにしかない写真が多くなります。並び順を信用する前に、いくつかの写真の容量を情報画面で確かめてください。",
                    "iCloud写真で削除した写真や動画は、同じApple Accountを使うすべてのデバイスから削除されます。",
                ],
            },
            {
                "h2": "大きいファイルを削除する前に",
                "paras": [
                    "あとで必要になりそうな長い動画は、先にパソコンや外付けドライブにコピーしておきましょう。",
                    "削除した写真や動画は「最近削除した項目」に30日間残り、その間もストレージを使います。すぐに容量を空けたいときは、「写真」アプリの「コレクション」から「ユーティリティ」までスクロールし、「最近削除した項目」を空にしてください。",
                ],
            },
        ],
        "faq": [
            ("iPhoneの「写真」アプリで写真をサイズ順に並べ替えられますか？",
             "いいえ、ファイルサイズ順の並べ替えはありません。1件ずつなら情報画面で容量を確認できます。まとめて並べたい場合は、「ショートカット」アプリで容量の大きい順のアルバムを作成します。"),
            ("写真以外の大きいファイルはどうやって探せますか？",
             "「設定」>「一般」>「iPhoneストレージ」を開くと、容量を多く使っているアプリがわかります。書類は「ファイル」アプリで、フォルダ内をサイズ順に並べ替えられます。"),
            ("ショートカットで作ったアルバムはストレージを使いますか？",
             "iOS 27でのテストでは、1回目の実行で写真のコピーは作られませんでした。同じアルバム名でもう一度実行するとコピーが作られたので、毎回新しい名前を付けてください。"),
            ("これから撮る動画の容量を小さくするには？",
             "「設定」>「カメラ」>「フォーマット」で「高効率」を選びます。「設定」>「カメラ」>「ビデオ撮影」で1080p・30fpsにすると、4K・60fpsよりずっと小さくなります。"),
        ],
        "related": ["iphone-shashin-choufuku-sakujo"],
    },
    {
        "slug": "iphone-duplikate-loeschen",
        "lang": "de",
        "group": "duplicates",
        "footer_label": "Duplikate löschen",
        "title": "iPhone-Duplikate löschen: doppelte Fotos finden",
        "description": "So findest und löschst du doppelte Fotos auf dem iPhone kostenlos in der Fotos-App. Plus: was hilft, wenn „Duplikate“ nicht angezeigt wird.",
        "h1": "iPhone-Duplikate löschen: doppelte Fotos finden und zusammenführen",
        "card": "Doppelte Fotos kostenlos in der Fotos-App zusammenführen, und was du tust, wenn „Duplikate“ nicht angezeigt wird.",
        "published": "2026-12-30",
        "intro": [
            "Ab iOS 16 findet die Fotos-App doppelte Fotos und Videos von selbst. Tippe auf Sammlungen, scrolle zu Sonstige und öffne Duplikate. Dort führst du einzelne Paare oder alle Duplikate auf einmal zusammen. Eine Version bleibt in deiner Mediathek, die übrigen landen in „Zuletzt gelöscht“. Eine zusätzliche App brauchst du dafür nicht. Ähnliche Fotos, etwa fünf Aufnahmen vom selben Moment, erkennt die Funktion nicht als Duplikate.",
        ],
        "sections": [
            {
                "h2": "Doppelte Fotos in der Fotos-App löschen",
                "paras": [
                    "Die Bezeichnungen entsprechen iOS 27. In älteren Versionen findest du Duplikate unter Alben, und „Sonstige“ kann dort anders heißen.",
                ],
                "steps": [
                    "Öffne die Fotos-App und tippe auf Sammlungen.",
                    "Scrolle zu Sonstige und tippe auf Duplikate.",
                    "Tippe neben einem Paar auf Zusammenführen und bestätige.",
                    "Für alle auf einmal: Tippe auf Auswählen, dann auf Alle auswählen und auf Zusammenführen.",
                    "Öffne unter Sonstige „Zuletzt gelöscht“ und lösche die Kopien endgültig, wenn du den Speicher sofort brauchst.",
                ],
                "after": [
                    "Ohne den letzten Schritt bleiben die Kopien noch 30 Tage in „Zuletzt gelöscht“ und belegen so lange weiter Speicher.",
                ],
            },
            {
                "h2": "Duplikate löschen oder zusammenführen?",
                "paras": [
                    "Zusammenführen ist meistens besser. Die Fotos-App behält die höchste Bildqualität und übernimmt wichtige Daten aus den anderen Kopien. Löschst du eine Kopie von Hand, musst du selbst darauf achten, dass du die bessere behältst.",
                    "Mit iCloud-Fotos gilt das Ergebnis auf allen deinen Geräten. Mach vorher ein Backup, wenn du Hunderte Duplikate auf einmal zusammenführst.",
                ],
            },
            {
                "h2": "„Duplikate“ wird nicht angezeigt: vier mögliche Gründe",
                "table": {
                    "caption": "Warum das Album fehlt oder leer ist",
                    "head": ["Grund", "Was du tun kannst"],
                    "rows": [
                        ["Es gibt keine Duplikate", "Nichts. Die Fotos-App zeigt das Album nur, wenn sie welche gefunden hat"],
                        ["Der Scan läuft noch", "iPhone sperren und am Strom lassen, am besten über Nacht"],
                        ["Du siehst nur eine Mediathek", "Bei einer geteilten iCloud-Mediathek die Ansicht auf Beide Mediatheken stellen"],
                        ["iOS ist älter als 16", "iOS aktualisieren, sofern dein iPhone das unterstützt"],
                    ],
                },
                "after": [
                    "Nach einem großen Import oder einem iOS-Update kann der Scan eine Weile dauern. Er läuft weiter, wenn das iPhone gesperrt und am Strom angeschlossen ist. Einen Knopf, der ihn sofort startet, gibt es nicht.",
                ],
            },
            {
                "h2": "Warum das iPhone manche Duplikate nicht erkennt",
                "paras": [
                    "Die Fotos-App sucht nach exakten Kopien und nach Fotos, die gleich aussehen, sich aber in Auflösung, Dateiformat oder Kleinigkeiten unterscheiden. Zwei Aufnahmen, die du kurz nacheinander gemacht hast, sind für sie zwei verschiedene Bilder.",
                    "Auch doppelte Serienfotos unterstützt die Funktion nicht. Eine Serie räumst du so auf: Öffne Sammlungen > Medienarten > Serien, wähle in der Serie die besten Bilder aus und behalte nur diese Favoriten.",
                ],
            },
            {
                "h2": "Ähnliche Fotos finden und löschen",
                "paras": [
                    "Oft sind nicht exakte Kopien das Problem, sondern acht Versuche für ein gutes Gruppenfoto. Dafür haben wir in unsere eigene App Unroller zwei Werkzeuge eingebaut: „Duplikate entfernen“ sucht gleiche Fotos, „Ähnliche Fotos“ gruppiert Aufnahmen, die kurz nacheinander entstanden sind und das Gleiche zeigen.",
                ],
                "steps": [
                    "Öffne Unroller, erlaube den Zugriff auf deine Fotos und tippe auf Werkzeuge.",
                    "Öffne Ähnliche Fotos und warte, bis die Suche fertig ist.",
                    "Sieh dir jede Gruppe an. Unroller schlägt ein Foto zum Behalten vor, du kannst ein anderes wählen.",
                    "Lösche die übrigen. Sie landen in „Zuletzt gelöscht“ und lassen sich dort 30 Tage lang wiederherstellen.",
                ],
                "after": [
                    "Beide Werkzeuge prüfen Fotos, keine Videos. Die Suche ist kostenlos, ebenso die ersten 15 Löschungen in der App. Danach brauchst du zum Löschen Unroller Pro. Für exakte Kopien reicht die kostenlose Funktion der Fotos-App.",
                ],
                "cta": True,
            },
            {
                "h2": "Der Speicher ist danach immer noch voll?",
                "paras": [
                    "Duplikate sind oft kleiner, als man denkt: Ein langes Video kann mehr Platz belegen als Hunderte doppelte Fotos. Als Nächstes lohnt es sich deshalb, [deine Fotos und Videos nach Größe zu sortieren](/guides/iphone-fotos-nach-groesse-sortieren/) und mit den größten Dateien anzufangen.",
                ],
            },
        ],
        "faq": [
            ("Kann ich doppelte Fotos auf dem iPhone kostenlos löschen?",
             "Ja. Ab iOS 16 ist die Funktion in der Fotos-App eingebaut: Sammlungen > Sonstige > Duplikate. Dort kannst du alle gefundenen Duplikate auswählen und in einem Schritt zusammenführen."),
            ("Löscht das iPhone Duplikate automatisch?",
             "Nein. Die Fotos-App sucht automatisch nach Duplikaten, zusammenführen musst du sie selbst."),
            ("Was passiert, wenn ich Duplikate zusammenführe?",
             "Eine Version mit der höchsten Qualität und den wichtigen Daten bleibt in der Mediathek. Die anderen kommen in „Zuletzt gelöscht“, wo du sie 30 Tage lang wiederherstellen kannst."),
            ("Wie lösche ich doppelte Kontakte auf dem iPhone?",
             "Öffne die App Kontakte. Wenn dein iPhone Duplikate gefunden hat, steht unter „Meine Karte“ der Hinweis „Duplikate anzeigen“. Tippe darauf und führe die Kontakte einzeln oder alle zusammen."),
        ],
        "related": ["iphone-fotos-nach-groesse-sortieren", "foto-cleaner-ohne-abo"],
    },
    {
        "slug": "iphone-shashin-choufuku-sakujo",
        "lang": "ja",
        "group": "duplicates",
        "title": "iPhoneの重複写真を削除する方法｜「重複項目」がないときの対処法も",
        "description": "iPhoneで重複した写真を無料でまとめて削除（結合）する手順を解説。「重複項目」が出てこない原因と対処法、似た写真の整理方法も紹介します。",
        "h1": "iPhoneの重複した写真を削除する方法と、「重複項目」が出てこないときの対処法",
        "card": "重複した写真を「写真」アプリで無料でまとめて結合する手順と、「重複項目」が表示されない原因を紹介します。",
        "published": "2026-12-30",
        "intro": [
            "iOS 16以降のiPhoneでは、「写真」アプリが重複した写真やビデオを自動で見つけます。「コレクション」をタップし、「ユーティリティ」までスクロールして「重複項目」を開くと、1組ずつ、またはまとめて結合できます。結合すると1枚がライブラリに残り、ほかは「最近削除した項目」に移動します。追加のアプリは必要ありません。ただし、同じ場面を何枚も撮ったような「似た写真」は重複項目として扱われません。",
        ],
        "sections": [
            {
                "h2": "「写真」アプリで重複した写真を一括で削除する手順",
                "paras": [
                    "表示名はiOS 27のものです。以前のバージョンでは「アルバム」の中に「重複項目」があります。",
                ],
                "steps": [
                    "「写真」アプリを開き、「コレクション」をタップします。",
                    "「ユーティリティ」までスクロールし、「重複項目」をタップします。",
                    "1組だけ整理する場合は、横にある「結合」をタップして確定します。",
                    "一括で整理する場合は、「選択」、「すべてを選択」、「結合」の順にタップします。",
                    "すぐに空き容量を増やしたいときは、「ユーティリティ」の「最近削除した項目」を開き、不要な写真を完全に削除します。",
                ],
                "after": [
                    "最後の手順を行わない場合、結合で不要になった写真は30日間「最近削除した項目」に残り、その間もストレージを使います。",
                ],
            },
            {
                "h2": "重複項目の「結合」とは？写真はどうなる？",
                "paras": [
                    "「結合」は、重複した写真を1枚にまとめる機能です。2枚の写真を横や縦に並べて1枚の画像にする加工とは違います。最も高い画質と関連するデータを組み合わせた1枚が残り、ほかの写真は「最近削除した項目」に移動します。",
                    "手動で片方を削除すると、画質の良いほうを自分で見分ける必要があるため、通常は結合がおすすめです。iCloud写真を使っている場合は、結果がすべてのデバイスに反映されます。大量に結合する前には、バックアップを取っておくと安心です。",
                ],
            },
            {
                "h2": "「重複項目」がない・出てこない4つの原因",
                "table": {
                    "caption": "「重複項目」が表示されない原因と対処法",
                    "head": ["原因", "対処法"],
                    "rows": [
                        ["重複した写真がない", "対処は不要。見つかったときだけ表示される"],
                        ["スキャンが終わっていない", "iPhoneをロックし、電源につないでおく（一晩が目安）"],
                        ["片方のライブラリだけを表示している", "iCloud共有写真ライブラリを使っている場合は、表示を「両方のライブラリ」に変更する"],
                        ["iOS 15以前を使っている", "対応機種ならiOSをアップデートする"],
                    ],
                },
                "after": [
                    "写真を大量に読み込んだ後やiOSをアップデートした後は、スキャンに時間がかかることがあります。スキャンは、iPhoneがロックされていて電源に接続されているときに継続されます。手動ですぐに開始するボタンはありません。",
                ],
            },
            {
                "h2": "同じような写真なのに重複と認識されない理由",
                "paras": [
                    "「重複項目」の対象になるのは、完全に同じコピーと、見た目は同じで解像度やファイル形式などがわずかに違う写真です。続けて撮った2枚は、ほとんど同じに見えても別の写真として扱われます。",
                    "バースト写真の重複にも対応していません。バーストは「コレクション」>「メディアタイプ」>「バースト」から開き、良い写真だけを選んで、お気に入りのみを残すと整理できます。",
                ],
            },
            {
                "h2": "似た写真を探してまとめて整理する",
                "paras": [
                    "写真が増える原因は、完全なコピーよりも、同じ場面を何枚も撮った写真であることがよくあります。私たちが開発しているアプリUnrollerには、同じ写真を探す「重複を削除」と、短い間隔で撮った似た写真をグループにまとめる「似ている写真」の2つのツールがあります。",
                ],
                "steps": [
                    "Unrollerを開いて写真へのアクセスを許可し、「ツール」をタップします。",
                    "「似ている写真」を開き、分析が終わるまで待ちます。",
                    "グループごとに写真を見比べます。残す候補が1枚提案されますが、別の写真に変更できます。",
                    "残りの写真を削除します。削除した写真は「最近削除した項目」に移動し、30日間は復元できます。",
                ],
                "after": [
                    "どちらのツールも対象は写真のみで、動画には対応していません。検索と最初の15件の削除は無料です。それ以降の削除にはUnroller Proが必要です。完全に同じ写真を消すだけなら、無料の「写真」アプリで十分です。",
                ],
                "cta": True,
            },
            {
                "h2": "重複を削除しても容量が空かないときは",
                "paras": [
                    "まず「最近削除した項目」を空にしたか確認してください。それでも足りない場合は、動画が原因かもしれません。長い動画1本が、重複写真数百枚より大きいこともあります。次は[写真と動画を容量の大きい順に並べ替えて](/guides/iphone-shashin-youryou-jun/)、大きいものから整理しましょう。",
                ],
            },
        ],
        "faq": [
            ("iPhoneの重複写真は無料で一括削除できますか？",
             "はい。iOS 16以降なら、「写真」アプリの「コレクション」>「ユーティリティ」>「重複項目」で、見つかった重複をすべて選択して一度に結合できます。"),
            ("重複した写真は自動で削除されますか？",
             "いいえ。重複の検出は自動ですが、結合は自分で行う必要があります。"),
            ("重複項目を結合した後、元に戻せますか？",
             "結合で取り除かれた写真は「最近削除した項目」に移動し、30日間は復元できます。完全に削除した後は、この方法では戻せません。"),
            ("連絡先の重複も結合できますか？",
             "はい。「連絡先」アプリで重複が見つかると、自分のカードの下に「重複項目を表示」と表示されます。タップして内容を確認し、結合してください。"),
        ],
        "related": ["iphone-shashin-youryou-jun"],
    },
]
