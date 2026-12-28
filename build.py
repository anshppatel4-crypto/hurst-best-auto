#!/usr/bin/env python3
"""Builds the Hurst Best Auto Repair & Tires site (English + Spanish) into ./site.
Change the facts below, run `python3 build.py`, done. No packages needed."""
import hashlib, json
from html import escape as e
from pathlib import Path

# ---------- shop facts: change here, updates everywhere ----------
PREVIEW = True                       # True hides the site from Google. Set False on launch day.
DOMAIN = "https://hurstbestauto.com"
PREVIEW_URL = "https://anshppatel4-crypto.github.io/hurst-best-auto"
NAME = "Hurst Best Auto Repair & Tires"
PHONE = "817-268-2455"
STREET, CITY, ZIP = "236 W Pipeline Rd", "Hurst", "76053"
GEO = (32.8239126, -97.1717286)
PLACE = "ChIJGwqNxNZ-ToYRyyAbfr_Eupg"   # Google place id
HOURS = [(8, 18)] * 5 + [(8, 16), None]  # Monday first, 24h clock, None = closed
# -----------------------------------------------------------------

BASE = PREVIEW_URL if PREVIEW else DOMAIN
OUT = Path(__file__).parent / "site"
TEL = "tel:+1" + PHONE.replace("-", "")
Q = f"{NAME}, {STREET}, {CITY}, TX {ZIP}".replace("&", "%26").replace(",", "%2C").replace(" ", "+")
ROUTE = f"https://www.google.com/maps/dir/?api=1&amp;destination={Q}&amp;destination_place_id={PLACE}"
REVIEWS = f"https://search.google.com/local/reviews?placeid={PLACE}"
clock = lambda h: f"{h % 12 or 12} {'am' if h < 12 else 'pm'}"
ver = lambda f: f"{f}?v={hashlib.md5((OUT / f).read_bytes()).hexdigest()[:8]}"
PHONE_I = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.200 2.450.570 3.570a1 1 0 0 1-.250 1z"/></svg>'

