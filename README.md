# Begleit-Ablage zu „Lokale KI: Das Praxishandbuch“

Diese Ablage gehört zum Buch „Lokale KI: Das Praxishandbuch“ von Hazdret Zuka. Sie enthält die Skripte, Modelfiles, Konfigurationen und n8n-Workflows, die das Buch zeigt, alle Befehle zum Kopieren und frei erfundene Beispieldaten. Du musst also nichts abtippen.

Das Buch gibt es als Taschenbuch und als Kindle-Ausgabe bei Amazon:

- Taschenbuch: https://www.amazon.de/dp/B0HVKCMG1C
- Kindle: https://www.amazon.de/dp/B0HVK8YHX9

## Stand

Stand der Ablage ist der **9. Dezember 2026**. Geprüft wurde auf einem Windows-11-Rechner mit diesen Versionen:

| Programm | Version | Kapitel |
|---|---|---|
| Ollama | 0.40.21 | 5 und fast alle weiteren |
| LM Studio | 0.4.30 | 7 |
| Open WebUI | 0.14.0 | 8 |
| ComfyUI | v0.47.0 | 14 |
| n8n | 3.5.5 | 18 |

Leitmodell ist `qwen3.5:4b`. Sprachmodelle antworten nicht jedes Mal gleich, deine Ausgaben können also vom Buch abweichen.

**Bei Abweichungen zwischen Buch und Ablage gilt die Ablage als aktueller.** Was sich seit dem Druck geändert hat, steht im [CHANGELOG.md](CHANGELOG.md).

## Aufbau

```text
README.md        Einstieg und Wegweiser (diese Datei)
CHANGELOG.md     Änderungen seit dem Druck
LICENSE          MIT-Lizenz für die Dateien dieser Ablage
kapitel-NN-.../  ein Ordner je Kapitel: befehle.md, Skripte,
                 Modelfiles, Konfigurationen, Workflows
beispieldaten/   erfundene Testdaten, Ordner wie die Kapitel
```

Jeder Kapitelordner mit Befehlen hat eine `befehle.md`. Darin stehen alle Befehle des Kapitels in der Reihenfolge des Buches, unter den Überschriften des Kapitels. Was ein Befehl tut und was er ausgibt, erklärt das Buch.

Skripte, die das Buch vollständig abdruckt, sind Zeichen für Zeichen dieselben wie im Buch. Bei `assistent.py` (Kapitel 24), `protokoll.py` (Kapitel 25) und `belege.py` (Kapitel 26) zeigt das Buch alle Zeilen außer einigen Leerzeilen, bei `07_werkzeuge_anthropic.py` (Kapitel 17) nur einen Ausschnitt. Die Ablage enthält jeweils das ganze Skript.

## Voraussetzungen

- **Ollama 0.40.21 oder neuer** mit dem Leitmodell: `ollama pull qwen3.5:4b` (Kapitel 5). Welche weiteren Modelle ein Kapitel braucht, steht in seiner `befehle.md` und unten bei den Lizenzen.
- **Python 3** für die Skripte, im Test Python 3.14. Unter macOS und Linux heißt der Befehl `python3`. Die meisten Skripte brauchen nur die Standardbibliothek. Kapitel 15, 16 und 17 nutzen die Bibliothek `ollama`, zwei Skripte dazu `openai`, installiert in einer virtuellen Umgebung wie in Kapitel 16. Kapitel 23 bringt eigene Pakete mit, siehe dort.
- **Node.js 24** für `chat.mjs` in Kapitel 16, ohne Zusatzpakete.
- **Docker** für Open WebUI (Kapitel 8) und n8n (Kapitel 18).
- **Zusatzprogramme** nur für einzelne Kapitel: poppler mit `pdftotext` und `pdftoppm` (Kapitel 12, 24 und 26), FFmpeg und whisper.cpp (Kapitel 13 und 25), Piper (Kapitel 13), ComfyUI (Kapitel 14). Woher du sie bekommst, steht im jeweiligen Kapitel.

