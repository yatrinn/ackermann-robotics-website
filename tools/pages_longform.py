"""Long-form upgrades for the pages with real search demand, the Produktionshelfer-Kosten page,
curated related links and page consolidation. Loaded by build_pages.py after pages_extra.
Numbers used here (state: 29 Nov 2026):
- median wage 15,33 EUR/h (own analysis of the BA Jobbörse, 26 Nov 2026, 3,164 ads with wage)
- employer share 22 % (fixed SV shares 2026: RV 9,3, KV 7,3 + 1,45, PV 1,8, AV 1,3, Insolvenzgeld 0,15 = 21,3 %)
- 2,080 h/year at 40 h/week; 28 vacation days, 9 weekday holidays (BW 2026), 14,6 sick days (Destatis 2025)
  -> 1,667 worked hours, 3,242 EUR/month, 38,900 EUR/year, about 23,30 EUR per worked hour
- Mindestlohn 13,90 EUR (2026), 14,60 EUR (2027); Zeitarbeit EG1 DGB/GVP 15,33 EUR since 1 Sep 2026, +3,5 % on 1 Apr 2027
"""
import os
import pages_extra

PRICE = pages_extra.PRICE

DTP = lambda head, rows: ('<div class="dt-wrap"><table class="dt plain"><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head)
    + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    + '</tbody></table></div>')


def sec(inner, soft=False, sid=None, cls=''):
    c = ' '.join(x for x in ('soft' if soft else '', cls) if x)
    return '<section' + (f' class="{c}"' if c else '') + (f' id="{sid}"' if sid else '') + f'><div class="wrap">{inner}</div></section>'


def prose(*parts):
    return '<div class="prose">' + ''.join(parts) + '</div>'


ul = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
ol = lambda xs: '<ol>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
head = lambda h, p='': f'<div class="sec-head"><h2>{h}</h2>' + (f'<p>{p}</p>' if p else '') + '</div>'


# ------------------------------------------------------------------ new page: Produktionshelfer-Kosten
CALC = '''<section class="band" id="rechner"><div class="wrap">
  <h2>Rechner: Was kostet Ihre Stelle?</h2>
  <div class="calc"><label for="pk-lohn">Stundenlohn brutto</label><div class="calc-in"><input id="pk-lohn" type="range" min="13.9" max="25" step="0.01" value="15.33" style="--p:13%"><output id="pk-lohnv">15,33&nbsp;€</output></div>
  <div class="calc-row"><div><label for="pk-h">Wochenstunden</label><div class="calc-n"><button type="button" data-t="pk-h" data-d="-1" aria-label="Weniger">−</button><input id="pk-h" type="number" min="10" max="48" value="40" inputmode="numeric"><button type="button" data-t="pk-h" data-d="1" aria-label="Mehr">+</button></div></div><div><label for="pk-u">Urlaubstage</label><div class="calc-n"><button type="button" data-t="pk-u" data-d="-1" aria-label="Weniger">−</button><input id="pk-u" type="number" min="20" max="36" value="28" inputmode="numeric"><button type="button" data-t="pk-u" data-d="1" aria-label="Mehr">+</button></div></div><div><span class="calc-lab" id="pk-shl">Schichten pro Tag</span><div class="calc-seg" role="radiogroup" aria-labelledby="pk-shl"><button type="button" role="radio" aria-checked="true" data-s="1">1</button><button type="button" role="radio" aria-checked="false" data-s="2">2</button><button type="button" role="radio" aria-checked="false" data-s="3">3</button></div></div><div><label for="pk-za">Zeitarbeit, € pro Stunde</label><div class="calc-n"><button type="button" data-t="pk-za" data-d="-1" aria-label="Weniger">−</button><input id="pk-za" type="number" min="15" max="60" value="30" inputmode="numeric"><button type="button" data-t="pk-za" data-d="1" aria-label="Mehr">+</button></div></div></div></div>
  <div class="nums"><div><b id="pk-m">3.242&nbsp;€</b><span id="pk-ml">kostet die Stelle im Monat, mit rund 22&nbsp;% Arbeitgeberanteilen</span></div><div><b id="pk-ph">23,33&nbsp;€</b><span>kostet jede tatsächlich gearbeitete Stunde</span></div><div><b id="pk-r">2.269&nbsp;€</b><span>zahlen Sie uns höchstens im Monat, alles inklusive</span></div></div>
  <p class="note">Dieselben Stunden über Zeitarbeit: <b id="pk-zm">4.168&nbsp;€</b> im Monat. Annahmen: 22&nbsp;% Arbeitgeberanteile, 9 Feiertage an Werktagen (Baden-Württemberg 2026), 14,6 Krankheitstage (Durchschnitt 2025), ohne Urlaubs- und Weihnachtsgeld. <a class="calc-cta" href="#kontakt">Genaue Zahl für Ihre Aufgabe holen →</a></p>
</div></section>
<script>(function(){var r=document.getElementById("pk-lohn");if(!r)return;var sh=1,nf=new Intl.NumberFormat("de-DE",{style:"currency",currency:"EUR",maximumFractionDigits:0}),nf2=new Intl.NumberFormat("de-DE",{style:"currency",currency:"EUR",minimumFractionDigits:2,maximumFractionDigits:2});function v(id,a,b,d){var e=document.getElementById(id),x=parseFloat(e.value);if(isNaN(x))x=d;return Math.max(a,Math.min(b,x))}function u(){var l=+r.value,h=v("pk-h",10,48,40),ur=v("pk-u",20,36,28),za=v("pk-za",15,60,30),m=l*h*52/12*1.22,y=m*12,wh=h*52-(ur+9+14.6)*h/5,ph=y/wh;document.getElementById("pk-lohnv").textContent=nf2.format(l);document.getElementById("pk-m").textContent=nf.format(m*sh);document.getElementById("pk-ml").textContent=sh>1?"kosten "+sh+" Stellen im Monat, mit rund 22 % Arbeitgeberanteilen":"kostet die Stelle im Monat, mit rund 22 % Arbeitgeberanteilen";document.getElementById("pk-ph").textContent=nf2.format(ph);document.getElementById("pk-r").textContent=nf.format(m*sh*.7);document.getElementById("pk-zm").textContent=nf.format(wh/12*za*sh);r.style.setProperty("--p",((l-13.9)/11.1*100)+"%")}r.addEventListener("input",u);["pk-h","pk-u","pk-za"].forEach(function(id){var e=document.getElementById(id);e.addEventListener("input",u);e.addEventListener("change",function(){var a=+e.min,b=+e.max;e.value=Math.max(a,Math.min(b,parseInt(e.value,10)||a));u()})});document.querySelectorAll("#rechner .calc-n button").forEach(function(b){b.addEventListener("click",function(){var e=document.getElementById(b.dataset.t);e.value=Math.max(+e.min,Math.min(+e.max,(parseInt(e.value,10)||0)+(+b.dataset.d)));u()})});document.querySelectorAll("#rechner .calc-seg button").forEach(function(b){b.addEventListener("click",function(){sh=+b.dataset.s;document.querySelectorAll("#rechner .calc-seg button").forEach(function(o){o.setAttribute("aria-checked",o===b?"true":"false")});u()})});u();})();</script>'''