# id, (name en, es), (what en, es), [(sign en, es) x3]
SERVICES = [
 ("brakes", ("Brakes", "Frenos"),
  ("Pads, rotors, calipers and brake lines. Pads are cheap next to the rotors they ruin when they wear through, so noise is worth checking early.",
   "Balatas, discos, calibradores y líneas. Las balatas cuestan poco comparadas con los discos que arruinan al gastarse, así que conviene revisar cualquier ruido a tiempo."),
  [("Squealing or grinding when you stop", "Rechina o raspa al frenar"), ("The pedal feels soft or sinks", "El pedal se siente suave o se hunde"), ("The car pulls to one side", "El carro se jala hacia un lado")]),
 ("ac", ("A/C service and repair", "Aire acondicionado"),
  ("If the A/C is low on refrigerant, it leaked out somewhere. Finding the leak is what keeps it cold through a Texas August.",
   "Si al aire le falta refrigerante, es porque se fugó por algún lado. Encontrar la fuga es lo que lo mantiene frío en pleno agosto en Texas."),
  [("Blows warm, or only cools on the highway", "Sopla tibio o solo enfría en carretera"), ("Weak airflow from the vents", "Sale poco aire por las rejillas"), ("Clicking or rattling when it turns on", "Hace clic o vibra al encenderlo")]),
 ("trans", ("Transmission", "Transmisión"),
  ("Slipping and hard shifts can start with something as simple as low fluid. Driving on it can turn a small repair into a rebuild.",
   "Los patinazos y cambios bruscos pueden empezar por algo tan simple como aceite bajo. Seguir manejando así puede convertir un arreglo pequeño en una reconstrucción."),
  [("The engine revs but the car hardly speeds up", "El motor se acelera pero el carro casi no avanza"), ("Hard, late or jerky shifts", "Cambios bruscos, tardíos o con jalones"), ("Red or brown fluid under the car", "Líquido rojo o café debajo del carro")]),
 ("tune", ("Tune-ups", "Afinación"),
  ("Spark plugs, filters and ignition parts wear out slowly, so you may not notice the lost power and gas mileage until they are replaced.",
   "Las bujías, los filtros y las piezas de encendido se gastan poco a poco, y quizá no note la fuerza y el rendimiento perdidos hasta que se cambian."),
  [("Rough idle or a shake at red lights", "Tiembla en los altos"), ("Using more gas than it used to", "Gasta más gasolina que antes"), ("Check engine light is on", "Luz de “check engine” encendida")]),
 ("oil", ("Oil changes", "Cambio de aceite"),
  ("Your owner’s manual lists the right oil grade and how often to change it. Short trips and Texas heat call for the shorter interval.",
   "El manual de su carro indica el aceite correcto y cada cuánto cambiarlo. Los viajes cortos y el calor de Texas piden el intervalo más corto."),
  [("You are past the mileage on your sticker", "Ya pasó el millaje de su etiqueta"), ("The dipstick reads low", "La varilla marca bajo"), ("Oil spots where you park", "Manchas de aceite donde se estaciona")]),
 ("rad", ("Radiators and cooling", "Radiadores"),
  ("If the temperature gauge climbs into the red, pull over and shut the engine off. A few more miles can warp the head.",
   "Si la aguja de temperatura llega al rojo, oríllese y apague el motor. Unas millas más pueden torcer la cabeza del motor."),
  [("Temperature gauge above normal", "La temperatura sube más de lo normal"), ("Sweet smell or steam from the hood", "Olor dulce o vapor del cofre"), ("Green, orange or pink puddles", "Charcos verdes, naranjas o rosas")]),
 ("start", ("Starters and alternators", "Marchas y alternadores"),
  ("A dead battery, a bad starter and a failing alternator can look the same from the driver’s seat. Test before buying parts.",
   "Una batería muerta, una marcha dañada y un alternador fallando pueden parecer lo mismo desde el volante. Pruebe antes de comprar piezas."),
  [("One click and no crank", "Hace un clic y no arranca"), ("Needs a jump again and again", "Necesita corriente a cada rato"), ("Battery light on while driving", "Luz de batería encendida al manejar")]),
 ("elec", ("Electrical", "Sistema eléctrico"),
  ("Windows, lights, blown fuses, and batteries that go flat overnight. Tell us exactly when it happens. That is the best clue there is.",
   "Vidrios, luces, fusibles quemados y baterías que se descargan de noche. Díganos exactamente cuándo pasa. Esa es la mejor pista."),
  [("The same fuse keeps blowing", "Se quema el mismo fusible"), ("Lights dim or flicker", "Las luces bajan o parpadean"), ("Battery is dead by morning", "La batería amanece muerta")]),
 ("shocks", ("Shocks", "Amortiguadores"),
  ("Worn shocks wear out tires and make stops longer, not just bumpier. They fade slowly enough that most drivers get used to it.",
   "Los amortiguadores gastados también acaban las llantas y alargan el frenado. Se gastan tan lento que uno se acostumbra."),
  [("Keeps bouncing after a bump", "Sigue rebotando después de un tope"), ("The nose dives when you brake", "La trompa se clava al frenar"), ("Cupped or patchy tire wear", "Llantas gastadas en parches")]),
 ("tires", ("New and used tires", "Llantas nuevas y usadas"),
  ("Call with your tire size and say whether you want new or used. If you don’t know the size, the guide below shows where to find it.",
   "Llame con la medida de su llanta y díganos si la quiere nueva o usada. Si no sabe la medida, la guía de abajo le muestra dónde verla."),
  [("Tread is close to the wear bars", "El dibujo ya llega a los indicadores"), ("Cracks or a bulge in the sidewall", "Grietas o bolas en el costado"), ("Loses air every few days", "Pierde aire cada pocos días")]),
]
QUOTES = [("My family and I have been sending our cars to Omar for years!!! Amazing, quick and HONEST service.", "Sheri Law"),
          ("Before I spend any money he asked me to try something out first...", "C Hernandez"),
          ("Omar is a groovy guy. great prices, always helpful, and offers me advice and shops for best parts prices.", "Sherri Curtis")]


