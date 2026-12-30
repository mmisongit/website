"""Guides in other languages for unroller.app/guides/. build.py renders them next to the English ones.

Add a language only where the search volume supports it, and write from local keyword research instead of
translating. Pages with the same "group" are linked to each other with hreflang. System labels (action and menu
names) are the ones iOS 27 shows in that language.

Size guide, monthly searches (Google Ads, December 2026): Germany about 110 for photos and 90 for videos; Japan
about 210, 170 and 110 for the main phrasings. Spanish and French had 10 or fewer, so they have no page.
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
        "related": ["foto-cleaner-ohne-abo"],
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
        "related": [],
    },
]