def kosten_page(DT):
    detail = sec(head('Die Rechnung im Detail.', 'Beispiel für eine Vollzeitstelle in einer Schicht, mit dem mittleren Stundenlohn aus 3.164 Stellenanzeigen mit Lohnangabe.')
        + DT(['Posten', 'Betrag'], [
            ['Stundenlohn brutto, Median der Anzeigen', '15,33&nbsp;€'],
            ['Bruttolohn im Monat, 40 Stunden pro Woche', '2.657&nbsp;€'],
            ['Arbeitgeberanteile, rund 22&nbsp;%', '585&nbsp;€'],
            ['Kosten im Monat', '3.242&nbsp;€'],
            ['Kosten im Jahr', '38.900&nbsp;€'],
            ['Tatsächlich gearbeitete Stunden im Jahr', 'rund 1.667'],
            ['Kosten je gearbeiteter Stunde', 'rund 23,30&nbsp;€']])
        + prose('<p class="src">Gearbeitete Stunden: 2.080 Stunden im Jahr abzüglich 28 Urlaubstage, 9 Feiertage an Werktagen (Baden-Württemberg 2026) und 14,6 Krankheitstage (Durchschnitt aller Arbeitnehmer 2025). Urlaubs- und Weihnachtsgeld sind nicht eingerechnet.</p>'))
    nebenkosten = sec(head('Die Lohnnebenkosten 2026.', 'Diese Anteile zahlt der Arbeitgeber zusätzlich zum Bruttolohn.')
        + DT(['Versicherung', 'Arbeitgeberanteil 2026'], [
            ['Rentenversicherung', '9,3&nbsp;%'],
            ['Krankenversicherung', '7,3&nbsp;% plus die Hälfte des Zusatzbeitrags (im Schnitt 2,9&nbsp;%, also 1,45&nbsp;%)'],
            ['Pflegeversicherung', '1,8&nbsp;% (in Sachsen 1,3&nbsp;%)'],
            ['Arbeitslosenversicherung', '1,3&nbsp;%'],
            ['Insolvenzgeldumlage', '0,15&nbsp;%'],
            ['Umlagen U1 und U2, Berufsgenossenschaft', 'je nach Krankenkasse, Betriebsgröße und Branche'],
            ['Summe', 'rund 21,3&nbsp;% plus Umlagen und Unfallversicherung']])
        + prose('<p>Für die Rechnung auf dieser Seite nehmen wir 22&nbsp;%. Liegen Ihre Umlagen und Ihr Beitrag zur Berufsgenossenschaft höher, steigt der Wert entsprechend.</p>'), soft=True)
    zeitarbeit = sec(prose(
        '<h2>Was Zeitarbeit kostet.</h2>',
        '<p>Über Zeitarbeit zahlen Sie keinen Lohn, sondern den Verrechnungssatz des Verleihers für jede geleistete Stunde. Darin stecken Lohn und Lohnnebenkosten der Leiharbeitskraft, ihr Urlaub und ihre Krankheitstage, die Verwaltung und die Marge des Verleihers. Wie hoch Ihr Satz ist, steht in Ihrem Angebot.</p>',
        ul(['<b>Untergrenze:</b> In der untersten Entgeltgruppe des Tarifvertrags DGB/GVP verdienen Leiharbeitskräfte seit 1. September 2026 mindestens 15,33&nbsp;€ pro Stunde. Zum 1. April 2027 steigen die Tariflöhne um weitere 3,5&nbsp;%.',
            '<b>Branchenzuschläge:</b> In vielen Branchen, etwa in der Metall- und Elektroindustrie, steigt der Lohn mit der Dauer des Einsatzes. Das erhöht auch den Verrechnungssatz.',
            '<b>Equal Pay und Höchstdauer:</b> Nach neun Monaten gilt grundsätzlich der gleiche Lohn wie für Ihre Stammbelegschaft, nach 18 Monaten endet die Überlassung derselben Person. Tarifverträge können davon abweichen.']),
        '<p>Ein Rechenbeispiel: Bei 30&nbsp;€ Verrechnungssatz kosten die rund 1.667 Stunden, die eine eigene Vollzeitkraft im Jahr tatsächlich arbeitet, rund 50.000&nbsp;€, also rund 4.170&nbsp;€ im Monat. Ihren Satz können Sie oben im Rechner eintragen. <a href="/zeitarbeit-alternative-produktion/">Zeitarbeit und Roboter im Vergleich</a></p>'))
    versteckt = sec(prose(
        '<h2>Was in keiner Lohnabrechnung steht.</h2>',
        ul(['<b>Suchen:</b> Anzeigen, Gespräche, Absagen. Jede dritte Helferanzeige in der Jobbörse der Bundesagentur ist seit über drei Monaten online. <a href="/produktionshelfer-deutschland/">Die Zahlen</a>',
            '<b>Einarbeiten:</b> Wer neue Leute anlernt, fehlt in der Zeit an der Linie.',
            '<b>Fluktuation:</b> Geht jemand nach wenigen Wochen, beginnt alles von vorn.',
            '<b>Zuschläge:</b> Für Nachtarbeit schreibt das Arbeitszeitgesetz einen angemessenen Zuschlag oder freie Tage vor. Tarifverträge regeln oft auch Wochenende und Feiertage.',
            '<b>Ausfälle:</b> Fehlt jemand kurzfristig, steht die Station, oder andere machen Überstunden.'])), soft=True)
    schichten = sec(head('Zwei oder drei Schichten: so viele Stellen braucht ein Arbeitsplatz.', 'Jede Schicht ist eine eigene Stelle. Soll ein Arbeitsplatz rund um die Uhr laufen, sind das 8.736 Stunden im Jahr. Bei rund 1.667 gearbeiteten Stunden je Vollzeitkraft brauchen Sie dafür gut fünf Vollzeitstellen.')
        + DTP(['Betrieb', 'Stellen', 'Kosten im Monat', 'Kosten im Jahr'], [
            ['1 Schicht, Montag bis Freitag', '1', '3.242&nbsp;€', '38.900&nbsp;€'],
            ['2 Schichten, Montag bis Freitag', '2', '6.483&nbsp;€', '77.800&nbsp;€'],
            ['3 Schichten, Montag bis Freitag', '3', '9.725&nbsp;€ plus Nachtzuschläge', '116.700&nbsp;€ plus Zuschläge'],
            ['Rund um die Uhr, 7 Tage, wo erlaubt', 'gut 5', 'rund 17.000&nbsp;€ plus Zuschläge', 'rund 204.000&nbsp;€ plus Zuschläge']]))
    roboter = sec(prose(
        '<h2>Und ein Roboter für dieselbe Aufgabe?</h2>',
        '<p>Bei uns gibt es keine Investition. Sie zahlen eine feste Monatsgebühr, immer unter 70&nbsp;% dessen, was die Stelle Sie heute kostet, und erst, wenn der Roboter zuverlässig läuft. Bei 3.242&nbsp;€ sind das höchstens rund 2.270&nbsp;€ im Monat, Wartung, Reparatur und Fernbetreuung inklusive. Nachts und am Wochenende ohne Zuschläge.</p>',
        '<p>Das passt für wiederkehrende Handgriffe mit leichten Teilen bis etwa 1 bis 2&nbsp;kg: <a href="/kartons-aufrichten-automatisieren/">Kartons aufrichten</a>, <a href="/verpacken-automatisieren/">Verpacken</a>, <a href="/kommissionieren-automatisieren/">Kommissionieren</a> und <a href="/pick-and-place-automatisieren/">Teile umsetzen</a>. Was ein gekaufter Roboter kostet, steht <a href="/roboter-kosten/">hier</a>, wie Mieten funktioniert, <a href="/roboter-mieten/">hier</a>.</p>',
        '<p class="src">Quellen: Mindestlohn laut Bundesregierung, Tariflöhne laut Entgelttarifvertrag DGB/GVP, Beitragssätze 2026 laut Deutscher Rentenversicherung und Krankenkassen, Krankheitstage laut Statistischem Bundesamt (2025: 14,6 Arbeitstage), Stundenlohn aus unserer Auswertung der Jobbörse der Bundesagentur für Arbeit vom 26. November 2026. Stand: 29. November 2026. Diese Seite ist keine Lohn-, Steuer- oder Rechtsberatung.</p>'), soft=True)
    return CALC + detail + nebenkosten + zeitarbeit + versteckt + schichten + roboter


