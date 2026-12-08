# Graph API: Instagram Content Publishing (Aussagen mit Beleg)

## Vorbemerkung

Stand 01.12.2026. Die offizielle Seite U1 wurde am 01.12.2026 mit einem Abrufwerkzeug gelesen, nicht in einem Browser. Das Werkzeug gibt den Seitentext über ein Sprachmodell zurück. Deshalb gilt eine Zeile nur dann als verifiziert, wenn derselbe wörtliche Satz in mindestens zwei getrennten Abrufen gleich zurückkam. Sätze, die nur einmal kamen oder sich zwischen den Abrufen unterschieden, bleiben nicht verifiziert mit leerer Quelle, leerem Zugriff und leerem Zitat.

Die Zitate sind englisch und wörtlich übernommen. Bindestriche innerhalb eines englischen Zitats gehören zum Originaltext und sind keine Satzzeichen dieser Datei.

Es gab keine Testläufe gegen die API. Es wurde nichts veröffentlicht, kein Konto verbunden und kein Token benutzt. Ein Browser stand nicht zur Verfügung, deshalb wurden G7 und G11 bis G15 nicht im Browser Wort für Wort geprüft. Ihre Themen sind aus dem Wortlaut der Aufgabe abgeleitet.

Nummerierung: G1 Foto, G2 Reels, G3 Karussell, G4 Foto Parameter, G5 Kontoart, G6 Veröffentlichungslimit pro 24 Stunden, G7 Berechtigungen, G8 Stories, G11 Statusabfrage des Containers, G12 Rate Limit, G13 Hashtags, G14 Markierungen, G15 Thema offen, G16 media_publish. E1 bis E3 sind Ergänzungen zu Kontoart und Stories. G9, G10 und der Widerspruch 100 gegen 50 gehören zur Aufgabe `graph-api-v3-limits`.

## Quellen

| Nr | Quelle |
|---|---|
| U1 | https://developers.facebook.com/docs/instagram-platform/content-publishing |
| U1m | |
| U2m | |
| U2 | |
| U3 | |

U1m und U2m sind leer, weil keine weitere offizielle Meta Seite gelesen wurde. U2 (Referenz IG User media) und U3 (Referenz media_publish) sind leer, weil keine der beiden Seiten geöffnet wurde.

## Hinweise G4 und G16

G4: offen, der Beleg fehlt noch. Der Satz zum Parameter image_url kam nur in einem Abruf zurück und wurde in einem zweiten Abruf nicht gefunden.

G16: offen, der Beleg fehlt noch. Die Referenz media_publish wurde nicht geöffnet.

## Aussagen

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| G1 | Foto: Einzelbilder lassen sich veröffentlichen, als Bildformat nur JPEG | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „JPEG is the only image format supported.“ | verifiziert |
| G2 | Reels: Einzelbilder, Videos und Reels lassen sich als einzelne Beiträge veröffentlichen | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „This guide shows you how to publish single images, videos, reels (single media posts)“ | verifiziert |
| G3 | Karussell: höchstens 20 Bilder, Videos oder beides gemischt | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „Carousels are limited to 20 images, videos, or a mix of the two.“ | verifiziert |
| G4 | Foto Parameter: wie ein Einzelbild als Container angelegt wird, Parameter und Wert sind nicht verifiziert | | | | nicht verifiziert |
| G5 | Kontoart: ein professionelles Instagram Konto, verbunden mit einer Seite | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „An Instagram professional account connected to a Page that requires Page Publishing Authorization“ | verifiziert |
| G6 | Veröffentlichungslimit pro 24 Stunden: 100 über die API veröffentlichte Beiträge in einem gleitenden Zeitraum | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „Instagram accounts are limited to 100 API-published posts within a 24-hour moving period.“ | verifiziert |
| G7 | Berechtigungen: benötigte Berechtigungen sind nicht verifiziert | | | | nicht verifiziert |
| G8 | Stories: ein Video Container kann den Wert STORIES tragen | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „If the container will be for a video, set to `VIDEO`, `REELS`, or `STORIES`.“ | verifiziert |
| G11 | Statusabfrage des Containers: Ablauf ist nicht verifiziert | | | | nicht verifiziert |
| G12 | Rate Limit: Satz mit der Zahl ist nicht verifiziert | | | | nicht verifiziert |
| G13 | Hashtags: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G14 | Markierungen: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G15 | Thema offen: Aussage ist nicht verifiziert | | | | nicht verifiziert |
| G16 | media_publish: Endpunkt, der einen Container veröffentlicht, ist nicht verifiziert | | | | nicht verifiziert |

## Ergänzungen

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| E1 | Stories nachträglich erkennen: über das Feld media_product_type | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „To determine if a published image/video is a story, request its `media_product_type` field instead.“ | verifiziert |
| E2 | Kontoart Business oder Creator: ob beide Arten ausdrücklich genannt werden, ist nicht verifiziert | | | | nicht verifiziert |
| E3 | Stories als Einzelbild: ob ein Bild als Story veröffentlicht werden kann, ist nicht verifiziert | | | | nicht verifiziert |

Zu E3: Ein Abruf lieferte den Satz, nach dem ein Reel mit dem Wert STORIES angelegt wird. Das passt nicht zum übrigen Text der Seite und wird deshalb nicht verwendet.

## Planen und Grenzen

Stand 01.12.2026.

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| P1 | Planen über einen eigenen API Parameter ist möglich | | | | nicht verifiziert |
| P2 | Die Seite rechnet mit Apps, die ihren Nutzern Planen anbieten | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „especially if your app allows app users to schedule posts to be published in the future“ | verifiziert |
| L100 | Grenze 100 Beiträge pro 24 Stunden | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „Instagram accounts are limited to 100 API-published posts within a 24-hour moving period.“ | verifiziert |
| L50 | Grenze 50 Beiträge pro 24 Stunden | | | | nicht verifiziert |

Einschätzung zu P1 und P2: Die Seite erwähnt Planen nur im Zusammenhang mit dem Limit. Daraus folgt, dass eine App selbst den Zeitpunkt halten und dann veröffentlichen muss. Ein eigener Planungsparameter der API ist damit nicht belegt. Für Gwen heißt das: Entwürfe vorbereiten, Gwen gibt frei und veröffentlicht.

## Offener Punkt

Verweis: Auf U1 wurde nur die Grenze 100 pro 24 Stunden wörtlich gefunden (G6, L100). Die Zahl 50 (L50) kam in keinem Abruf vor. Ob 50 an anderer Stelle gilt, klärt die Aufgabe `graph-api-v3-limits` zusammen mit G9 und G10. Hier gibt es dazu keine Entscheidung.