Die PowerShell-Befehle setzen am Zeilenende einen Backtick `` ` ``. Unter macOS und Linux steht dort `\`, wo das Buch nichts anderes sagt.

## Wegweiser

| Kapitel | Ordner | Dateien außer `befehle.md` | Beispieldaten |
|---|---|---|---|
| 2 Wie Sprachmodelle funktionieren | `kapitel-02-grundlagen` | | |
| 3 Hardware | `kapitel-03-hardware` | | |
| 4 Modelle | `kapitel-04-modelle` | | |
| 5 Ollama installieren | `kapitel-05-ollama-start` | | |
| 6 Ollama im Alltag | `kapitel-06-ollama-alltag` | `Modelfile` (GGUF-Import), `override.conf` | |
| 7 LM Studio | `kapitel-07-lm-studio` | | |
| 8 Open WebUI | `kapitel-08-open-webui` | | Praxisinfo als Textdatei |
| 9 Weitere Programme | `kapitel-09-weitere-oberflaechen` | | |
| 10 Gute Ergebnisse mit kleinen Modellen | `kapitel-10-prompten` | | |
| 11 Eigene Assistenten | `kapitel-11-assistenten` | `brief.txt`, `korrektor.txt`, `uebersetzer.txt` | |
| 12 RAG | `kapitel-12-rag` | `rag.py` | fünf Dokumente |
| 13 Bilder verstehen, Sprache | `kapitel-13-vision-sprache` | `bild_frage.py` | Kassenbon und Rechnung |
| 14 Bilder erzeugen | `kapitel-14-bilder` | `bild.py`, `flux2_klein_api.json` mit Lizenzhinweis | |
| 15 Programmieren | `kapitel-15-programmieren` | `pruefziffer.py` | |
| 16 Die API | `kapitel-16-api` | sieben Python-Skripte, `chat.mjs` | |
| 17 Werkzeuge und Agenten | `kapitel-17-werkzeuge-agenten` | sieben Python-Skripte, keine `befehle.md` | |
| 18 n8n | `kapitel-18-n8n` | acht Workflows, keine `befehle.md` | |
| 19 KI-Server | `kapitel-19-ki-server` | `override.conf` | |
| 20 Sicherheit | `kapitel-20-sicherheit` | | |
| 21 Datenschutz und Recht | `kapitel-21-recht` | | |
| 22 Leistung messen | `kapitel-22-leistung` | | |
| 23 Feintuning | `kapitel-23-feintuning` | `lora_training.py`, `einbacken.py`, `Modelfile`, `daten_erzeugen.py`, `bewerten.py` | 240 Trainingsbeispiele, 18 Testmails |
| 24 Projekt Dokumenten-Assistent | `kapitel-24-projekt-dokumente` | `assistent.py` | 15 Unterlagen und 2 Änderungen |
| 25 Projekt Protokoll | `kapitel-25-projekt-protokoll` | `protokoll.py` | Drehbuch der Testsitzung |
| 26 Projekt Belege | `kapitel-26-projekt-belege` | `belege.py` | 12 Belege |

Die Beispieldaten liegen unter `beispieldaten/` in Ordnern mit denselben Namen.

## Hinweise zu einzelnen Kapiteln

- **Kapitel 6:** `Modelfile` gehört neben die GGUF-Datei `Llama-3.2-3B-Instruct-Q4_K_M.gguf`, die du selbst von Hugging Face lädst. `override.conf` setzt unter Linux die Kontextlänge als Ergänzung zur Dienstdatei (`sudo systemctl edit ollama.service`). Diesen Weg beschreibt das Buch laut Dokumentation, er ist nicht selbst geprüft.
- **Kapitel 8:** Der geheime Schlüssel für Open WebUI steht in keiner Datei. Du erzeugst ihn mit dem ersten Befehl in `befehle.md` und bewahrst ihn in deinem Passwortmanager auf.
- **Kapitel 11:** Die drei Dateien sind die Modelfiles, die die Befehle im Buch schreiben. Mit `ollama create buchtest-brief -f brief.txt` baust du daraus den Assistenten.
- **Kapitel 12:** `rag.py` liest Text- und Markdown-Dateien im Ordner `dokumente` neben dem Skript. Kopiere `beispieldaten/kapitel-12-rag/dokumente/` dorthin und wandle die Reisekostenrichtlinie mit `pdftotext` um, wie das Kapitel zeigt.
- **Kapitel 14:** Lege `bild.py` und `flux2_klein_api.json` in den Ordner `ComfyUI`. Die JSON-Datei ist der Workflow im API-Format, exportiert aus der ComfyUI-Vorlage „FLUX.2 [Klein] 4B: Text to Image“ und eingerichtet wie im Kapitel: destillierte Fassung, fp8-Datei, VAE aus dem Apache-Paket. Herkunft und Lizenz stehen in `flux2_klein_api.LIZENZ.txt` daneben (siehe „Lizenzen“).
- **Kapitel 16:** `07_fehler.py` fragt absichtlich nach `qwen3.5:40b`, einem Modell, das es nicht gibt. Daran zeigt das Kapitel die Fehlermeldung.
- **Kapitel 19:** `override.conf` lässt Ollama unter Linux auf allen Netzwerkkarten lauschen, wie in Kapitel 6 laut Dokumentation und auf dem Testrechner nicht ausgeführt. Lies vorher Kapitel 19 und 20, sonst ist dein Ollama für jeden im Netz offen.
- **Kapitel 23:** Arbeite im Ordner, den das Kapitel anlegt, und lege `train.jsonl` aus den Beispieldaten daneben. `daten_erzeugen.py` erzeugt dieselben 240 Beispiele neu, `bewerten.py` schickt die 18 Testmails aus `test.jsonl` an ein Ollama-Modell und zählt, was stimmt, zum Beispiel `python bewerten.py kap23-test lora`. Beide arbeiten im aktuellen Ordner. Die Modelfile mit `FROM ./kap23-q8_0.gguf` gehört neben die GGUF-Datei, die das Kapitel erzeugt.
- **Kapitel 24:** `assistent.py` liest den Ordner `unterlagen` neben dem Skript. Die zwei Dateien aus `aenderung/` legst du später dazu, um das Nachlesen geänderter Dateien zu testen.
- **Kapitel 25:** `protokoll.py` erwartet `whisper-cli.exe` und die Modelldatei `ggml-large-v3-turbo-q5_0.bin` im selben Ordner, so wie das Kapitel es einrichtet. Unter macOS und Linux passt du die beiden Zeilen mit `WHISPER` und `MODELL_W` an. Eine Aufnahme liegt nicht bei. Du nimmst selbst eine Sitzung auf oder lässt das Drehbuch mit Piper (Kapitel 13) vorlesen, so wie im Test.
- **Kapitel 26:** `python belege.py belege` im Ordner, in dem `belege.py` und der Ordner `belege` aus den Beispieldaten liegen.

## n8n-Workflows importieren (Kapitel 18)

Kapitel 18 setzt n8n mit Docker Desktop und der `compose.yaml` aus dem n8n-Buch voraus. Einzeln holst du einen Workflow so: neuen, leeren Workflow anlegen, im Menü mit den drei Punkten `Import JSON` wählen und die Datei aus `kapitel-18-n8n/` öffnen.

Alle acht auf einmal holst du über die Kommandozeile von n8n. Gib die beiden Befehle im Ordner mit deiner `compose.yaml` ein, die Ablage liegt hier daneben im Ordner `lokale-ki-praxishandbuch`. Sie laufen in PowerShell wie in einer Linux-Shell:

```text
docker compose cp ../lokale-ki-praxishandbuch/kapitel-18-n8n n8n:/home/node/.n8n/
docker compose exec n8n n8n import:workflow --separate --input=/home/node/.n8n/kapitel-18-n8n/
```

Warte nach dem Start von n8n, bis sich der Editor im Browser öffnet. Meldet der Import `SQLITE_BUSY: database is locked`, richtet n8n gerade noch seine Datenbank ein: kurz warten und den zweiten Befehl wiederholen.

Nach dem Import:

- **Zugangsdaten:** Die Dateien enthalten keine Zugangsdaten. Die Ollama-Nodes verweisen nur mit dem Namen `Ollama lokal` auf ein Credential vom Typ Ollama. Lege es an, wie Kapitel 18 es beschreibt, mit der Base URL aus der Tabelle des Kapitels, unter Docker Desktop `http://host.docker.internal:11434`, und wähle es in jedem Ollama-Node aus.
- **Tabelle:** `kap18-02-email-zusammenfassen` schreibt in die Data Table `Zusammenfassungen`. Lege sie von Hand an wie in Schritt 1 des Kapitels oder führe einmal `kap18-01-tabelle-anlegen` aus.
- **Modelle:** `qwen3.5:4b` für die Workflows 02 und 03a bis 03c, `bge-m3`, `embeddinggemma-2:270m` und `nomic-embed-text` für 04a bis 04c.
- Alle Workflows starten von Hand. Keiner ist veröffentlicht, und keiner braucht das.