KOSTEN_FAQ = [
    ('Was kostet ein Produktionshelfer pro Stunde?', 'Brutto rund 15,33&nbsp;€, das ist der Median aus 3.164 Stellenanzeigen mit Lohnangabe. Mit rund 22&nbsp;% Arbeitgeberanteilen sind es rund 18,70&nbsp;€ je bezahlter Stunde. Weil Urlaub, Feiertage und Krankheit mitbezahlt werden, kostet jede tatsächlich gearbeitete Stunde rund 23&nbsp;€.'),
    ('Was kostet ein Produktionshelfer im Monat?', 'Bei Vollzeit in einer Schicht rund 3.240&nbsp;€: 2.657&nbsp;€ brutto plus rund 585&nbsp;€ Arbeitgeberanteile. Im Jahr sind das rund 38.900&nbsp;€, ohne Urlaubs- und Weihnachtsgeld.'),
    ('Was verdient ein Produktionshelfer 2026?', 'In den Stellenanzeigen der Bundesagentur für Arbeit liegt der mittlere Stundenlohn bei 15,33&nbsp;€, in Baden-Württemberg bei 15,50&nbsp;€. Bei 40 Stunden pro Woche sind das rund 2.660&nbsp;€ brutto im Monat. <a href="/produktionshelfer-deutschland/">Alle Zahlen nach Bundesland</a>'),
    ('Was kostet ein Produktionshelfer über Zeitarbeit?', 'Sie zahlen den Verrechnungssatz des Verleihers für jede geleistete Stunde. Er deckt Lohn, Nebenkosten, Ausfallzeiten, Verwaltung und Marge. Die Leiharbeitskraft verdient in der untersten Tarifgruppe seit 1. September 2026 mindestens 15,33&nbsp;€ pro Stunde. Bei 30&nbsp;€ Verrechnungssatz kosten 160 Stunden 4.800&nbsp;€ im Monat.'),
    ('Wie hoch ist der Mindestlohn 2026 und 2027?', 'Seit 1. Januar 2026 beträgt der gesetzliche Mindestlohn 13,90&nbsp;€ pro Stunde, ab 1. Januar 2027 sind es 14,60&nbsp;€. Die unterste Tarifstufe in der Zeitarbeit liegt darüber.'),
    ('Wie hoch sind die Lohnnebenkosten 2026?', 'Fest sind rund 21,3&nbsp;%: Rentenversicherung 9,3&nbsp;%, Krankenversicherung 7,3&nbsp;% plus halber Zusatzbeitrag, Pflegeversicherung 1,8&nbsp;%, Arbeitslosenversicherung 1,3&nbsp;%, Insolvenzgeldumlage 0,15&nbsp;%. Dazu kommen Umlagen und die Berufsgenossenschaft, je nach Betrieb.'),
    ('Wie viele Stellen braucht ein Arbeitsplatz rund um die Uhr?', 'Gut fünf Vollzeitstellen. Ein Jahr hat 8.736 Stunden, eine Vollzeitkraft arbeitet nach Urlaub, Feiertagen und Krankheit rund 1.667 davon.'),
    ('Was ist günstiger: Festanstellung, Zeitarbeit oder Roboter?', 'Für dieselben Stunden ist die Festanstellung meist günstiger als Zeitarbeit, aber Sie müssen die Leute finden und halten. Für wiederkehrende Handgriffe mit leichten Teilen kostet unser Roboter immer unter 70&nbsp;% dessen, was die Stelle heute kostet, ohne Investition. <a href="/roboter-kosten/">Roboter kaufen oder mieten?</a>'),
]