def page(lang):
    es = lang == "es"
    L = lambda en, sp: sp if es else en
    n = 1 if es else 0
    up = "../" if es else ""
    days = L("Monday Tuesday Wednesday Thursday Friday Saturday Sunday", "Lunes Martes Miércoles Jueves Viernes Sábado Domingo").split()
    span = lambda h: f"{clock(h[0])} – {clock(h[1])}" if h else L("Closed", "Cerrado")
    call = lambda cls, t=None: f'<a class="btn {cls}" href="{TEL}">{PHONE_I}<span>{t or L("Call ", "Llame al ") + PHONE}</span></a>'
    title = L("Hurst Best Auto Repair & Tires | Hurst, TX", "Hurst Best Auto Repair & Tires | Taller mecánico en Hurst, TX")
    desc = L(f"Brakes, A/C, transmission, electrical and general auto repair, plus new and used tires, at {STREET} in Hurst, Texas. Call {PHONE}.",
             f"Frenos, aire acondicionado, transmisión, sistema eléctrico y mecánica general, más llantas nuevas y usadas, en {STREET}, Hurst, Texas. Llame al {PHONE}.")
    url = BASE + ("/es/" if es else "/")
    ld = {"@context": "https://schema.org", "@type": "AutoRepair", "name": NAME, "url": url, "telephone": TEL[4:], "image": BASE + "/img/shop.jpg",
          "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY, "addressRegion": "TX", "postalCode": ZIP, "addressCountry": "US"},
          "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "availableLanguage": ["en", "es"],
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()[i], "opens": f"{h[0]:02}:00", "closes": f"{h[1]:02}:00"} for i, h in enumerate(HOURS) if h],
          "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1][0]}} for s in SERVICES]}
    data = {"hours": HOURS, "days": days, "es": es}
    js = lambda o: json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")
    svc = "".join(f'''<li{' class="on"' if i == 0 else ''}><h3><button type="button" id="b-{s[0]}" aria-expanded="{'true' if i == 0 else 'false'}" aria-controls="p-{s[0]}">{e(s[1][n])}</button></h3>
<div class="pane" id="p-{s[0]}"><p class="big" aria-hidden="true">{e(s[1][n])}</p><p>{e(s[2][n])}</p><h4>{L("Bring it in if you notice", "Tráigalo si nota")}</h4><ul>{"".join(f"<li>{e(x[n])}</li>" for x in s[3])}</ul></div></li>''' for i, s in enumerate(SERVICES))
    seg = lambda k, t: f"<div><dt>{k}</dt><dd>{t}</dd></div>"
    tell = [(L("The car", "El carro"), L("Year, make, model and rough mileage.", "Año, marca, modelo y millaje aproximado.")),
            (L("What it does", "Qué hace"), L("The noise, smell, leak or light, in your own words.", "El ruido, olor, fuga o luz, en sus propias palabras.")),
            (L("When it does it", "Cuándo lo hace"), L("Cold or hot, at what speed, braking or turning.", "En frío o caliente, a qué velocidad, al frenar o al dar vuelta.")),
            (L("What’s been done", "Qué le han hecho"), L("Any recent repairs or parts, even ones that didn’t help.", "Reparaciones o piezas recientes, aunque no hayan servido."))]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if PREVIEW else ''}
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{BASE}/"><link rel="alternate" hreflang="es" href="{BASE}/es/">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}/img/shop.jpg"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#f3d03e"><link rel="icon" href="{up}img/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}fonts/instrument.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}{ver("style.css")}">
<script type="application/ld+json">{js(ld)}</script>
</head>
<body>
<a class="skip" href="#main">{L("Skip to content", "Ir al contenido")}</a>
<header><a class="logo" href="#main"><b>Hurst Best</b><span>Auto Repair &amp; Tires</span></a>
<nav aria-label="{L("Main", "Principal")}"><a href="#services">{L("Services", "Servicios")}</a><a href="#omar">{L("Reviews", "Reseñas")}</a><a href="#tires">{L("Tires", "Llantas")}</a><a href="#visit">{L("Hours and map", "Horario y mapa")}</a></nav>
<a class="lang" href="{"../" if es else "es/"}" lang="{L("es", "en")}" hreflang="{L("es", "en")}">{L("Español", "English")}</a>
{call("ink top", PHONE)}</header>

