# Connectors: Planen und Veröffentlichen von Instagram Beiträgen

**Stand:** 01.12.2026. Diese Datei führt die drei Teildateien unter MARKETING/research/_parts/ zusammen (metricool.md, business_suite.md, graph_api.md). Aussagen, Quellen und Markierungen sind unverändert übernommen. Nichts wird live geplant oder veröffentlicht ohne beantwortete Freigabekarte, Entwürfe gehen erst an Gwen.

## Kurzfazit zur Kontoart

Für die automatische Veröffentlichung mit Metricool muss das Instagram Konto ein professionelles Konto sein und als Business oder Creator Konto verbunden werden (S1, S3; siehe Abschnitt Metricool, Nötige Instagram Kontoart). Die Graph API verlangt laut G5 ein professionelles Instagram Konto, das mit einer Seite verbunden ist (siehe Abschnitt Graph API, Aussagen). G5 ist in der Teildatei als verifiziert markiert, der zweite gleichlautende Abruf, den die Vorbemerkung im Abschnitt Graph API für diese Markierung verlangt, ist dort aber nicht einzeln dokumentiert. Die Markierung bleibt unverändert, Gwen entscheidet darüber. Welche Kontoart die Meta Business Suite zum Planen braucht, ist nicht verifiziert (B5; siehe Abschnitt Meta Business Suite). Meine Einschätzung ohne eigene Quelle: Ein öffentliches Business oder Creator Konto deckt die beiden belegten Wege ab, ob die Graph API beide Arten ausdrücklich nennt, ist offen (E2).

## Metricool

Zugriffsdatum aller Quellen: 30.11.2026.

### Hinweis zur Methode

Die Seiten wurden mit dem Abruf Werkzeug geladen. Die Zitate sind die wörtlichen Auszüge, die dieses Werkzeug geliefert hat. Ich habe sie nicht Zeichen für Zeichen gegen die Live Seite im Browser geprüft. Eine Prüfung im Browser steht noch aus. Es wurden keine Testläufe in Metricool gemacht, kein Konto verbunden und nichts geplant. Alles hier stammt aus dem Lesen der Seiten.

Quellen:

- S1: https://help.metricool.com/schedule-and-post-on-instagram-6b6q5 (Hilfecenter, Instagram planen; Zugriff 30.11.2026)
- S2: https://help.metricool.com/scheduling-and-posting-options-by-social-network-cwmb3 (Hilfecenter, Optionen je Netzwerk; Zugriff 30.11.2026)
- S3: https://metricool.com/schedule-instagram-carousel/ (Blog von Metricool, Karussell; Zugriff 30.11.2026)
- S4: https://metricool.com/pricing/ (Preisseite, nur der erste Teil der Seite gelesen; Zugriff 30.11.2026)

### Formate

| Format | Planbar | Zitat | Quelle |
|---|---|---|---|
| Foto, Video, Karussell als Beitrag | ja | "can include an image, video, or carousel (up to 20 images or videos)" | S1 |
| Reels | ja | "you can schedule and auto-publish Instagram posts, Reels, Trial Reels, and Stories" | S1 |
| Reels Länge | bis 15 Minuten | "Vertical videos, up to 15 minutes, with the option to also appear in the feed." | S1 |
| Stories | ja, mit Einschränkung (siehe unten) | "Vertical ephemeral content that disappears after 24 hours." | S1 |
| Trial Reels | ja | "you can schedule and auto-publish Instagram posts, Reels, Trial Reels, and Stories" | S1 |

Zu Stories: Die Zeile oben und die Einschränkungen unter Automatisch oder Erinnerung sind bewusst in einer Zeile zusammengeführt. Stories lassen sich laut S1 planen und automatisch veröffentlichen, solange sie keine Links, Erwähnungen oder Sticker enthalten.

### Automatisch oder Erinnerung

| Aussage | Zitat | Quelle |
|---|---|---|
| Automatische Veröffentlichung ist möglich | "you can schedule and auto-publish Instagram posts, Reels, Trial Reels, and Stories" | S1 |
| Wenn Voraussetzungen fehlen, kommt eine Benachrichtigung statt Veröffentlichung | "Posts that don't meet the auto-publishing requirements are published manually via notification instead." | S1 |
| Inhalte mit Funktionen, die die Instagram Schnittstelle nicht kann, laufen über Benachrichtigung | "Content that needs features the Instagram API doesn't support... is published manually via notification." | S1 |
| Stories mit Links, Erwähnungen oder Stickern sind ein Fall für manuelle Veröffentlichung | "Stories that include links, mentions, or stickers" | S1 |
| Reels mit Audio außerhalb der Metricool Bibliothek oder mit interaktiven Stickern sind ein Fall für manuelle Veröffentlichung | "Reels with audio not available in Metricool's library or with interactive stickers" | S1 |