# ------------------------------------------------------------------ upgrades of existing pages
def karton_extra(DT):
    vergleich = sec(head('Vier Wege, Kartons aufzurichten.', 'Welcher passt, hängt an drei Fragen: Wie viele Kartons am Tag, wie viele Formate, und wer befüllt und verschließt sie danach?')
        + DTP(['', 'Von Hand', 'Manuelle Aufrichthilfe', 'Kartonaufrichter, vollautomatisch', 'KI-Roboter'], [
            ['Tempo', '100 Kartons kosten ein bis zwei Stunden', 'schneller und ergonomischer als von Hand', 'laut Herstellern bis rund 25 Kartons pro Minute', 'langsamer als die Maschine, den Takt messen wir an Ihrer Linie'],
            ['Formatwechsel', 'sofort', 'einstellen je Format', 'umrüsten je Format', 'kurz vormachen'],
            ['Investition', 'keine', 'oft unter 1.000&nbsp;€', 'ab etwa 15.000 bis 20.000&nbsp;€, dazu Fördertechnik', 'keine, feste Monatsgebühr'],
            ['Befüllen und Verschließen', 'von Hand', 'von Hand', 'weitere Maschinen oder Hände', 'kann zur Aufgabe dazugehören'],
            ['Passt bei', 'bis etwa 100 Kartons am Tag', 'kleinen Mengen und wenigen Formaten', 'einem Format in großer Menge', 'vielen Formaten und Mengen, für die heute ein Helfer faltet']])
        + '<div class="sec-head" style="margin-top:44px"><p><b>Die Faustregel:</b> Bis etwa 100 Kartons am Tag reichen Hände oder eine Aufrichthilfe. Läuft ein Format in großer Menge, nehmen Sie einen Kartonaufrichter. Wechseln die Formate oft und faltet heute ein Mensch, rechnet sich der Roboter.</p></div>', sid='vergleich')
    vollzeit = sec(prose(
        '<h2>Ab wann Kartons aufrichten ein Vollzeitjob ist.</h2>',
        '<p>Von Hand braucht jeder Karton mehrere Handgriffe: aufklappen, in Form bringen, vier Bodenlaschen einschlagen, den Boden verkleben. Bei 100 Kartons am Tag summiert sich das auf ein bis zwei Stunden. Bei 400 Kartons ist es eine volle Schicht.</p>',
        '<p>Genau dort liegt die Lücke: zu viel, um es nebenbei zu erledigen, und zu wenig oder zu unterschiedlich für einen Kartonaufrichter. In diesem Bereich steht heute meist ein Helfer am Packtisch. Was so eine Stelle kostet, steht in unserer <a href="/produktionshelfer-kosten/">Rechnung für 2026</a>.</p>'), soft=True)
    maschine = sec(prose(
        '<h2>Was ein Kartonaufrichter kostet und was er nicht kann.</h2>',
        '<p>Manuelle Aufrichthilfen gibt es oft für unter 1.000&nbsp;€. Vollautomatische Kartonaufrichter beginnen bei etwa 15.000 bis 20.000&nbsp;€ und brauchen meist Fördertechnik, um in die Linie zu passen. Dafür schaffen sie bei einem Format sehr viele Kartons pro Minute. Drei Grenzen sollten Sie kennen:</p>',
        ul(['Jedes neue Format heißt umrüsten. Bei vielen Formaten am Tag steht die Maschine öfter, als sie läuft.',
            'Die Maschine richtet nur auf. Befüllen und Verschließen erledigen weitere Maschinen oder Menschen.',
            'Sie investieren vorab, auch wenn die Auslastung später sinkt.'])))
    ablauf = sec(prose(
        '<h2>So richtet der Roboter einen Karton auf.</h2>',
        ol(['Er greift den flachen Zuschnitt vom Stapel.',
            'Zwei Arme falten ihn auf und halten ihn in Form.',
            'Er schlägt die Bodenlaschen ein und verschließt den Boden, zum Beispiel an einem Klebebandabroller an der Station.',
            'Gehört es zur Aufgabe, befüllt er den Karton und schließt den Deckel.']),
        '<p>Kameras sehen dabei, wie sich die Pappe verhält. Gibt ein Zuschnitt nach oder liegt er schief, greift der Roboter nach, statt daneben zu greifen. Ein neues Format zeigt Ihr Team ihm ein paar Mal vor.</p>',
        '<p class="src">Richtwerte aus Hersteller- und Fachangaben, Stand November 2026. Ob Ihre Kartons passen, prüfen wir kostenlos an Ihren Zuschnitten. Verwandt: <a href="/verpacken-automatisieren/">Verpacken automatisieren</a>, <a href="/konfektionierung-automatisieren/">Konfektionierung</a>.</p>'), soft=True)
    return vergleich + vollzeit + maschine + ablauf


KARTON_FAQ = [
    ('Ab welcher Menge lohnt sich ein Kartonaufrichter?', 'Wenn ein Format in großer Menge durchläuft und selten gewechselt wird. Bei vielen Formaten und kleinen Losen frisst das Umrüsten den Vorteil auf.'),
    ('Ist der Roboter so schnell wie ein Kartonaufrichter?', 'Nein. Bei einem einzigen Format in großer Menge ist die Maschine schneller. Der Roboter ist dort im Vorteil, wo Formate wechseln und heute ein Mensch faltet.'),
    ('Was kostet ein Kartonaufrichter?', 'Manuelle Aufrichthilfen oft unter 1.000&nbsp;€, vollautomatische Kartonaufrichter ab etwa 15.000 bis 20.000&nbsp;€ plus Fördertechnik. Bei uns gibt es keine Investition, sondern eine Monatsgebühr ab Betriebsstart.'),
    ('Welche Kartonformate gehen?', 'Das prüfen wir in der kostenlosen Demo an Ihren Kartons. Danach wissen Sie, ob es geht und was es kostet.'),
    ('Kann der Roboter die Kartons auch befüllen und verschließen?', 'Ja. Aufrichten, Befüllen und Verschließen können an derselben Station zu einer Aufgabe gehören, die er lernt.'),
    ('Kann der Roboter auch Faltschachteln aufrichten?', 'Das prüfen wir in der kostenlosen Demo an Ihren Zuschnitten.'),
    ('Brauchen wir einen Kartonaufrichter dazu?', 'Nein. Der Roboter arbeitet mit Ihren Zuschnitten an Ihrer Linie.'),
    ('Was kostet der Roboter?', PRICE),
]


