import streamlit as st
import random
from datetime import datetime

st.set_page_config(page_title="💅 Das Nummerngirl", page_icon="💅", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=Space+Mono:wght@400;700&display=swap');
html, body, [class*="css"] { font-family: 'Space Mono', monospace; }
.stApp { background: linear-gradient(135deg, #1a0a2e 0%, #16213e 50%, #0f3460 100%); min-height: 100vh; }
.title-block { text-align: center; padding: 2rem 1rem 1rem; }
.title-block h1 {
    font-family: 'Playfair Display', serif; font-size: 3.2rem;
    background: linear-gradient(90deg, #ff6eb4, #ffd700, #ff6eb4, #ffd700);
    background-size: 200%; -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    animation: shimmer 2s linear infinite; margin: 0;
}
@keyframes shimmer { 0% { background-position: 0% } 100% { background-position: 200% } }
.subtitle { color: #c0a0d0; font-size: 0.85rem; letter-spacing: 0.3em; text-transform: uppercase; margin-top: 0.4rem; }
.number-card {
    background: rgba(255,255,255,0.05); border: 1px solid rgba(255,110,180,0.3);
    border-radius: 16px; padding: 2rem 1.5rem; text-align: center; margin: 1.5rem 0;
    box-shadow: 0 0 40px rgba(255,110,180,0.15);
}
.sachnummer {
    font-family: 'Space Mono', monospace; font-size: 2.8rem; font-weight: 700;
    color: #ffd700; letter-spacing: 0.15em; text-shadow: 0 0 20px rgba(255,215,0,0.5);
}
.benennung-tag {
    display: inline-block; background: rgba(255,110,180,0.15); border: 1px solid rgba(255,110,180,0.4);
    border-radius: 20px; padding: 0.25rem 1rem; color: #f0c0e0; font-size: 0.82rem;
    letter-spacing: 0.05em; margin-top: 0.5rem;
}
.nummer-label { color: #c0a0d0; font-size: 0.75rem; letter-spacing: 0.25em; text-transform: uppercase; margin-top: 0.8rem; }
.quote-box {
    background: rgba(255,110,180,0.1); border-left: 3px solid #ff6eb4;
    border-radius: 0 12px 12px 0; padding: 1rem 1.2rem; margin: 1rem 0;
    color: #f0d0f0; font-style: italic; font-size: 0.9rem;
}
.stat-card { background: rgba(255,255,255,0.04); border: 1px solid rgba(255,215,0,0.2); border-radius: 12px; padding: 1rem; text-align: center; }
.stat-number { color: #ffd700; font-size: 2rem; font-weight: 700; }
.stat-label { color: #9080a0; font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; }
.history-entry { display: flex; justify-content: space-between; align-items: center; padding: 0.5rem 0.4rem; border-bottom: 1px solid rgba(255,255,255,0.05); font-size: 0.78rem; gap: 0.8rem; }
.history-num { color: #ffd700; font-weight: 700; letter-spacing: 0.1em; white-space: nowrap; }
.history-ben { color: #d0a0c0; flex: 1; text-align: left; }
.badge { display: inline-block; background: linear-gradient(90deg, #ff6eb4, #c040a0); color: white; border-radius: 20px; padding: 0.2rem 0.8rem; font-size: 0.7rem; letter-spacing: 0.15em; text-transform: uppercase; margin: 0.3rem; }
.row-item { margin: 0.7rem 0; padding-bottom: 0.7rem; border-bottom: 1px solid rgba(255,255,255,0.06); }
div.stButton > button {
    width: 100%; background: linear-gradient(135deg, #ff6eb4, #c040a0) !important;
    color: white !important; border: none !important; border-radius: 50px !important;
    padding: 0.8rem 2rem !important; font-family: 'Space Mono', monospace !important;
    font-size: 1.1rem !important; font-weight: 700 !important; letter-spacing: 0.15em !important;
    box-shadow: 0 4px 20px rgba(255,110,180,0.4) !important;
}
div.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 30px rgba(255,110,180,0.6) !important; }
hr { border-color: rgba(255,110,180,0.2) !important; }
div[data-testid="stExpander"] { background: rgba(255,255,255,0.03) !important; border: 1px solid rgba(255,110,180,0.15) !important; border-radius: 12px !important; }
.stSelectbox label, .stNumberInput label { color: #c0a0d0 !important; }
</style>
""", unsafe_allow_html=True)

# ─── Session State ────────────────────────────────────────────────────────────
for key, val in [("current_number", None), ("history", []), ("total_generated", 0), ("session_start", datetime.now())]:
    if key not in st.session_state:
        st.session_state[key] = val

# ─── Data ─────────────────────────────────────────────────────────────────────
QUOTES = [
    "Diese Nummer ist einzigartig. Genau wie du. 💅",
    "Frisch aus der Nummern-Fabrik, handverlesen!",
    "8 Stellen. Unendliche Möglichkeiten. Nur eine Wahrheit.",
    "Teamcenter wird diese Schönheit lieben.",
    "Generiert mit der Präzision von jahrelanger Nummerngirl-Erfahrung.",
    "Keine KI der Welt kann das Nummerngirl ersetzen. Aber ich versuche es.",
    "Diese Sachnummer wurde mit Liebe, Schweiß und PLM-Trauma erschaffen.",
    "Irgendwo in der Datenbank schlummert diese Nummer bereits auf dich.",
    "Gültig. Frisch. Unbenutzt. Wie ein neuer Urlaubstag.",
    "Das Nummerngirl würde diese Nummer genehmigen. Definitiv.",
    "Mit dieser Nummer könnte man Weltherrschaft erlangen. Oder Schrauben verwalten.",
    "Von Hand generiert. Naja, fast.",
    "Wer Zahlen gibt, gibt Leben. — Das Nummerngirl",
    "Eine Sachnummer ohne Benennung ist wie ein Auto ohne Antrieb.",
    "Schön, sauber, 8-stellig. Mehr braucht die Welt nicht.",
]

PARTS_MECHANIK = [
    "Querlenker unten links", "Stabilisatorstrebe VA", "Bremsscheibe belüftet",
    "Achsschenkel rechts", "Lenkgetriebe hydraulisch", "Spurstangenkopf außen",
    "Motorhalter Gummilager", "Getriebeöldichtring", "Kurbelwellenrad Kettenantrieb",
    "Ölwanne Aluminium gegossen", "Nockenwellensteller Einlass", "Vakuumpumpe Bremskraft",
    "Wasserpumpe mit Gehäuse", "Thermostatgehäuse komplett", "Kühlmittelrohr gebogen",
    "Hitzeschutzblech Katalysator", "Abgaskrümmer Edelstahl", "Schwingungsdämpfer Kardanwelle",
    "Feder Hinterachse links", "Stoßdämpfer Gasdruck", "Federbeindom Verstärkung",
    "Bremsbelagsatz vorne", "Bremssattelhalter links", "Radlager komplett VA",
    "Antriebswelle links", "Faltenbalg Antriebswelle außen", "Kupplung Druckplatte",
    "Schwungrad zweimassig", "Ausrücklager geführt", "Zahnriemen 150 Zähne",
    "Riemenspanner automatisch", "Kettenspanner hydraulisch", "Ölpumpe Trochoid",
    "Pleuelstange Stahl geschmiedet", "Kolben mit Ringen Satz",
]

PARTS_ELEKTRONIK = [
    "Steuergerät Motormanagement", "Zündspule Einzelzylinder", "Lambdasonde 4-polig",
    "Klopfsensor Zylinderkopf", "Kurbelwellensensor induktiv", "Nockenwellensensor Hall",
    "Drosselklappensensor", "Kühlmitteltemperatursensor NTC", "Ladedrucksensor 3-bar",
    "Kraftstoffdrucksensor Rail", "Einspritzdüse Hochdruck", "Druckregelventil Rail",
    "Batterie 12V 80Ah AGM", "Lichtmaschine 180A", "Anlasser 1.7kW",
    "Sicherungskasten Motorraum", "CAN-Bus Verteilermodul", "OBD2 Diagnosestecker",
    "Relais Kühlerlüfter 40A", "Regensensor mit Halter", "Fensterhebermotorik links",
    "Spiegelverstellung elektrisch", "Parkpilot Sensor hinten 433MHz",
    "Rückfahrkamera 170° HDR", "USB-Hub Mittelkonsole 4-fach", "Steuergerät Komfort",
    "Leistungsrelais 80A", "Hall-Sensor linearisiert", "Drucksensor 0-10bar IO-Link",
    "Strommesswandler 50A", "Mikrocontroller STM32F4 144pin", "EEPROM 256kBit SPI",
    "Operationsverstärker TL071", "DC/DC-Wandler 48V-12V 30A", "LIN-Bus Transceiver",
]

PARTS_ANTENNEN = [
    "Antenne GPS L1/L2 Patch aktiv", "Antenne GNSS Multiband aktiv",
    "Antenne GLONASS passiv SMD", "Antenne LTE MIMO 4x4 Kombidach",
    "Antenne 5G Sub-6GHz dual port", "Antenne WLAN 802.11ac 2.4/5GHz",
    "Antenne DAB+ Scheibenantenne", "Antenne AM/FM Dachfuß λ/4",
    "Antenne Shark-Fin Modul 6in1", "Antenne SDARS Sirius XM patch",
    "Antenne V2X DSRC 5.9GHz", "Antenne Bluetooth 5.2 innen",
    "Antenne NFC 13.56MHz Türgriff", "Antenne UWB 6.5GHz Keyless Entry",
    "Antenne TPMS 433MHz Sensor", "Antennenverstärker 4-fach 20dB",
    "Antennenverteiler Kombidach", "Antennenweiche LTE/GPS diplexer",
    "Koaxkabel RG-174 0.5m konfekt.", "Fakra-Stecker C-codiert blau",
    "Fakra-Stecker Z-codiert beige", "SMA-Buchse PCB edge-mount",
    "Antennenträger Dachrahmen ABS", "Groundplane Blech 150x150 verzinkt",
    "Antennenfuß magnetisch NMO", "Patchantenne 1575MHz keramisch",
    "Helixantenne GPS 4-Gang rechts", "Dipolantenne FM 75Ω gefedert",
    "Stabantenne 17.3cm FM λ/4", "Antennenmodul kombiniert GPS/LTE/DAB+",
    "Loop-Antenne AM 470µH ferrit", "Fensterklebeantenne DAB+ transparent",
    "Yagi-Antenne 2.4GHz 9dBi", "Sleeve-Antenne 868MHz IoT",
]

PARTS_BAUGRUPPE = [
    "Vorderachse komplett", "Hinterachsträger mit Lagern", "Lenkung mit Pumpe komplett",
    "Bremsanlage VA komplett", "Abgasanlage ab Kat", "Kühlsystem komplett",
    "Schaltgetriebe 6-Gang", "Automatikgetriebe 8HP70", "Allradverteilergetriebe",
    "Motor komplett überholt", "Zylinderkopf fertig montiert", "Turbolader komplett",
    "Klimakompressor mit Magnetkupplung", "Servolenkung elektrisch EPAS",
    "Instrumententafel Rohling", "Türmodul Fahrerseite komplett",
    "Antriebsstrang komplett AWD", "Fahrwerksmodul adaptiv", "Heckklappenmodul elektrisch",
]

PARTS_NORM = [
    "Schraube M8x25 10.9 verzinkt", "Mutter M8 selbstsichernd DIN985",
    "Scheibe M8 DIN125 A2", "Sicherungsring A40 DIN471",
    "O-Ring 12x2 NBR 70", "Wellendichtring 25x42x7 FKM",
    "Kabelbinder 200mm UV-beständig", "Kabelschuh 6mm² Ring M6",
    "Schrumpfschlauch 4:1 3mm", "Gewindeeinsatz M6 Messing HeliCoil",
]

PARTS_SOFTWARE = [
    "Applikationsdaten Motorsteuerung v3.2", "Codierungsdatensatz MOST-Bus",
    "Flashfile Getriebesteuergerät", "Parametersatz Fahrwerk adaptiv",
    "OTA-Update Paket Infotainment", "Bootloader Sicherungsmodul",
    "Kalibrierungsdaten Radarsensor", "Diagnoseroutine Abgassystem DTC",
    "Testsuite Bremssystem HIL", "Steuerdaten Kameramodul 4K",
]

PARTS_POOL = {
    "1": PARTS_MECHANIK,
    "2": PARTS_ELEKTRONIK,
    "3": PARTS_SOFTWARE,
    "5": PARTS_BAUGRUPPE,
    "9": PARTS_NORM,
    "ANT": PARTS_ANTENNEN,
}
PARTS_ALL = PARTS_MECHANIK + PARTS_ELEKTRONIK + PARTS_ANTENNEN + PARTS_BAUGRUPPE

PREFIXES = {
    "Zufällig (klassisch)":      None,
    "Mechanik  [1xxxxxxx]":      "1",
    "Elektronik [2xxxxxxx]":     "2",
    "Software   [3xxxxxxx]":     "3",
    "Baugruppe  [5xxxxxxx]":     "5",
    "Norm-Teil  [9xxxxxxx]":     "9",
    "📡 Antennen [zufällig]":    "ANT",
}

def get_part_name(prefix_choice):
    prefix_val = PREFIXES.get(prefix_choice, None)
    if prefix_val == "ANT":
        return random.choice(PARTS_ANTENNEN)
    if prefix_val and prefix_val in PARTS_POOL:
        if random.random() < 0.15:          # 15% Überraschungs-Antenne
            return random.choice(PARTS_ANTENNEN)
        return random.choice(PARTS_POOL[prefix_val])
    return random.choice(PARTS_ALL)

def generate_sachnummer(prefix_val):
    if prefix_val and prefix_val != "ANT":
        return prefix_val + "".join(str(random.randint(0, 9)) for _ in range(7))
    first = str(random.randint(1, 9))
    return first + "".join(str(random.randint(0, 9)) for _ in range(7))

def fmt(n):
    return f"{n[:4]}-{n[4:]}"

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-block">
    <h1>💅 Das Nummerngirl</h1>
    <div class="subtitle">Sachnummern-Generator · Teamcenter Edition · 8-stellig</div>
</div>
<div style="text-align:center; padding:0.5rem; margin-bottom:1rem;">
    <span class="badge">✨ Retirement Special</span>
    <span class="badge">🏆 Pro Edition</span>
    <span class="badge">📡 Antennen-ready</span>
    <span class="badge">💾 TC-kompatibel</span>
</div>
""", unsafe_allow_html=True)

# ─── Config ───────────────────────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])
with col1:
    prefix_choice = st.selectbox("Nummernkreis", list(PREFIXES.keys()))
with col2:
    batch_count = st.number_input("Anzahl", min_value=1, max_value=20, value=1)

# ─── Generate ─────────────────────────────────────────────────────────────────
if st.button("✨ NUMMER GENERIEREN ✨"):
    pval = PREFIXES[prefix_choice]
    new_entries = [
        {"nummer": generate_sachnummer(pval), "benennung": get_part_name(prefix_choice)}
        for _ in range(batch_count)
    ]
    st.session_state.current_number = new_entries[0] if batch_count == 1 else new_entries
    st.session_state.total_generated += batch_count
    for e in new_entries:
        st.session_state.history.insert(0, {
            "nummer": e["nummer"],
            "benennung": e["benennung"],
            "zeit": datetime.now().strftime("%H:%M:%S"),
            "kreis": prefix_choice.split()[0],
        })
    st.session_state.history = st.session_state.history[:50]

# ─── Result ───────────────────────────────────────────────────────────────────
if st.session_state.current_number is not None:
    cur = st.session_state.current_number

    if isinstance(cur, list):
        inner = "".join(
            f'<div class="row-item"><span class="sachnummer">{fmt(e["nummer"])}</span>'
            f'<div class="benennung-tag">📦 {e["benennung"]}</div></div>'
            for e in cur
        )
        label = f"{len(cur)} Nummern generiert"
        copy_text = "\n".join(f'{e["nummer"]}  {e["benennung"]}' for e in cur)
    else:
        inner = (f'<span class="sachnummer">{fmt(cur["nummer"])}</span>'
                 f'<div class="benennung-tag">📦 {cur["benennung"]}</div>')
        label = "Sachnummer · 8-stellig · Teamcenter-ready"
        copy_text = f'{cur["nummer"]}  {cur["benennung"]}'

    st.markdown(f'<div class="number-card">{inner}<div class="nummer-label" style="margin-top:1rem">{label}</div></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="quote-box">„{random.choice(QUOTES)}"</div>', unsafe_allow_html=True)
    st.code(copy_text, language=None)

# ─── Stats ────────────────────────────────────────────────────────────────────
st.markdown("---")
c1, c2, c3 = st.columns(3)
duration = (datetime.now() - st.session_state.session_start).seconds // 60
with c1:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{st.session_state.total_generated}</div><div class="stat-label">Generiert</div></div>', unsafe_allow_html=True)
with c2:
    remaining = 100_000_000 - st.session_state.total_generated
    st.markdown(f'<div class="stat-card"><div class="stat-number">{remaining:,}</div><div class="stat-label">Noch verfügbar</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{duration}m</div><div class="stat-label">Session-Dauer</div></div>', unsafe_allow_html=True)

# ─── History ──────────────────────────────────────────────────────────────────
if st.session_state.history:
    with st.expander(f"📋 Verlauf — {len(st.session_state.history)} Nummern"):
        for entry in st.session_state.history[:20]:
            st.markdown(
                f'<div class="history-entry">'
                f'<span class="history-num">{fmt(entry["nummer"])}</span>'
                f'<span class="history-ben">{entry["benennung"]}</span>'
                f'<span style="color:#7060a0;white-space:nowrap">{entry["zeit"]}</span>'
                f'</div>',
                unsafe_allow_html=True
            )
        if st.button("🗑️ Verlauf löschen"):
            st.session_state.history = []
            st.rerun()

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#6050a0; font-size:0.75rem; padding:1rem; line-height:2;">
    💅 In liebevoller Erinnerung an jahrelange Nummernvergabe-Expertise<br>
    <em>&#x201E;Wer Zahlen gibt, gibt Leben.&#x201C;</em> &#x2014; Das Nummerngirl<br><br>
    <span style="color:#ff6eb4">Made with &#x2764;&#xFE0F; &amp; viel PLM-Trauma</span>
</div>
""", unsafe_allow_html=True)