Der Satzanfang vor den beiden letzten Zitaten (Überschrift der Liste) wurde vom Abruf Werkzeug nicht mitgeliefert. Dass diese Fälle die Liste der manuellen Fälle sind, ist deshalb meine Lesart aus dem Zusammenhang. Wortlaut der Überschrift: nicht verifiziert, Quelle leer.

### Nötige Instagram Kontoart

| Aussage | Zitat | Quelle |
|---|---|---|
| Professionelles Konto nötig | "as long as it is a professional business or creator account" | S1 |
| Verbindung als Business oder Creator Konto für automatische Veröffentlichung | "Note: your Instagram account needs to be connected as a Business or Creator account for auto-publishing to work." | S3 |
| Instagram selbst erlaubt seit März 2026 das Planen in der App für jedes öffentliche Konto, das ersetzt die Anforderung bei Metricool aber nicht | "Since March 2026, Instagram lets any public account (personal or professional) schedule posts directly in the app." | S3 |
| Private Konten | "Keep in mind, though, that private accounts still can’t schedule and need to switch to public first." | S3 |
| Persönliches Konto bei Metricool | nicht verifiziert | |

### Grenzen

| Grenze | Zitat | Quelle |
|---|---|---|
| Höchstens 50 Veröffentlichungen in 24 Stunden (Beiträge, Reels, Stories) | "Instagram's API allows a maximum of 50 posts (feed posts, Reels, and stories) every 24 hours." | S1 |
| Videos im Karussell höchstens 60 Sekunden | "Exceptionally, videos included in carousels should not exceed a duration of 60 seconds" | S1 |
| Zeichenlimit Beschreibung | "2,200" | S2 |
| Karussell laut Hilfecenter: bis 20 Elemente | "up to 20 images or videos" | S1 |
| Karussell laut Blog: bis 10 Elemente | "You can include up to 10 items total per carousel (images, videos, or a mix of both)" | S3 |
| Karussell Tabelle im Hilfecenter, Bild und Video getrennt | Bilder: "Up to 20", Videos: "Up to 10 (max. 15 min Reels)" | S2 |
| Planung höchstens 75 Tage im Voraus | "Up to 75 days in advance" | S3 |
| Höchstens 25 geplante Beiträge pro Tag und Konto | "Max 25 scheduled posts per day, per account" | S3 |
| Stories direkt in der Instagram App planen | "Stories still aren’t supported natively." | S3 |

### Widersprüche

1. Karussell: Hilfecenter S1 nennt bis zu 20 Elemente, der Blog S3 nennt 10 Elemente, die Tabelle S2 nennt Bilder bis 20 und Videos bis 10. Welche Zahl aktuell gilt, ist nicht geklärt. Für Gwens Planung: höchstens 10 Elemente pro Karussell einplanen, das passt zu allen drei Angaben.
2. Zum Stand der Zahlen bei Instagram direkt (20 Elemente in der App) siehe S3: "Instagram allows up to 20 items when posting directly through the app."
3. Veröffentlichungen in 24 Stunden: S1 nennt höchstens 50 (siehe Grenzen oben), die Graph API Seite nennt 100 (G6 und L100 im Abschnitt Graph API). Welche Zahl gilt, ist nicht geklärt, siehe Graph API, Offener Punkt.

### Grenzen nach Tarif

| Punkt | Zitat | Quelle |
|---|---|---|
| Free: 20 geplante Beiträge pro Monat | "Schedule up to 20 posts per month" | S4 |
| Free: eine Marke | "Manage 1 brand" | S4 |
| Starter: bis 10 Marken | "Manage up to 10 brands" | S4 |
| Advanced: bis 50 Marken | "Manage up to 50 brands" | S4 |
| Starter: Veröffentlichen ohne feste Grenze, mit Fair Use Regel | "Unlimited content publishing*" | S4 |
| Anzahl Instagram Konten je Tarif | nicht verifiziert | |
| Ob Reels, Karussell oder Stories je Tarif unterschiedlich planbar sind | nicht verifiziert | |
| Preise der Tarife | bewusst nicht erfasst, die Frage war nicht gestellt | |

Zur Zeile Free: Ob die 20 Beiträge pro Monat alle Netzwerke zusammen oder je Netzwerk zählen, steht in dem gelesenen Auszug nicht. Nicht verifiziert.

### Folgerung für Gwen (Einschätzung, keine Quelle)

Fotos, Reels und Karussells lassen sich laut S1 automatisch planen, wenn das Konto ein Business oder Creator Konto ist. Stories mit Link, Erwähnung oder Sticker brauchen die Erinnerung und das Posten per Hand in der App. Wer sicher sein will, plant Karussells mit höchstens 10 Elementen und Videos darin unter 60 Sekunden.