def verpacken_extra(DT):
    typen = sec(head('Welcher Verpackungsroboter wofür.', 'Vier Arten von Robotern packen heute. Entscheidend ist, wie gleich Ihre Produkte sind und wie oft sie wechseln.')
        + DTP(['', 'Delta-Roboter', 'Roboterzelle', 'Cobot', 'KI-Roboter'], [
            ['Stärke', 'sehr hohe Takte am Band', 'große Stückzahlen, auch schwere Teile', 'arbeitet neben Menschen, einfache Abläufe', 'Teile liegen jedes Mal anders, Varianten wechseln'],
            ['Teile', 'leicht, vom Band, oft per Kamera erkannt', 'meist fest positioniert', 'meist fest positioniert', 'lose und unterschiedlich ausgerichtet, auch aus dem Behälter'],
            ['Neue Variante', 'Programm und Formatteile', 'Programm, oft neue Vorrichtung', 'Programm, oft durch eigene Leute', 'kurz vormachen'],
            ['Investition', 'hoch', 'hoch, oft sechsstellig', 'mittel, plus Integration', 'keine, feste Monatsgebühr'],
            ['Typisch für', 'Lebensmittel, Pharma, Hochleistungslinien', 'Endverpackung und Palettieren großer Mengen', 'einfaches Einlegen und Umsetzen', 'den Packtisch, an dem heute ein Helfer steht']]))
    stufen = sec(prose(
        '<h2>Primär, sekundär, tertiär: wo der Roboter ansetzt.</h2>',
        '<p><b>Primärverpackung</b> umschließt das Produkt direkt: Beutel, Blister, Schalen. Hier arbeiten meist Spezialmaschinen, oft unter Hygieneauflagen.</p>',
        '<p><b>Sekundärverpackung</b> fasst Produkte zusammen: in Faltschachteln, Kartons und Trays. Hier steckt die meiste Handarbeit, und hier setzen wir an.</p>',
        '<p><b>Tertiärverpackung</b> heißt Kartons auf Paletten. Dafür gibt es Palettierroboter. Schwere Lasten über mehrere Lagen sind nicht unser Feld.</p>'), soft=True)
    aufgaben = sec(prose(
        '<h2>Typische Aufgaben am Packtisch.</h2>',
        ul(['Produkte vom Band oder aus dem Behälter greifen und in Trays oder Kartons legen.',
            'Sets und Bundles aus mehreren Teilen zusammenstellen.',
            'Beipackzettel oder Zubehörbeutel beilegen.',
            'Großgebinde in kleinere Gebinde umpacken.',
            'Displays bestücken.',
            'Kartons aufrichten, befüllen und schließen. <a href="/kartons-aufrichten-automatisieren/">Mehr dazu</a>']),
        '<p>Sets, Displays und Umpacken haben wir auf einer eigenen Seite beschrieben: <a href="/konfektionierung-automatisieren/">Konfektionierung automatisieren</a>.</p>'))
    check = sec(prose(
        '<h2>Passt Ihre Verpackungsaufgabe? Die Checkliste.</h2>',
        ul(['Die Teile wiegen bis etwa 1 bis 2&nbsp;kg.',
            'Ein Zweifingergreifer kann sie fassen.',
            'Die Aufgabe passt auf einen Arbeitsplatz von rund einem Quadratmeter.',
            'Ihr Takt liegt nicht im Sekundenbereich.',
            'Die Teile liegen jedes Mal anders, oder die Varianten wechseln.',
            'Heute macht es ein Mensch, und die Stelle ist schwer zu besetzen.']),
        '<p>Treffen die meisten Punkte zu, lohnt sich die kostenlose Demo. <a href="/was-kann-der-roboter/">Alle Eckdaten und Grenzen</a></p>',
        '<h2 style="margin-top:44px">Was es kostet.</h2>',
        '<p>Eine Roboterzelle für das Verpacken kostet schnell sechsstellig, bevor das erste Teil im Karton liegt. Bei uns gibt es keine Investition: eine feste Monatsgebühr, immer unter 70&nbsp;% dessen, was die Stelle Sie heute kostet, und erst, wenn der Roboter zuverlässig läuft. <a href="/roboter-kosten/">Was ein Roboter kostet</a> · <a href="/produktionshelfer-kosten/">Was die Stelle kostet</a></p>'), soft=True)
    return typen + stufen + aufgaben + check


VERPACKEN_FAQ = [
    ('Wie schnell verpackt der Roboter?', 'Langsamer als eine Hochleistungslinie mit Delta-Robotern. Seine Stärke sind wechselnde Teile und Formate. Den Takt messen wir im Training an Ihrer Linie, und Sie zahlen erst, wenn er passt.'),
    ('Kann der Roboter palettieren?', 'Nein. Schwere Kartons über mehrere Lagen sind die Aufgabe eines Palettierroboters. Unser Roboter ist für leichte Teile bis etwa 1 bis 2&nbsp;kg gebaut.'),
    ('Welche Verpackungen gehen?', 'Kartons, Faltschachteln und Trays. Beutel und Folien prüfen wir im Einzelfall in der kostenlosen Demo.'),
]


def mieten_extra(DT):
    modelle = sec(head('Vier Wege, einen Roboter zu mieten.', 'Hinter „Roboter mieten“ stecken sehr verschiedene Angebote. Der Unterschied liegt darin, was Sie bekommen: eine Maschine oder eine erledigte Aufgabe.')
        + DTP(['', 'Kurzzeitmiete', 'Leasing und Mietkauf', 'Miete mit Service', 'Robotics as a Service'], [
            ['Wofür', 'Messe, Event, Test', 'Kauf in Raten', 'Roboter auf Zeit', 'erledigte Aufgabe statt Maschine'],
            ['Sie zahlen', 'pro Tag oder Woche', 'feste Rate, am Ende oft Übernahme', 'Monatsmiete', 'Monatsgebühr oder Preis pro Stunde oder Teil'],
            ['Integration und Programmierung', 'Ihre Sache', 'Ihre Sache', 'teils enthalten', 'enthalten'],
            ['Störungen und Wartung', 'Ihre Sache', 'Ihre Sache', 'oft enthalten', 'enthalten'],
            ['Wenn es nicht klappt', 'kurze Bindung', 'Risiko bei Ihnen', 'Risiko meist bei Ihnen', 'je nach Vertrag beim Anbieter']])
        + '<div class="sec-head" style="margin-top:44px"><p>Bei uns ist das Risiko klar geregelt: Die Gebühr startet erst, wenn der Roboter Ihre Aufgabe zuverlässig erledigt. <a href="/robotics-as-a-service/">Robotics as a Service erklärt</a></p></div>')
    kosten = sec(prose(
        '<h2>Was kostet es, einen Roboter zu mieten?</h2>',
        '<p>Reine Robotermiete beginnt am Markt bei rund 1.000&nbsp;€ im Monat für einen kleinen Roboterarm. Das ist aber nur die Maschine. Greifer, Kameras, Sicherheitstechnik, Integration und Programmierung kommen je nach Anbieter dazu, und genau diese Posten machen beim Kauf oft mehr als die Hälfte der Kosten aus.</p>',
        '<p>Vergleichen Sie deshalb nicht Mietpreise, sondern die Kosten für die erledigte Aufgabe. Bei uns ist das eine feste Monatsgebühr, immer unter 70&nbsp;% dessen, was die Stelle Sie heute kostet, alles inklusive.</p>')
        + DT(['Rechenbeispiel, eine Schicht', 'pro Monat'], [
            ['Helferstelle heute, mit Arbeitgeberanteilen', '3.242&nbsp;€'],
            ['Unsere Gebühr höchstens', '2.269&nbsp;€'],
            ['Ihre Ersparnis mindestens', '973&nbsp;€'],
            ['Ersparnis im Jahr mindestens', '11.670&nbsp;€']])
        + prose('<p class="src"><a href="/produktionshelfer-kosten/">So rechnen wir die Kosten einer Helferstelle</a></p>'), soft=True)
    regel = sec(head('Mieten oder kaufen? Die Faustregel.')
        + DT(['Ihre Lage', 'Besser'], [
            ['Eine Aufgabe, die sich nie ändert, große Stückzahl, eigene Robotik-Leute', 'Kaufen'],
            ['Wechselnde Varianten und kleine Lose', 'Mieten mit Service oder RaaS'],
            ['Unklar, ob die Aufgabe automatisierbar ist', 'RaaS mit Zahlung erst im Betrieb'],
            ['Kein Investitionsbudget, Liquidität schonen', 'Mieten oder RaaS'],
            ['Bedarf nur für ein paar Wochen', 'Kurzzeitmiete oder Zeitarbeit']]))
    vertrag = sec(prose(
        '<h2>Checkliste für den Mietvertrag.</h2>',
        ul(['<b>Laufzeit und Kündigung:</b> Wie lange sind Sie gebunden, und wie kommen Sie raus?',
            '<b>Leistungsumfang:</b> Sind Integration, Greifer, Kameras, Sicherheitstechnik und Software-Updates enthalten?',
            '<b>Störungen:</b> Wer hilft wie schnell, aus der Ferne und vor Ort?',
            '<b>Stillstand:</b> Zahlen Sie weiter, wenn der Roboter steht?',
            '<b>Neue Varianten:</b> Kostet Umprogrammieren oder Nachtrainieren extra?',
            '<b>Sicherheit:</b> Wer kümmert sich um CE-Konformität und Gefährdungsbeurteilung?',
            '<b>Haftung und Versicherung:</b> Wer haftet für Schäden an Teilen, Anlage und Personen?',
            '<b>Daten:</b> Wofür darf der Anbieter Aufnahmen und Betriebsdaten nutzen?',
            '<b>Rückbau:</b> Wer baut am Ende ab, und was kostet das?']),
        '<h2 style="margin-top:44px">Steuer und Bilanz.</h2>',
        '<p>Mietraten sind laufende Betriebsausgaben. Nach HGB erscheint ein gemieteter Roboter in der Regel nicht als Anlagevermögen in Ihrer Bilanz. Wer nach IFRS bilanziert, behandelt Mietverträge oft anders. Was das für Sie heißt, klärt Ihr Steuerberater.</p>'), soft=True)
    return modelle + kosten + regel + vertrag