## Beispieldaten

Alle Firmen, Personen, Adressen, Beträge, Mails und Belege in `beispieldaten/` sind erfunden. Die PDF-, Word- und Bilddateien sind per Skript erzeugt (Typst, Pandoc, Pillow), die Trainingsbeispiele aus Bausteinen mit `daten_erzeugen.py`, die 18 Testmails und das Drehbuch von Hand geschrieben. Mailadressen enden auf `.example`. Fotos echter Menschen, Tonaufnahmen und die im Test erzeugten Bilder aus Kapitel 14 liegen bewusst nicht bei.

## Lizenzen der Modelle

Die Skripte laden Modelle, die unter eigenen Lizenzen stehen. Die MIT-Lizenz dieser Ablage gilt für sie nicht. Laut der Recherche für das Buch (Stand Dezember 2026):

| Modell | Kapitel | Lizenz |
|---|---|---|
| `qwen3.5` (Ollama), Qwen3.5-0.8B (Hugging Face) | fast alle, 23 | Apache 2.0 |
| `llama3.2:3b`, Llama-3.2-3B-Instruct als GGUF | 5, 6, 11, 16, 17, 20 | Llama 3.2 Community License: ab 700 Millionen monatlich aktiven Nutzern Lizenz bei Meta anfragen, bei Weitergabe „Built with Llama“ anzeigen, abgeleitete Modelle beginnen mit „Llama“ |
| `bge-m3` | 12, 16, 18, 24 | MIT |
| `embeddinggemma-2:270m` | 16, 18 | Apache 2.0 |
| `nomic-embed-text` | 16, 18 | Apache 2.0 |
| `glm-ocr` | 13 | MIT |
| FLUX.2 [klein] 4B | 14 | Apache 2.0 |
| Whisper `large-v3-turbo` (whisper.cpp) | 13, 25 | MIT, laut OpenAI für Code und Modellgewichte |
| Piper-Stimmen `de_DE-thorsten-medium`, `de_DE-kerstin-medium` | 13, 25 | CC0; `kerstin` beruht auf einem Datensatz unter CC BY 4.0 und verlangt die Namensnennung von Hi-Fi TTS |