### Offen

- Zitate im Browser gegen die Live Seiten abgleichen.
- Preisseite ab Zeichen 100000 lesen, Kopfzeilen der Tabelle Instagram Konten je Tarif prüfen.
- Testlauf nur durch Gwen selbst, nicht durch uns.

## Meta Business Suite

**Stand der Prüfung:** 01.12.2026. Bisher wurde keine Seite im Fließtext gelesen und es fanden keine Testläufe statt. Alle Aussagen unten sind nicht verifiziert. Quell URL, Zugriffsdatum und Zitat bleiben leer, bis eine Prüfung sie belegt.

**Verifikation offen.** Keine der Zeilen B1 bis B8 ist bisher belegt. Die Prüfung im Browser oder Runner steht noch aus, siehe Handoff unten.

| Nr | Aussage | Status | Quell URL | Zugriffsdatum | Zitat |
|---|---|---|---|---|---|
| B1 | Fotobeiträge lassen sich in der Business Suite im Voraus planen | nicht verifiziert | | | |
| B2 | Reels lassen sich in der Business Suite im Voraus planen | nicht verifiziert | | | |
| B3 | Beiträge als Karussell lassen sich in der Business Suite im Voraus planen | nicht verifiziert | | | |
| B4 | Stories lassen sich in der Business Suite im Voraus planen | nicht verifiziert | | | |
| B5 | Für die Planung in der Business Suite ist eine bestimmte Kontoart nötig | nicht verifiziert | | | |
| B6 | Es gibt eine Grenze, wie weit im Voraus ein Beitrag geplant werden kann | nicht verifiziert | | | |
| B7 | Es gibt eine Grenze für die Anzahl geplanter Beiträge | nicht verifiziert | | | |
| B8 | Es gibt weitere Grenzen, zum Beispiel beim Dateiformat oder bei der Länge von Videos | nicht verifiziert | | | |

### Vermerk: Seite nicht lesbar (Stand 01.12.2026)

Die offizielle Meta Hilfe für Unternehmen wurde am 01.12.2026 abgerufen. Zwei Seiten lieferten nur ihren Titel, keinen Fließtext. Daher ist keine Zeile belegt, und alle Quell URL, Zugriffsdatum und Zitat Felder bleiben leer.

1. https://www.facebook.com/business/help/1170295510042639, Titel: Best Practices für die Verwendung des Planers in der Meta Business Suite
2. https://www.facebook.com/business/help/609176706604372, Titel: Seite zum Planen von Inhalten in der mobilen Business Suite

Eine Websuche fand keine offizielle Seite mit Aussagen zu Reels, Karussells oder Stories. Die Treffer waren Angebote von Drittanbietern (Metricool, Publer, Planable, Adaptlypost, Submagic). Deren Angaben sind nicht belegt und wurden nicht übernommen. Sie widersprechen sich außerdem bei den Zeiträumen für die Vorausplanung.

Am selben Tag wurde die erste Seite oben erneut abgerufen, gezielt nach Kontoart und Grenzen für das Planen von Instagram Beiträgen. Sie lieferte wieder nur ihren Titel. Eine weitere Websuche nach Voraussetzungen und Grenzen fand nur Ratgeber von Drittanbietern und keine Seite der Meta Hilfe. Auch diese Angaben widersprechen sich und wurden nicht übernommen. B5 bis B8 bleiben daher nicht verifiziert.

**Handoff:** Ein Browser oder Runner prüft die folgenden Seiten.

1. https://www.facebook.com/business/help/1170295510042639 (Best Practices für den Planer in der Meta Business Suite). Prüfen für B1 bis B4 und B6 bis B8.
2. https://www.facebook.com/business/help/609176706604372 (Seite zum Planen von Inhalten in der mobilen Business Suite). Prüfen für B1 bis B4 und B6 bis B8.
3. Die Meta Hilfe Seite zu Voraussetzungen und Grenzen beim Planen von Instagram Beiträgen. Ihre URL ist noch nicht bekannt und muss zuerst in der Meta Hilfe gesucht werden. Prüfen für B5 bis B8.

Wer prüft, trägt für jede Aussage URL, Zugriffsdatum und ein kurzes wörtliches Zitat ein, aber nur dort, wo die Seite die Aussage tatsächlich zeigt. B5 gilt der Kontoart, B6 dem Zeitraum im Voraus, B7 der Anzahl geplanter Beiträge und B8 weiteren Grenzen. Zeilen ohne Beleg bleiben nicht verifiziert mit leerer Quelle. Es fanden keine Testläufe statt.

## Graph API

### Vorbemerkung