MIETEN_FAQ = [
    ('Was kostet ein Cobot zur Miete?', 'Reine Miete für einen kleinen Roboterarm beginnt am Markt bei rund 1.000&nbsp;€ im Monat, ohne Integration und Programmierung. Bei uns zahlen Sie für die erledigte Aufgabe: eine Monatsgebühr unter 70&nbsp;% der heutigen Stellenkosten, alles inklusive.'),
    ('Kann man einen Roboter auch kurzfristig mieten?', 'Für Messen und Tests gibt es Kurzzeitmieten. In der Produktion braucht ein Roboter Installation und Training an Ihrer Linie, deshalb lohnt sich Miete dort über Monate, nicht Tage. Für akute Engpässe ist Zeitarbeit schneller.'),
    ('Ist Roboter mieten eine Alternative zur Zeitarbeit?', 'Für wiederkehrende Handgriffe mit leichten Teilen ja: feste Monatsgebühr statt Stundensatz, und der Roboter bleibt. <a href="/zeitarbeit-alternative-produktion/">Der Vergleich</a>'),
]


def kosten_roboter_extra(DT):
    preise = sec(head('Roboterpreise 2026 im Überblick.', 'Richtwerte aus Herstellerangaben und Marktübersichten. Ihr Angebot hängt von Traglast, Reichweite und Anwendung ab.')
        + DTP(['Was', 'Typische Spanne', 'Hinweis'], [
            ['Cobot, Arm mit Steuerung', '20.000 bis 50.000&nbsp;€', 'je nach Traglast und Reichweite'],
            ['Kleiner Industrieroboter, Arm mit Steuerung', '25.000 bis 45.000&nbsp;€', 'braucht in der Regel eine Schutzumhausung'],
            ['Gebrauchter Industrieroboter', 'ab wenigen tausend Euro', 'Integration und Sicherheit kosten trotzdem'],
            ['Greifer', 'einige hundert bis mehrere tausend Euro', 'je nach Teil und Technik'],
            ['Kameras und Bildverarbeitung', 'mehrere tausend Euro plus Einrichtung', 'nötig, wenn Teile nicht fest liegen'],
            ['Integration, Programmierung, Sicherheit', 'oft so viel wie die Hardware oder mehr', 'bei jeder neuen Variante erneut'],
            ['Fertige Roboterzelle', 'oft 100.000 bis 200.000&nbsp;€ und mehr', 'je nach Umfang und Peripherie']]))
    halbe = sec(prose(
        '<h2>Warum der Arm nur die halbe Rechnung ist.</h2>',
        '<p>Ein Roboterarm allein bewegt kein Teil. Er braucht einen Greifer, der zu Ihrem Teil passt, oft Kameras, damit er sieht, wo das Teil liegt, Sicherheitstechnik, damit niemand verletzt wird, und jemanden, der alles zusammenbaut und programmiert. Diese Integration kostet oft so viel wie die Hardware, bei komplexen Aufgaben mehr.</p>',
        '<p>Und sie ist nicht einmalig: Jede neue Variante, jedes neue Teil und jede neue Verpackung heißt bei einem klassischen Roboter neu programmieren, oft mit neuen Vorrichtungen.</p>'), soft=True)
    amort = sec(head('Wann sich ein Roboter amortisiert.', 'Die einfache Rechnung: Investition geteilt durch die monatliche Ersparnis. Beispiel: Eine Roboterzelle für 120.000&nbsp;€ übernimmt eine Helferstelle, die mit Arbeitgeberanteilen 3.242&nbsp;€ im Monat kostet.')
        + DTP(['Betrieb', 'Ersparnis pro Monat', 'Amortisation'], [
            ['1 Schicht', '3.242&nbsp;€', 'rund 37 Monate'],
            ['2 Schichten', '6.483&nbsp;€', 'rund 19 Monate'],
            ['3 Schichten', '9.725&nbsp;€', 'rund 12 Monate']])
        + prose('<p class="src">Vor Wartung, Strom, Umprogrammieren und Ausfällen. Wechseln die Varianten oft, dauert es länger. <a href="/produktionshelfer-kosten/">So rechnen wir die Stellenkosten</a></p>',
                '<p>Bei uns gibt es keine Amortisation abzuwarten: keine Investition, eine Gebühr unter 70&nbsp;% der Stellenkosten ab dem ersten Monat im Betrieb.</p>'))
    laufend = sec(prose(
        '<h2>Laufende Kosten nicht vergessen.</h2>',
        ul(['Wartung und Ersatzteile.', 'Software-Lizenzen und Updates.', 'Umprogrammieren bei neuen Varianten.', 'Jemand im Haus, der sich kümmert, wenn der Roboter steht.', 'Stillstand, wenn niemand da ist.']),
        '<p>Bei uns sind Wartung, Reparatur, Nachtrainieren und Fernbetreuung während Ihrer Produktionszeiten in der Monatsgebühr enthalten. <a href="/roboter-mieten/">Roboter mieten statt kaufen</a></p>'), soft=True)
    return preise + halbe + amort + laufend