Das ist eine Wiedergabe der Lizenzangaben, keine Rechtsberatung. Lies vor einem gewerblichen Einsatz die Lizenz jeder Datei, die du lädst (Kapitel 4, 14 und 21). Für die Programme selbst, etwa Ollama, ComfyUI oder n8n, gelten deren eigene Bedingungen.

## Fehler melden

Hast du einen Fehler gefunden oder läuft ein Befehl mit einer neueren Version nicht mehr? Öffne bitte ein Issue unter https://github.com/zukahazdret-gif/lokale-ki-praxishandbuch/issues und nenne:

- **Wo:** Kapitel und Abschnitt oder den Pfad der Datei.
- **Was:** was du erwartet hast und was passiert ist, mit der Fehlermeldung.
- **Womit:** dein Betriebssystem, deine Version von Ollama und das Modell.

## Eine Bitte

Wenn dir das Buch geholfen hat, schreib ein paar Sätze als Bewertung bei Amazon. Das Buch erscheint im Selbstverlag, ob andere es finden, hängt vor allem an diesen Bewertungen.

- Bewertung zum Taschenbuch: https://www.amazon.de/review/create-review?asin=B0HVKCMG1C
- Bewertung zur Kindle-Ausgabe: https://www.amazon.de/review/create-review?asin=B0HVK8YHX9

Fehler im Buch meldest du am besten als Issue, siehe oben. Dort werden sie korrigiert und im Changelog vermerkt.

## Lizenzen

Skripte, Befehlslisten, Modelfiles, Konfigurationen, Workflows und Beispieldaten in dieser Ablage stehen unter der [MIT-Lizenz](LICENSE). Die Texte des Buches sind davon nicht erfasst und bleiben urheberrechtlich geschützt.

Eine Datei stammt nicht von uns: `kapitel-14-bilder/flux2_klein_api.json` ist aus der offiziellen ComfyUI-Vorlage „FLUX.2 [Klein] 4B: Text to Image“ exportiert (Repository [Comfy-Org/workflow_templates](https://github.com/Comfy-Org/workflow_templates)) und nur in Modelldatei und Prompt geändert. Die Vorlagen stehen ebenfalls unter MIT, mit dem Vermerk „Copyright (c) 2023-present Comfy Org“. Herkunft und vollständiger Lizenztext liegen in `kapitel-14-bilder/flux2_klein_api.LIZENZ.txt`; gib diese Datei mit, wenn du die JSON-Datei weitergibst.
