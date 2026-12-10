# Befehle zu Kapitel 10 „Gute Ergebnisse mit kleinen Modellen“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Was kleine Modelle können und was nicht

```powershell
ollama run qwen3.5:4b --think=false `
  "Seit wann gilt das neue Schweizer Datenschutzgesetz?"
```

## Klare Aufgabe statt vager Bitte

```powershell
ollama run qwen3.5:4b --think=false `
  "Schreib eine E-Mail wegen der Terminverschiebung."
```

```powershell
$prompt = @"
Schreibe eine E-Mail an Frau Brunner.
Anlass: Ihr Termin zur Heizungswartung am Dienstag,
12. Januar, 8 Uhr, muss verschoben werden, weil unser
Techniker krank ist.
Neuer Vorschlag: Donnerstag, 14. Januar, 8 Uhr.
Bitte sie um eine kurze Bestätigung per Antwort.
Absender: Daniel Meier, Haustechnik Meier GmbH.
Ton: höflich und sachlich, Anrede mit Sie.
Länge: höchstens 80 Wörter. Gib nur Betreff und
E-Mail-Text aus.
"@
ollama run qwen3.5:4b --think=false $prompt
```

## Beispiele mitgeben

```powershell
$prompt = @"
Mach aus dieser Notiz eine kurze Artikelbezeichnung
für unseren Shop: Samsung Fernseher 55 Zoll von 2022,
kleiner Kratzer am Rahmen, mit Fernbedienung
"@
ollama run qwen3.5:4b --think=false $prompt
```

```powershell
$prompt = @"
Mach aus der Notiz eine Artikelbezeichnung im Muster
der Beispiele. Gib nur die Bezeichnung aus.

Notiz: LG Fernseher 65 Zoll von 2021, wie neu, ohne
Fernbedienung
Bezeichnung: LG 65 Zoll (2021) · wie neu · ohne FB

Notiz: Philips 43 Zoll, Baujahr 2020, Gebrauchsspuren,
Fernbedienung dabei
Bezeichnung: Philips 43 Zoll (2020) · gebraucht · mit FB

Notiz: Samsung Fernseher 55 Zoll von 2022, kleiner
Kratzer am Rahmen, mit Fernbedienung
Bezeichnung:
"@
ollama run qwen3.5:4b --think=false $prompt
```

## Das Format vorgeben

```powershell
$notiz = @"
Teamsitzung 3. Dezember. Anwesend: Sandra, Luca, Petra.
Der Drucker im Empfang ist seit Montag defekt. Luca
ruft bis Freitag den Servicetechniker an. Die
Weihnachtsfeier ist am 18. Dezember im Restaurant
Löwen, Sandra reserviert bis 6. Dezember den Tisch.
Petra schließt die Jahresabrechnung bis 15. Januar ab.
"@
ollama run qwen3.5:4b --think=false "Fasse zusammen: $notiz"
```

```powershell
$prompt = @"
Lies die Notiz. Gib jede Aufgabe in einer eigenen
Zeile aus, im Format: Wer | Was | Bis wann
Verwende nur Angaben aus der Notiz. Keine Einleitung.

Notiz:
$notiz
"@
ollama run qwen3.5:4b --think=false $prompt
```

## Temperatur: wie viel Zufall erlaubt ist

```powershell
ollama show qwen3.5:4b --parameters
```

```powershell
$frage = "Schlage eine Betreffzeile vor: Unsere " +
  "Werkstatt hat ab Januar neue Öffnungszeiten. " +
  "Gib nur die Betreffzeile aus."
foreach ($t in 1.0, 0.1) {
  $body = @{
    model    = "qwen3.5:4b"
    stream   = $false
    think    = $false
    options  = @{ temperature = $t }
    messages = @(@{ role = "user"; content = $frage })
  } | ConvertTo-Json -Depth 5
  1..3 | ForEach-Object {
    $a = Invoke-RestMethod -Method Post `
      -Uri "http://127.0.0.1:11434/api/chat" `
      -ContentType "application/json; charset=utf-8" `
      -Body $body
    "$t : " + $a.message.content
  }
}
```

## Den Kontext klein halten

```powershell
$text = Get-Content -Raw -Encoding UTF8 .\langer-text.txt
$frage = $text + "`n`nWie lautet die Kundennummer " +
  "der Firma Keller? Antworte nur mit der Nummer."
foreach ($ctx in 4096, 16384) {
  $body = @{
    model    = "qwen3.5:4b"
    stream   = $false
    think    = $false
    options  = @{ num_ctx = $ctx }
    messages = @(@{ role = "user"; content = $frage })
  } | ConvertTo-Json -Depth 5
  $a = Invoke-RestMethod -Method Post `
    -Uri "http://127.0.0.1:11434/api/chat" `
    -ContentType "application/json; charset=utf-8" `
    -Body $body
  "num_ctx $ctx, gelesen: $($a.prompt_eval_count) Tokens"
  "Antwort: " + $a.message.content
}
```

## Denken an oder aus

```powershell
$prompt = @"
Ein Handwerker berechnet 3,5 Stunden zu 92 Euro und
Material für 148,60 Euro. Dazu kommen 19 Prozent
Mehrwertsteuer. Wie hoch ist der Endbetrag?
Antworte nur mit dem Betrag.
"@
ollama run qwen3.5:4b --think=false $prompt
```

```powershell
$body = @{
  model    = "qwen3.5:4b"
  stream   = $false
  think    = $true
  options  = @{ num_ctx = 16384 }
  messages = @(@{ role = "user"; content = $prompt })
} | ConvertTo-Json -Depth 5
$a = Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:11434/api/chat" `
  -ContentType "application/json; charset=utf-8" `
  -Body $body
"Ende: $($a.done_reason), Tokens: $($a.eval_count)"
"Antwort: " + $a.message.content
```

```powershell
ollama run qwen3.5:4b `
  "Formuliere höflich: Schicken Sie endlich die Belege."
```