ROBOTERKOSTEN_FAQ = [
    ('Was kostet ein Cobot?', 'Als Arm mit Steuerung meist 20.000 bis 50.000&nbsp;€. Mit Greifer, Kameras, Sicherheit und Integration wird daraus schnell ein Vielfaches.'),
    ('Was kostet ein Roboterarm?', 'Ein kleiner Industrieroboter oder Cobot kostet als Arm mit Steuerung meist 20.000 bis 50.000&nbsp;€, gebraucht ab wenigen tausend Euro. Einsatzbereit ist er damit noch nicht.'),
    ('Was kostet eine Roboterzelle?', 'Fertig integriert oft 100.000 bis 200.000&nbsp;€ und mehr, je nach Umfang, Peripherie und Sicherheitstechnik.'),
    ('Wie schnell amortisiert sich ein Roboter?', 'Teilen Sie die Investition durch die monatliche Ersparnis. Eine Zelle für 120.000&nbsp;€, die eine Helferstelle für 3.242&nbsp;€ im Monat ersetzt, braucht in einer Schicht rund 37 Monate, in drei Schichten rund 12 Monate, vor laufenden Kosten.'),
    ('Was kostet ein Roboter im Monat?', 'Reine Robotermiete beginnt am Markt bei rund 1.000&nbsp;€ im Monat, ohne Integration. Bei uns zahlen Sie für die erledigte Aufgabe: unter 70&nbsp;% der heutigen Stellenkosten, alles inklusive. <a href="/roboter-mieten/">Roboter mieten</a>'),
]


def beschickung_extra(DT):
    return (sec(prose(
        '<h2>Was Ihre Maschine mitbringen sollte.</h2>',
        ul(['Ein Signal, wann der Zyklus fertig ist, zum Beispiel über einen digitalen Ausgang.',
            'Eine automatische Tür oder einen Zugang, der ohne Bediener öffnet.',
            'Eine Aufnahme, in die das Teil mit etwas Spiel passt.',
            'Eine Zykluszeit, die dem Roboter Zeit lässt, also nicht nur wenige Sekunden.',
            'Platz für Behälter mit Roh- und Fertigteilen neben der Maschine.']),
        '<p>Fehlt etwas davon, klären wir in der Demo, ob es sich nachrüsten lässt.</p>'), soft=True)
        + sec(prose(
        '<h2>So läuft ein Beladezyklus.</h2>',
        ol(['Kameras erkennen, wie das Rohteil im Behälter liegt.',
            'Der Roboter greift es und legt es in die Aufnahme.',
            'Er gibt den Start frei, die Maschine arbeitet.',
            'Nach dem Zyklus entnimmt er das fertige Teil und setzt es ab.']),
        '<p>Während die Maschine läuft, legt er das nächste Teil bereit. Ihr Mitarbeiter wartet nicht mehr auf das Zyklusende und hat Zeit für Rüsten, Prüfen und die nächste Maschine. Verwandt: <a href="/pick-and-place-automatisieren/">Teile umsetzen</a>, <a href="/bin-picking/">Bin Picking</a>, <a href="/automatisierung-kunststoffverarbeitung/">Kunststoffverarbeitung</a>.</p>')))


BESCHICKUNG_FAQ = [
    ('Geht das mit CNC-Maschinen?', 'Für leichte Teile bis etwa 1 bis 2&nbsp;kg und Aufnahmen mit etwas Spiel oft ja, wenn die Maschine ein Signal für das Zyklusende hat. Schwere Werkstücke und Spannmittel mit sehr engen Toleranzen sind nicht unser Feld.'),
]

UPGRADES = {
    'kartons-aufrichten-automatisieren': dict(
        title='Kartons aufrichten: Hand, Kartonaufrichter oder Roboter?',
        desc='Kartons aufrichten im Vergleich: von Hand, mit Aufrichthilfe, Kartonaufrichter oder KI-Roboter. Tempo, Kosten, Formatwechsel und eine Faustregel.',
        lead='Von Hand kosten 100 Kartons am Tag ein bis zwei Stunden. Ein Kartonaufrichter lohnt sich, wenn tausende Kartons im selben Format laufen. Unser kognitiver Roboter richtet Kartons auf, befüllt und verschließt sie, auch wenn die Größe wechselt.',
        extra=karton_extra, faq=KARTON_FAQ, replace_faq=True),
    'verpacken-automatisieren': dict(
        title='Verpacken mit Roboter: Verpackungsroboter im Vergleich',
        desc='Verpacken automatisieren: Delta-Roboter, Roboterzelle, Cobot oder KI-Roboter? Was zu welchem Produkt passt, was es kostet und wo die Grenzen liegen.',
        extra=verpacken_extra, faq=VERPACKEN_FAQ),
    'roboter-mieten': dict(
        title='Roboter und Roboterarm mieten: Kosten, Modelle (2026)',
        desc='Roboter und Roboterarm mieten statt kaufen: Mietmodelle im Vergleich, was eine Robotermiete wirklich kostet, was in den Vertrag gehört und wann sich Kaufen doch lohnt.',
        extra=mieten_extra, faq=MIETEN_FAQ),
    'roboter-kosten': dict(
        title='Was kostet ein Roboter? Preise und Kosten 2026',
        desc='Was kostet ein Roboter 2026? Cobot ab rund 20.000 €, fertige Roboterzelle oft sechsstellig. Arm, Greifer, Kameras, Integration, Wartung und Amortisation.',
        extra=kosten_roboter_extra, faq=ROBOTERKOSTEN_FAQ),
    'maschinenbeschickung-automatisieren': dict(
        title='Maschinenbeschickung mit Roboter automatisieren',
        desc='Maschinenbeschickung mit Roboter: Teile aus dem Behälter greifen, einlegen und entnehmen. Was die Maschine können muss, wo es passt und was es kostet.',
        extra=beschickung_extra, faq=BESCHICKUNG_FAQ),
}

