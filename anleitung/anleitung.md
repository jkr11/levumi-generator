# Levumi Test Editor
## Jeremias Rieser, Jens Beckmann, Nikola Ebenbeck
## Stand 30.06.25

\tableofcontents

## Updates seit dem letzten mal (Februar 2025)

- Für Richtig-Falsch Tests ist nun der Tastaturinput vorhanden.
- Es gibt jetzt Textaufgaben mit Numpad-input als eigenes template "Textaufgabe" im Testeditor.
- Die Falschen Antworten bei den multiple choice tests werden anstatt `,` durch `|` getrennt.
- Das beschreibungsfeld der Multiple choice tests kann jetzt mit html formattiert werden.
- Auch kann die Schriftgröße nun für alle html inputs nun angepasst werden, von __s__ bis __7xl__.
- Die Antworten können nun sortiert oder zufällig gemischt werden, insbesondere auch verschidenfarbig dargestellt werden.
- Die Testformate Blitzlesen und Textaufgabe sind jetzt im Editor vorhanden.

# Test editor

## Was mit dem Editor aktuell Möglich ist

Der Levumi Test-Editor ist eine Möglichkeit, einfache Tests mit einem vorkonfigurierten Template zu erstellen und auf Levumi zu integrieren. Der Editor ist eine geschlossene Klick-Oberfläche, die innerhalb dieser Templates nur einige wenige Anpassungsmöglichkeiten bietet. Es ist daher schon in der Überlegung neuer Tests notwendig, sich über die Struktur des Editors bewusst zu sein, um die neuen Tests bestmöglich mit den Templates verbinden zu können. Der Editor ist über [`staging.levumi.de`](https://staging.levumi.de) erreichbar, sofern die nötigen Rechte von der Plattformadministration eingerichtet wurden.

Der Test-Editor bietet die folgenden Templates an, die später näher erklärt werden:

- ***Mathematik***: Für einfache Arithmetik-Aufgaben in der Form (2 + 2 = _). Auch Platzhalteraufgaben (2 + _ = 5) sind möglich.
- ***Multiple Choice***: Für Multiple Choice-Tests, wahlweise mit oder ohne Bild. Es sind beliebig viele falsche Antworten möglich. Sowohl in der Frage als auch in den Antworten kann HTML verwendet werden.
- ***Audio/Bilder***: Für Multiple Choice-Tests. Die Frage wird als Audio-Datei hinterlegt, die Antworten als anklickbare Bilder dargestellt.
- ***Textaufgabe***: Zeigt einen Text mit der Aufgabenstellung an, zu der die Antwort mit dem Zahleneingabe-Widget erfolgen soll.
- ***Blitzlesen***: Multiple Choice Test, bei dem die Frage nach einer definierten Zeit ausgeblendet wird.

Überhaupt sind bisher nur einfache Feedbackmöglichkeiten vorhanden, also das anzeigen der korrekten Lösung oder nur generelles Feedback über Richtig / Falsch. Bilder als Feedback sind aktuell nicht möglich.

Weiterhin sind bei Datei-Tests keine Animationen möglich. Visuelle Elemente wie z.B. hinterlegte Boxen und Anzeigen sind aktuell **nicht** möglich.

Bei Mathematik-Tests sind nur elementarrechenaufgaben verfügbar, also Platzhalteraufgaben mit den Grundrechenoperationen über die Ganzen Zahlen. Kommarechnung wird aktuell nicht unterstützt.

Die bisher unterstützen Aufgabentypen werden unten aufgelistet, andere Testformate wie z.B. der Zahlenstrahl sind zwar in Levumi vorhanden aber nicht als Option im Editor.



Bisher vorhandenen Tests und wie sie erstellt werden:




## Übersicht Tests 

Alle Tests bestehen aus der Konfiguration die über die Web Oberfläche des Editors eingegeben wird, und den Items welche als `.csv` Dateien angegeben werden. 

Bei jedem Test müssen zuerst die Eigenschaften *Lernbereich*, *Testtyp*, *Lernkompetenz* und *Testfamilie* ausgewählt werden (Abb 1). Diese auswahl kann bis jetzt nur aus den vorgegebenen daten getroffen werden. 


\begin{figure}[h]
\includegraphics[width=0.9\textwidth]{Bereiche.png}
\caption{Eigenschaften des Test-Editors in der Web-oberfläche (1) \\
Bereich und Typ können frei gewählt werden, kompetenz und Familie sind von Bereich und voneinander abhängig (grau).}
\end{figure}

| Eigenschaft      | Optionen                                             |
|------------------| -----------------------------------------------------|
| Lernbereich      | Mathematik Grundlagen, Deutsch, Verhalten und Empfinden, Deutsch Fördermaterial |
| Testtyp          | Lernverlaufsdiagnostik, Screening, Fördermaterial, Direct Behaviour Rating |

Abhängig von dem Lernbereich kann eine *Lernkompetenz* gewählt werden. Am Beispiel Mathemaik ist *Zahlenverständnis*, *Rechenoperationen*, *Zahlendiktat* und *Größen* gegeben.

Wiederum abhängig von der *Lernkompetenz* kann anschließend die *Testfamilie* gewählt werden. Für die Auswahl Mathe.. (TODO!)

Weiterhin müssen bei allen Tests ein *Kürzel*, die emailadresse des *Verantwortlichen*, die *Niveaustufe*, die *Durchführung* und die *Zeitbegrenzung* gesetzt werden. Wird ein Test geupdated, sodass die Vorherigen Testungen nicht mehr vergleichbar sind,  

\begin{figure}[H]
\includegraphics[width=0.9\textwidth]{Optionen.png}
\caption{Eigenschaften des Test-Editors in der Web-oberfläche (2)}
\end{figure}

| Eigenschaft | Optionen     |
|-------------|--------------|
| Kürzel      | Ohne Leerzeichen. Ob ihr Kürzel bereits vergeben ist, können sie anhand der Suchfunktion überprüfen. |
| Verantwortlich | max.mustermann@web.de (kann von der mail ihres accounts abweichen) |
| Niveaustufe | Z.B. Niveaustufe 4a (Niveaustufe muss hier explizit geschrieben werden - quasi Name (TODO????)) |
| Dürchführung durch | Dürch die Lehrkraft -> Lehrertest, Durch die Schüler -> selbstständiger Test | 
| Version | Grundsätzlich 1, wenn Sie den Tests inhaltlich verändern, inkrementieren. | 
| Zeitbegrenzung | Von 1 - 60 Minuten |

Zuletzt müssen für alle Tests eine ausführliche *Beschreibung*, eine *Kurzbeschreibung* und Hinweise zur *Verwendung* des Tests angegeben werden.

\begin{figure}[H]
\includegraphics[width=0.9\textwidth]{Optionen3.png}
\end{figure}


Nachdem alle Eigenschaften Definiert wurden, können nun die Start und Endseite sowie die eigentlichen Daten des Tests hochgeladen werden. Die Start und Endseite sind optional und können übersprungen werden. (!TODO!) In Levumi werden zur Angabe der Daten `.csv` Dateien verwendet. Diese können nun über den Fragen tab hochgeladen werden. Wie die items in die `.csv`-datei eingetragen werden müssen, wird im nächsten Kapitel erklärt.

\begin{center}
\includegraphics[width=0.9\textwidth]{hochladen.png}
\end{center}

### Generelle Hinweise zu Dateien und CSVs

- Die Dateinamen dürfen keine Sonder- und Leerzeichen enthalten bzw. Leerzeichen mit "_" ersetzen.
- Bilddateien sollten nach Möglichkeit nicht größer als 50kb sein.
- Audiodateien sollten nach Möglichkeit nicht größer als 15kb/s sein.
- Als Format für Bilddateien eignet sich webp, für Audio ist mp3 am Besten geeignet. 

Es kann vorkommen, dass beim Export aus Excel oder LibreOffice noch andere Trennzeichen hinzugefügt werden. Diese müssen ggf. durch andere Export-Einstellungen oder schlimmstenfalls händisch entfernt werden. Dies kann überprüft werden, indem die exportierte Datei in einem einfachen Text-Editor geöffnet wird.

<span style="color:lightblue">Hinweis</span>: Damit die Resultate der Testungen für erhebungen verwendbar sind, folgt der jeweils __erste__ Tetsdurchlauf der Reihenfolge in der csv.


\newpage
## Mathematik : Arithmetik- und Platzhalteraufgaben

Matheaufgabe bestehen aus einer Rechenaufgabe und einen Num-Pad. Das Num-Pad sieht aus wie in Abbildung 3????? und ist nicht anpassbar. Für die Rechenaufgaben müssen alle drei Elemente der Aufgabe wie unten beschrieben definiert und eingetragen werden.

\begin{figure}[h]
\center
\includegraphics[width=0.9\textwidth]{MatheBeispiel.png}
\caption{Beispiel Aufgabenformat für Mathematik Tests.}
\end{figure}

Nun zeigen wir wie die CSV Datei erstellt und formattiert werden kann. 
Als Feldtrennzeichen muss das Semikolon verwendet werden. Jede Zeile der CSV-Datei definiert ein Test-Item und besteht aus folgenden Einträgen: 


Als Beispiel: 
```
  34 + _ = 50 . Mit Lösung 16. 
```

- ***Spalte 1*** bestimmt, welcher Kategorie (z.B. "Multiplikation", "Addition" etc.) das Item angehört. Wenn der Test nicht in Kategorien geordnet ist und damit keine Kategorien angibt, kann diese Spalte leer gelassen werden.
- ***Spalte 2*** enthält die erste Stelle der Aufgabe. Hier also __34__. 
- ***Spalte 3*** enthält den Operator, also ***+*** , ***-*** , * oder ___/___. In diesem Fall ***+***.
- ***Spalte 4*** enthält die zweite Stelle der Aufgabe. In unserem Fall soll die zweite Stelle errechnet werden, die Lösung muss trotzdem angegeben werden, also __16__. 
- ***Spalte 5*** enthält die dritte Stelle der Aufgabe, in diesem Fall __50__.
- ***Spalte 6*** enthält die Position des Eingabefeldes bzw. der zu Bestimmenden Zahl. Für "echte" Rechenaufgaben `(a + b = _)` gilt die 3, für Platzhalteraufgaben `(_ + b = c)`  1 oder `(a + _ = c)`  2. In unserem Fall __2__. 

Die korrekte Zeile in der `.csv` sieht für unser Beispiel dann so aus:
```
Addition;34;+;16;50;2 
```

Hierbei muss die Kategorie nicht Addition heißen sondern kann vom Ersteller frei gewählt werden, also z.B. nach Schwierigkeit, Zehnerübergang etc....


\newpage

## Multiple Choice

Multiple Choice Tests bestehen aus einer Instruktion (Text- oder bildbasiert) und beliebig vielen Antworten (ebenfalls text- order bildbasiert). Dieser Test ist damit auch sehr flexibel einsetzbar, gerade wenn man ein bisschen „out-of-the-box“ denkt. Grundsätzlich ist dieser Test immer geeignet, wenn man auf eine Aufgabe aus festgelegten Antworten wählen lassen möchte, wie in Abbildung 2 dargestellt. Beispiele für die Einsetzbarkeit sind z.B. 

\begin{figure}[h]
\center
\includegraphics[width=0.9\textwidth]{MultipleChoice.png}
\caption{Aufbau eines Multipe Choice Tests}
\end{figure}


### Inhalt der csvs


| Spalte     | Inhalt                                                   | Beispiel
|------------|----------------------------------------------------------|-----------
| **Spalte 1** | Kategorie                                                         | Schwierigkeit2
| **Spalte 2** | *(Optional)* Pfad zu einem Bild, z. B. `Bild1.png`                | Katze1.png
| **Spalte 3** | *(Optional)* Textfeld - Beschreibung, Instruktion oder leer       | ```<b>Katze</b>```
| **Spalte 4** | Korrekte Lösung - kann als Button, Text oder Bild formattiert sein| Katze
| **Spalte 5** | Falsche Lösungen - werden als `|` separierte List angegeben       | Maus\|Pferd\|Hase
 

Die Bilder und Instruktionen können jeweils Separat oder zusammen angegeben werden. Im `.csv` format dann wie folgt:

```
Kategorie;Bild1.png;Instruktion;Lösung;Option1|Option2|Option3|Option4
```

Zuerst werden die hmtl optionen für Textbasierte Tests erläutert:

### html-optionen

`html` erlaubt die formattierug von text durch die verwendung von `tags`. Grundsätzlich sind tags wie folgt aufgebaut: Das `<tag>` öffnet den tag, in dem tag werden die optionen gesetzt. Mit `</tag>` wird der tag wieder geschlossen. Zwischen dem Tag kann ein zu formattierender Satz, Wörter oder Buchstaben stehen. In Levumi ist außerdem die `class` option in den tags erlaubt. Im folgenden wird gezeigt, wie der Text in die `.csv` geschrieben werden muss. Darunter werden die Ergebnisse in einem Levumi Item angezeigt. Die Antwortmöglichkeiten `0` und `1` dienen dazu, die Formattierung zu vergleichen. Wichtig: Inline-Styles wie style="color:red" werden derzeit nicht unterstützt.

Gründsätzlich stehen hier die tags `<b> </b>`und `<it></it>` zur verfügung.

\newpage

- **Fettdruck**:  
  ```html
  <b>Fetter Text</b>
  ```

\begin{center}
\includegraphics[width=0.9\textwidth]{FetterText.png}
\end{center}

- **Kursiv**:
  ```html
  <i>Kursiver Text</i>
  ```
  
\begin{center}
\includegraphics[width=0.9\textwidth]{KursiverText.png}
\end{center}


Es ist möglich, den Text verschieden einzufärben. Hierbei kommen die Vordefinierten Farben der Bootstrapklassen (explain) zum Einsatz. Dies geschieht über den `<span class='...'></span>`{.html} tag. Das hier gezeigte `'` wird mit `Shift #` geschrieben.

Zum beispiel kann ein Wort rot gefärbt werden über

- **Farbe (rot)**:
  ```html
  <span class='text-danger'>Roter Text</span>
  ```
\begin{center}
\includegraphics[width=0.9\textwidth]{RoterText.png}
\end{center}

Auch können einzelne Silben oder Buchstaben verändert werden: 

- **Farbe (blau, mit Silben)**:
  ```html
  <span class='text-primary'>Bl</span>au<span class='text-primary'>er</span>
  ```
  
\begin{center}
\includegraphics[width=0.9\textwidth]{BlaueSilben.png}
\end{center}


Weiterhin kann für jedes Item die Schriftgrösse eingestellt werden. Dies ist unabhängig von der Schriftgrösse des Benutzers.

Dies geschieht ebenfalls über den class tag. Zur auswahl stehen `levumi-l`, `levumi-xl` und `levumi-2xl` bis `levumi-7xl`.

- **Größe 5xl**:
  ```html
  <span class='levumi-5xl'>levumi-5xl</span>
  ```
\begin{center}
\includegraphics[width=0.9\textwidth]{5xlblau.png}
\end{center}

Dies kann auch fließend mit den Farben kombinert werden: 

- **Größe 7xl mit Farbe**:
  ```html
  <span class='text-danger levumi-7xl'>levumi-7xl</span>
  ```
\begin{center}
\includegraphics[width=0.9\textwidth]{7xlrot.png}
\end{center}


### Verwendung von Bildern

Falls Bilder verwendet werden, können diese als `.png` Dateien hochgeladen werden. Dabei sollte beachtet werden, dass die Größe pro Datei `50kb` nicht übersteigt. Wenn z.B. die Zeile `;Instruktion1.png;Lösung.png;Option1.png|Option2.png` in der `.csv` verwendet wird, müssen die 4 Dateien auf Levumi hochgeladen werden. Nach dem hochladen der `.csv` Datei erscheint der Dialog zum hochladen der Bilder:

\begin{center}
\includegraphics[width=0.9\textwidth]{assets.png}
\end{center}

Hier müssen alle verwendeten Bilder hochgeladen werden, sollten Dateien fehlen wird dies vom System mitgeteilt. Hier können keine Ordner abgelegt werden, aber es können mehrere Bilder per drag and drop gleichzeitig verschoben werden.

### Einige vollständige Beispiele:

- **Bild mit Beschreibung und Antwortmöglichkeiten**

  ```
  Säugetiere;bild1.png;Welches Tier siehst du?;Kalb;Maus|Katze|Pferd
  ```
  ergiebt
\begin{center}
\includegraphics[width=0.25\textwidth]{example1.png}
\end{center}

- **Text mit htmlformattierung und gefärbten Antworten**
  ```
  ;;<b class='text-danger'>sehen</b>;Ja;Nein|{"text":"Vielleicht", "styles":"btn-danger"}
                                          |{"text":"Ich weiß nicht", "styles":"btn-success"}
  ```

\begin{center}
\includegraphics[width=0.9\textwidth]{example2.png} 
\end{center}

- **Bild mit Beschreibung und formattierten Antworten**
  ```
  5;pb4_bett.png;(Bett, T);{"text":"Hinten","index":3};{"text":"Vorne","index":1}
                          |{"text":"Mitte","index":2}|{"text":"Gar nicht","styles":"btn-danger","index":4}
                          |{"text":"Ich weiß nicht!","styles":"btn-danger","index":5}
  ```

  (Hier bild)

### evtl noch eines mit Bildern als Antwort.

### Lehrertest: 
Wenn die Option `"Keyboard verwenden"` aktiviert ist, zeigt es das item wie folgt an:
- **Text mit Keyboard verwenden**
  ```
  5;<span class='levumi-7xl'>sehr</span>;;"1";"0"
  ```
  \begin{center}
  \includegraphics[width=0.9\textwidth]{example_lehrertest.png}
  \end{center}
  Damit ist die Tastatureingabe über die Tasten `1` für Richtig und `0` für Falsch möglich. Die Tasten werden von Levumi automatisch so formattiert, wenn `"1"` und `"0"` eingegeben werden.

\newpage
## Audio / Bilder

Das Testformat `Audio/Bild` funktioniert generell genauso wie das Multiple Choice format, nur dass hier die Frage im Audioformat gestellt wird, und die Antwortmöglichkeiten als Bild gegeben werden. Auch Textbasierte Instruktionen können hier verwendet werden. Die Audiodateien werden grundsätzlich als `.mp3` Datei angegeben, welche nicht mehr als `15kb/s` haben sollten. Diese müssen genau wie die Bilder dem Editor hinzugefügt werden.

\begin{center}
\includegraphics[width=0.9\textwidth]{audiotestformat.png}
\end{center}



Die `.csv` ist hier wie folgt aufgebaut:

| Spalte     | Inhalt                                                   | Beispiel
|------------|----------------------------------------------------------|-----------
| **Spalte 1** | Kategorie                                                         | Schwierigkeit2
| **Spalte 2** | *(Optional)* Textfeld - Beschreibung, Instruktion oder leer       | Satz 6
| **Spalte 3** | Pfad zur audiodatei                                               | audio6.mp3
| **Spalte 4** | Pfad zum Bild der Korrekten Lösung                                | bild1.png
| **Spalte 5** | Falsche Lösungen - werden als `,` separierte List angegeben       | bild3.png

Beispiel für eine korrekte Zeile: (Hier müssen die Falschen Lösungen noch durch `,` getrennt werden.)

```
Dimension 1;Satz 6;audio6.mp3;levumi1.gif;bild1.png,bild5.png,bild3.png
```

Effiziente erstellung der Audiodateien wird in (????) beschrieben.


## Textaufgabe

Textaufgaben erweitern die Matheaufgaben mit freien Textaufgaben, z.B. Kombinatorikaufgaben.

Die `.csv` ist wie folgt aufgebaut:


| Spalte     | Inhalt                                                   | Beispiel
|------------|----------------------------------------------------------|-----------
| **Spalte 1** | Kategorie                                                         | Addition
| **Spalte 2** | Textfeld - Beschreibung, Instruktion oder Aufgabe                 | Was ist 3 mal 5?
| **Spalte 3** | Kurzfassung der Aufgabe zur Anzeige in der Auswertung                                               | 3 + 5
| **Spalte 4** | Lösung der Aufgabe                                | 8

Im validen `csv`-format:

```
Addition ohne Zehnerübergang;Wieviel ist 3 plus 5?;3 + 5;8
```


## Blitzlesen

Das `Blitzlesen` folgt den gleichen Regeln und dem gleichen Format wie der Multiple-choice Test. Der einziger Unterschied ist die erweiterung der CSV um die Zeile 6, mit der eine Zeitbeschränkung in Milisekunden angegeben werden kann. Nachdem diese Zeit abläuft, springt der Test automatisch zum nächsten Item.

| **Spalte 6** | Zeit, für die das Item angezeigt werden soll, in Millisekunden. | 1500

\newpage
# Automatisches generieren von Tests mit vielen Items

Wenn Tests mit vielen Items per Hand generiert werden, ist die Wahrscheinlichkeit, darin Fehler (Tippfehler, Zeilenfehler, Arithmetik, etc...). Auch das verwenden von html tags ist extremst Tippfehler und Platzierungsfehleranfällig. Daher bietet es sich an, die csv dateien der Tests großteils automatisch zu erstellen. Ebenfalls kann es vorteilhaft sein, den Test mit einigen Heuristiken, die (programmatisch) verifizierbar sind. Auch die korrektheit der html tags kann so überprüft werden. 

Um das bauen der Tests zu beschleunigen wurde unter anderem die levumi-utils Bibliothek (LU) entwickelt. Insbesondere Mathe, silben und Worttests lassen sich zuteils komplett automatisch generieren. Zum beispiel, eine Liste an Kinderwörtern findet sich in child-lex (cite). Insbesondere enthält LU module zur html generierung und verifizierung. 

Hier werden 4??? verschiedene Testarten größtenteils automatisiert generiert:

## Fall 1: Komplett automatisch generierte Tests

Gerade Mathetests mit vielen items (~1000) eignen sich, automatisch generiert zu werden. Alle Mathaufgaben haben die folgende Form: 2 Zahlen und die operation sind gegeben, die dritte Zahl muss ermittelt werden. Diese müssen wir trotzdem der CSV als Lösung hinzufügen.

Zum Beispiel kann das generieren von divisionsproblemen so ausschauen:

```python
problems = set()
for i in range(100):
  for j in range(100):
    if j % i == 0 and i != 0: # Kondition: Division ohne Rest, Division durch null nicht erlaubt.
      problems.add((j, "/", i, j // i))
random.shuffe(problems)
```

Oder wir wollen nur Aufgaben mit Multiplikation und Addition von 0 bis 10 ohne Zehnerübergang:
```python
import random

problems = set()
for i in range(0, 11):
    for j in range(0, 11):
        # Beispiel: Nur Aufgaben ohne Zehnerübergang (Summe < 10)
        if i + j < 10:
            problems.add((i, "+", j, i + j))
        # Multiplikation kann beliebig gewählt werden
        problems.add((i, "*", j, i * j))
```

```python
# Optional: Zahlen aus einer bestimmten Verteilung wählen
# Zum Beispiel: Mehr Aufgaben mit kleinen Zahlen, weniger mit großen
weights = [1/(n+1) for n in range(11)]  # Kleine Zahlen wahrscheinlicher
numbers = random.choices(range(11), weights=weights, k=100)

# Beispiel: 100 Aufgaben mit Zahlen aus dieser Verteilung
problems_weighted = set()
for _ in range(100):
    i = random.choice(numbers)
    j = random.choice(numbers)
    op = random.choice(["+", "*"])
    if op == "+" and i + j < 10:
        problems_weighted.add((i, "+", j, i + j))
    elif op == "*":
        problems_weighted.add((i, "*", j, i * j))
```

```python
def ohne_zehnerübergang_addition(i, j):
    return (j < 10 or i < 10) and (i % 10 + j % 10) < 10


def ohne_zehnerübergang_subtraktion(i, j):
    return (i < 10 or j < 10) and (i % 10 - j % 10) >= 0
```
## Fall 2: Erstellung aufgrund vorgefertigter Daten

Hierbei sehen wir uns ein beispiel an, bei dem Silbenlesen in Pseudowörtern geübt werden soll. Hierbei haben wir vorgegeben, dass alle Pseudowörter immer Silben der länge 2 haben. Insbesondere sollen diese Pseudowörter auf 3 arten wiedergegeben werden: In normaler Schrift, mit den Silben abwechselnd fett und normal gedruckt und in Rot-Blauer silbenschrift.
In diesem Beispiel sind die Daten bereits vorgegeben, und eine Basis csv (Vorgabe.csv) vorhanden. Diese ist wie folgt aufgebaut:

```
Wort; Art; kategorie
lafo; farbig, 1fa
larefumi, fett, 2fe
```

Neben dieser csv wollen wir eine neue (output.csv) im korrekten Levumi format erzeugen.

```python
with open("mkout.csv", "w") as file:
  with open("mks.csv", "r") as csvfile:
    reader = csv.reader(csvfile, delimiter=";")
    for row in reader:
      word = row[0]
      kind = row[1]
      kat = row[3]
      syl, length = tokenize_syllable_len(word, 2)
      if kind == "fett":
        html = _bold_syllables(syl, order="first")
      elif kind == "farbig":
        html = _colorize_syllables(syl, COLORS_TO_HTML, ["BLUE", "RED"])
      elif kind == "":
        html = word
      else:
        print(f"Unknown option {kind} in row {row}")
      htmlsize = _add_size(html, "levumi-7xl")
      file.write(f'{kat}_{length};;{htmlsize};"1";"0"\n')
```

## Fall 3: Erstellung von Audiotests

Auch für das erstellen von Audiotests eignet sich LU. Anstatt die items einzeln einzusprechen, können wir dies in einem Bruchteil der Zeit automatisch generieren. Unter anderem unterstützen die Sprachmodelle auch verschiedene Akzente, Sprachen etc... falls gewünscht.

Für das erstellen von Audiotests stehen bisher zwei modelle zur verfügung, für einzelne Wörter bietet sich das modell von [Microsoft] an (was gratis zu benutzen ist), für eine etwas natürlichere Sprache das Modell von [elevenlabs].

Auch hier nehmen wir eine existierende csv Datei als Grund: Diese ist wie folgt aufgebaut:

```
Kategorie;Frage;Lösung;FalscheLösungen...
```

auch hier können wir nach dem selben prinzip vorgehen: 

```python

from levumi import voice_api

reader = csv.reader(csvfile, delimiter=";")
for i, row in enumerate(reader): 
  kat = row[0]
  frage = row[1]
  mp3_name = f"{kat}_{frage}.mp3"
  asyncio.run(voice_api.text_to_speech(frage, output_path=mp3_name, method = "11labs"))
  richtig = row[2]
  false = *row[3] # !TODO!
  csvwriter.writerow([f"{category}", f"{mp3name}", "", f"{richtig}", f"{concat_list_to_str(false)}"])
```