Stand 01.12.2026. Die offizielle Seite U1 wurde am 01.12.2026 mit einem Abrufwerkzeug gelesen, nicht in einem Browser. Das Werkzeug gibt den Seitentext über ein Sprachmodell zurück. Deshalb gilt eine Zeile nur dann als verifiziert, wenn derselbe wörtliche Satz in mindestens zwei getrennten Abrufen gleich zurückkam. Sätze, die nur einmal kamen oder sich zwischen den Abrufen unterschieden, bleiben nicht verifiziert mit leerer Quelle, leerem Zugriff und leerem Zitat.

Die Zitate sind englisch und wörtlich übernommen. Bindestriche innerhalb eines englischen Zitats gehören zum Originaltext und sind keine Satzzeichen dieser Datei.

Es gab keine Testläufe gegen die API. Es wurde nichts veröffentlicht, kein Konto verbunden und kein Token benutzt. Ein Browser stand nicht zur Verfügung, deshalb wurden G7 und G11 bis G15 nicht im Browser Wort für Wort geprüft. Ihre Themen sind aus dem Wortlaut der Aufgabe abgeleitet.

Nummerierung: G1 Foto, G2 Reels, G3 Karussell, G4 Foto Parameter, G5 Kontoart, G6 Veröffentlichungslimit pro 24 Stunden, G7 Berechtigungen, G8 Stories, G11 Statusabfrage des Containers, G12 Rate Limit, G13 Hashtags, G14 Markierungen, G15 Thema offen, G16 media_publish. E1 bis E3 sind Ergänzungen zu Kontoart und Stories. G9, G10 und der Widerspruch 100 gegen 50 gehören zur Aufgabe `graph-api-v3-limits`.

### Quellen

| Nr | Quelle |
|---|---|
| U1 | https://developers.facebook.com/docs/instagram-platform/content-publishing |
| U1m | |
| U2m | |
| U2 | |
| U3 | |

U1m und U2m sind leer, weil keine weitere offizielle Meta Seite gelesen wurde. U2 (Referenz IG User media) und U3 (Referenz media_publish) sind leer, weil keine der beiden Seiten geöffnet wurde.

### Hinweise G4 und G16

G4: offen, der Beleg fehlt noch. Der Satz zum Parameter image_url kam nur in einem Abruf zurück und wurde in einem zweiten Abruf nicht gefunden.

G16: offen, der Beleg fehlt noch. Die Referenz media_publish wurde nicht geöffnet.

### Aussagen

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

### Ergänzungen

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| E1 | Stories nachträglich erkennen: über das Feld media_product_type | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „To determine if a published image/video is a story, request its `media_product_type` field instead.“ | verifiziert |
| E2 | Kontoart Business oder Creator: ob beide Arten ausdrücklich genannt werden, ist nicht verifiziert | | | | nicht verifiziert |
| E3 | Stories als Einzelbild: ob ein Bild als Story veröffentlicht werden kann, ist nicht verifiziert | | | | nicht verifiziert |

Zu E3: Ein Abruf lieferte den Satz, nach dem ein Reel mit dem Wert STORIES angelegt wird. Das passt nicht zum übrigen Text der Seite und wird deshalb nicht verwendet.

### Planen und Grenzen

Stand 01.12.2026.

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| P1 | Planen über einen eigenen API Parameter ist möglich | | | | nicht verifiziert |
| P2 | Die Seite rechnet mit Apps, die ihren Nutzern Planen anbieten | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „especially if your app allows app users to schedule posts to be published in the future“ | verifiziert |
| L100 | Grenze 100 Beiträge pro 24 Stunden | https://developers.facebook.com/docs/instagram-platform/content-publishing | 01.12.2026 | „Instagram accounts are limited to 100 API-published posts within a 24-hour moving period.“ | verifiziert |
| L50 | Grenze 50 Beiträge pro 24 Stunden | | | | nicht verifiziert |

Einschätzung zu P1 und P2: Die Seite erwähnt Planen nur im Zusammenhang mit dem Limit. Daraus folgt, dass eine App selbst den Zeitpunkt halten und dann veröffentlichen muss. Ein eigener Planungsparameter der API ist damit nicht belegt. Für Gwen heißt das: Entwürfe vorbereiten, Gwen gibt frei und veröffentlicht.

### Offener Punkt

Verweis: Auf U1 wurde nur die Grenze 100 pro 24 Stunden wörtlich gefunden (G6, L100). Die Zahl 50 (L50) kam in keinem Abruf vor. Ob 50 an anderer Stelle gilt, klärt die Aufgabe `graph-api-v3-limits` zusammen mit G9 und G10. Hier gibt es dazu keine Entscheidung.

## Prüfung der Datei

Test für Abschnitte, Kurzfazit, Quellen, Markierungen und Gedankenstriche oder Bindestriche als Satzzeichen: tests/test_connectors.py. Der Test wurde nicht ausgeführt, das macht Gwen mit `python -m pytest tests/test_connectors.py`.