# ------------------------------------------------------------------ related links (topic clusters)
CLUSTERS = [
    ['produktionshelfer-kosten', 'roboter-kosten', 'roboter-mieten', 'zeitarbeit-alternative-produktion', 'produktionshelfer-gesucht', 'robotics-as-a-service', 'foerderung-automatisierung-baden-wuerttemberg', 'produktionshelfer-deutschland', 'produktionshelfer-baden-wuerttemberg'],
    ['kartons-aufrichten-automatisieren', 'verpacken-automatisieren', 'konfektionierung-automatisieren', 'kommissionieren-automatisieren', 'pick-and-place-automatisieren', 'maschinenbeschickung-automatisieren', 'bin-picking', 'kleine-losgroessen-automatisieren'],
    ['ki-produktionsautomatisierung', 'kognitive-robotik', 'physical-ai-produktion', 'roboter-ohne-programmierung', 'was-kann-der-roboter', 'faq', 'robotik-lexikon'],
    ['automatisierung-stuttgart', 'robotik-reutlingen', 'kognitive-robotik-baden-wuerttemberg', 'robotik-unternehmen-baden-wuerttemberg', 'produktionshelfer-baden-wuerttemberg', 'foerderung-automatisierung-baden-wuerttemberg'],
    ['automatisierung-kunststoffverarbeitung', 'automatisierung-elektronikfertigung', 'maschinenbeschickung-automatisieren', 'konfektionierung-automatisieren', 'kleine-losgroessen-automatisieren'],
]
RELATED = {
    'produktionshelfer-kosten': ['zeitarbeit-alternative-produktion', 'produktionshelfer-gesucht', 'roboter-kosten', 'roboter-mieten', 'produktionshelfer-deutschland', 'produktionshelfer-baden-wuerttemberg', 'was-kann-der-roboter'],
    'kartons-aufrichten-automatisieren': ['verpacken-automatisieren', 'konfektionierung-automatisieren', 'kommissionieren-automatisieren', 'produktionshelfer-kosten', 'roboter-kosten', 'was-kann-der-roboter'],
    'verpacken-automatisieren': ['kartons-aufrichten-automatisieren', 'konfektionierung-automatisieren', 'kommissionieren-automatisieren', 'pick-and-place-automatisieren', 'roboter-kosten', 'produktionshelfer-kosten'],
    'roboter-mieten': ['roboter-kosten', 'robotics-as-a-service', 'produktionshelfer-kosten', 'cobot-oder-ki-roboter', 'foerderung-automatisierung-baden-wuerttemberg', 'was-kann-der-roboter'],
    'roboter-kosten': ['roboter-mieten', 'produktionshelfer-kosten', 'cobot-oder-ki-roboter', 'robotics-as-a-service', 'foerderung-automatisierung-baden-wuerttemberg', 'ki-produktionsautomatisierung'],
    'cobot-oder-ki-roboter': ['roboter-kosten', 'roboter-mieten', 'roboter-ohne-programmierung', 'kognitive-robotik', 'was-kann-der-roboter', 'pick-and-place-automatisieren'],
    'maschinenbeschickung-automatisieren': ['pick-and-place-automatisieren', 'bin-picking', 'automatisierung-kunststoffverarbeitung', 'kleine-losgroessen-automatisieren', 'roboter-kosten', 'was-kann-der-roboter'],
}
CORE = ['produktionshelfer-kosten', 'kartons-aufrichten-automatisieren', 'verpacken-automatisieren', 'roboter-mieten', 'roboter-kosten', 'ki-produktionsautomatisierung']

REDIRECTS = {'kartonaufrichter-oder-roboter': '/kartons-aufrichten-automatisieren/#vergleich'}


def apply(PAGES, VS, CARD, DT):
    # consolidate overlapping pages (the comparison now lives on the main carton page)
    PAGES[:] = [p for p in PAGES if p['slug'] not in REDIRECTS]
    for p in PAGES:
        fix = lambda t: t.replace('/kartonaufrichter-oder-roboter/', '/kartons-aufrichten-automatisieren/#vergleich')
        if 'faq' in p: p['faq'] = [(q, fix(a)) for q, a in p['faq']]
        if p.get('groups'): p['groups'] = [(h, [(q, fix(a)) for q, a in qs]) for h, qs in p['groups']]
        p['extra'] = fix(p.get('extra', ''))

    # new page
    PAGES.append(dict(slug='produktionshelfer-kosten', nav='Was kostet ein Produktionshelfer?',
        title='Was kostet ein Produktionshelfer? Arbeitgeberkosten 2026',
        desc='Ein Produktionshelfer kostet 2026 rund 3.240 € im Monat, jede gearbeitete Stunde rund 23 €. Lohn, Lohnnebenkosten, Ausfallzeiten und Zeitarbeit im Rechner.',
        eyebrow='Personalkosten 2026', h1='Was kostet ein Produktions&shy;helfer? Die Rechnung für 2026.',
        lead='Direkt angestellt rund 3.240&nbsp;€ im Monat: 15,33&nbsp;€ Stundenlohn, 173 Stunden, plus etwa 22&nbsp;% Arbeitgeberanteile. Weil Urlaub, Feiertage und Krankheit mitbezahlt werden, kostet jede tatsächlich gearbeitete Stunde rund 23&nbsp;€. Rechnen Sie Ihre Stelle unten selbst.',
        img='packing', alt='Roboterarme übernehmen Handgriffe an einem Produktionsarbeitsplatz',
        two=False, extra=kosten_page(DT), faq=KOSTEN_FAQ, dated='29. November 2026'))

    by = {p['slug']: p for p in PAGES}
    for slug, u in UPGRADES.items():
        p = by[slug]
        for k in ('title', 'desc', 'lead'):
            if k in u: p[k] = u[k]
        p['extra'] = p.get('extra', '') + u['extra'](DT)
        if u.get('replace_faq'):
            p['faq'] = list(u['faq'])
        else:
            have = {q for q, _ in p['faq']}
            p['faq'] = list(p['faq']) + [qa for qa in u['faq'] if qa[0] not in have]
        p['dated'] = 'November 2026'

    # curated related links instead of a list of every page
    for p in PAGES:
        rel = list(RELATED.get(p['slug'], []))
        if not rel:
            for c in CLUSTERS:
                if p['slug'] in c:
                    rel += [s for s in c if s != p['slug'] and s not in rel]
            rel += [s for s in CORE if s != p['slug'] and s not in rel]
        p['related'] = [s for s in rel if s in by][:7]

    # redirect stubs for consolidated pages (GitHub Pages has no server-side redirects)
    for old, new in REDIRECTS.items():
        os.makedirs(old, exist_ok=True)
        target = 'https://ackermann-robotics.org' + new
        open(f'{old}/index.html', 'w', encoding='utf-8').write(
            '<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8">'
            f'<title>Kartons aufrichten: Kartonaufrichter oder Roboter? | Ackermann Robotics</title>'
            f'<link rel="canonical" href="{target.split("#")[0]}">'
            f'<meta http-equiv="refresh" content="0; url={target}">'
            f'</head><body><p>Diese Seite ist umgezogen: <a href="{new}">Kartons aufrichten: Kartonaufrichter oder Roboter?</a></p></body></html>\n')