<main id="main">
<section class="hero"><div class="pitch">
<h1>{L("Auto repair and tires on Pipeline Road", "Mecánica general y llantas en Pipeline Road")}</h1>
<p class="lead">{L("Brakes, A/C, transmissions, electrical and general repair for cars and trucks in Hurst. Call and ask for Omar.", "Frenos, aire acondicionado, transmisión, sistema eléctrico y reparación general en Hurst. Llame y pregunte por Omar.")}</p>
<div class="btns">{call("red")}<a class="btn line" href="{ROUTE}">{L("Get directions", "Cómo llegar")}</a></div>
<p class="status" id="status">{L("Monday to Friday 8 to 6, Saturday 8 to 4", "Lunes a viernes de 8 a 6, sábado de 8 a 4")}</p></div>
<img src="{up}img/shop.jpg" width="1500" height="765" fetchpriority="high" alt="{L("The shop at 236 W Pipeline Rd: yellow roofline, grey siding, and services hand-painted on the front window", "El taller en 236 W Pipeline Rd: techo amarillo, paredes grises y los servicios pintados a mano en la ventana")}"></section>

<section class="siding" id="services"><div class="wrap">
<h2>{L("What we work on", "En qué trabajamos")}</h2>
<p class="sub">{L("Pick a service to see what it covers and the signs you need it.", "Elija un servicio para ver qué incluye y cómo saber si lo necesita.")}</p>
<div class="window"><ul class="svc" id="svc">{svc}</ul></div>
<p class="after">{L("Don’t see your problem? Call and describe it.", "¿No ve su problema? Llame y descríbalo.")} <a href="{TEL}">{PHONE}</a></p>
</div></section>

<section class="omar" id="omar"><div class="wrap">
<div><h2>{L("People come back for Omar", "La gente regresa por Omar")}</h2>
<blockquote class="first"><p>“{QUOTES[0][0]}”</p><cite>{QUOTES[0][1]}</cite></blockquote>
<div class="two">{"".join(f'<blockquote><p>“{q}”</p><cite>{a}</cite></blockquote>' for q, a in QUOTES[1:])}</div>
<p class="more"><a href="{REVIEWS}">{L("Read all our Google reviews", "Lea todas nuestras reseñas en Google")}</a></p></div>
<figure><img src="{up}img/clutch.jpg" width="576" height="760" loading="lazy" alt="{L("Close-up of a clutch disc with scored metal plates and heavy springs", "Disco de clutch de cerca, con placas de metal rayadas y resortes gruesos")}"><figcaption>{L("A worn-out clutch disc.", "Un disco de clutch gastado.")}</figcaption></figure>
</div></section>

<section class="tires" id="tires"><div class="wrap">
<div class="head"><h2>{L("What the numbers on your tire mean", "Qué dicen los números de su llanta")}</h2>
<p>{L("Read us the size and we can tell you what we have, new or used.", "Díganos la medida y le decimos qué tenemos, nuevas o usadas.")}</p></div>
<svg class="wall" viewBox="0 0 1200 330" role="img" aria-label="{L("Tire sidewall marked 225/65R17 with date code 3522", "Costado de llanta con la medida 225/65R17 y el código de fecha 3522")}">
<defs><path id="low" d="M-145 1010A745 745 0 0 1 1345 1010"/><clipPath id="c"><rect width="1200" height="330"/></clipPath><linearGradient id="g" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#34383b"/><stop offset="1" stop-color="#17191b"/></linearGradient></defs>
<g clip-path="url(#c)"><circle cx="600" cy="1010" r="1000" fill="none" stroke="#0e1011" stroke-width="44" stroke-dasharray="30 9"/><circle cx="600" cy="1010" r="984" fill="url(#g)"/><circle cx="600" cy="1010" r="950" fill="none" stroke="#4b5054" stroke-width="2"/><circle cx="600" cy="1010" r="716" fill="#0e1011"/><circle cx="600" cy="1010" r="704" fill="#c9ced1"/><circle cx="600" cy="1010" r="690" fill="#8d9499"/>
<path id="big" d="M-210 1010A810 810 0 0 1 1410 1010" fill="none"/><text class="sz" text-anchor="middle"><textPath href="#big" startOffset="50%"><tspan fill="#f3d03e">225</tspan><tspan fill="#8d9499">/</tspan><tspan fill="#fff">65</tspan><tspan fill="#8d9499">R</tspan><tspan fill="#ff6a5e">17</tspan></textPath></text>
<text class="dot" text-anchor="middle"><textPath href="#low" startOffset="50%">DOT  3522</textPath></text></g></svg>
<div class="cols"><dl>
{seg("225", L("Width in millimeters, sidewall to sidewall", "Ancho en milímetros, de costado a costado"))}
{seg("65", L("Sidewall height, as a percent of the width", "Altura del costado, en porcentaje del ancho"))}
{seg("17", L("Wheel size in inches", "Tamaño del rin en pulgadas"))}
{seg("3522", L("Built in week 35 of 2022", "Fabricada en la semana 35 de 2022"))}</dl>
<form id="age"><label for="dot">{L("How old is your tire?", "¿Qué edad tiene su llanta?")}</label>
<p id="hint">{L("Enter the last four digits of the DOT code. If one side has no date, check the other.", "Escriba los últimos cuatro dígitos del código DOT. Si un lado no tiene fecha, revise el otro.")}</p>
<input id="dot" inputmode="numeric" maxlength="4" autocomplete="off" value="3522" aria-describedby="hint"><output id="out" for="dot"></output></form></div>
<p class="fine">{L("Texas requires at least 2/32 inch of tread. Many car and tire makers say to replace any tire by 10 years old, whatever tread is left.", "Texas exige al menos 2/32 de pulgada de dibujo. Muchos fabricantes recomiendan cambiar toda llanta a los 10 años, aunque le quede dibujo.")}</p>
</div></section>

<section class="call"><div class="wrap"><div><h2>{L("Four things to have ready when you call", "Cuatro cosas que tener a la mano al llamar")}</h2>{call("ink")}</div>
<dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in tell)}</dl></div></section>

<section class="visit" id="visit"><div class="wrap"><div><h2>{L("Find the yellow roofline", "Busque el techo amarillo")}</h2>
<address>{STREET}<br>{CITY}, TX {ZIP}</address>
<table id="hours"><caption>{L("Shop hours", "Horario")}</caption><tbody>{"".join(f'<tr><th scope="row">{d}</th><td>{span(h)}</td></tr>' for d, h in zip(days, HOURS))}</tbody></table>
<p>{L("Se habla español. Credit and debit cards accepted.", "Hablamos español e inglés. Aceptamos tarjetas de crédito y débito.")}</p>
<div class="btns">{call("red")}<a class="btn line" href="{ROUTE}">{L("Get directions", "Cómo llegar")}</a></div></div>
<iframe title="{L("Map to the shop", "Mapa del taller")}" loading="lazy" src="https://www.google.com/maps?q={Q}&amp;z=15&amp;hl={lang}&amp;output=embed"></iframe></div></section>
</main>

<footer><div class="wrap"><p class="logo"><b>Hurst Best</b><span>Auto Repair &amp; Tires</span></p><p>{STREET}, {CITY}, TX {ZIP}</p><p><a href="{TEL}">{PHONE}</a></p><p><a href="{"../" if es else "es/"}" lang="{L("es", "en")}">{L("Ver en español", "View in English")}</a></p></div></footer>
<div class="bar">{call("red", PHONE)}<a class="btn line" href="{ROUTE}">{L("Directions", "Cómo llegar")}</a></div>
<script type="application/json" id="data">{js(data)}</script><script src="{up}{ver("site.js")}"></script>
</body></html>
'''

for lang, f in (("en", "index.html"), ("es", "es/index.html")):
    (OUT / f).write_text(page(lang), encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\n" + ("Disallow: /\n" if PREVIEW else f"Allow: /\nSitemap: {BASE}/sitemap.xml\n"))
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}/</loc></url><url><loc>{BASE}/es/</loc></url></urlset>')
print("Built site/index.html and site/es/index.html")
