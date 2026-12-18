# UX: users, flows and the design system

How Postos PT is meant to be used, and the rules the pages follow. Read it before changing the layout, the navigation or a component. **A basic flow must not get longer:** if a change adds a tap to one of the flows below, it needs a reason.

## 1. Users and what they come to do

| User | Share of visits (assumed) | Device (assumed) | Comes to… | Page |
| --- | --- | --- | --- | --- |
| **Driver** | most | phone, often in the car park or on the road | find a working, free charger and get there | **Procurar** |
| **Community / press** | some | desktop and phone | understand the network: how big, whose, how busy, how it grows | **Rede**, **Explorar** |
| **Operator (OPC)** | few | desktop | see what is wrong in the data they publish | **Operadores** |

The site has no analytics (by design), so the shares and devices are assumptions: Procurar is the home page, the PWA is installed by people who charge, and the reports and press links point at Rede and Operadores. Procurar is the home page because the driver is the main user. Everything on it is judged by one question: *does it help me pick a charger and get there?*

## 2. Navigation

- **Five destinations, always one tap away.** Desktop: the nav in the top bar. Phones: a **bottom tab bar** (Procurar, Confirmar, Rede, Explorar, Operadores) in thumb reach, with the current page marked. There is no hamburger menu.
- **Language is always visible:** the `PT`/`EN` buttons stay in the top bar (a Brand rule, `Brand/DESIGN.md`).
- **One settings entry point:** the gear icon opens theme and vision. These are set once, so they don't get space in the bar.
- **Links and URLs keep state:** `?q=`, `?posto=`, `?local=`, and Explorar's filters in the hash. A shared link opens on the same thing.

## 3. Basic flows

Taps are counted from the page already open. "Before" is the site before this UX pass.

### F1. Charge near me, now (the main flow)

1. **Perto de mim** (first control on the screen) → the list sorts by **free and nearest**: a site with no free socket ranks as if it were 2 km further away (`BUSY_KM` in `find.js`), so a free charger a bit further comes first, but you're never sent across town. Each card shows its distance under the power, and the map centres on you.
2. *(optional)* **Livre agora** chip.
3. Tap the nearest card → its detail opens, with **Como chegar** at the top.
4. **Como chegar** → Google Maps.

**3 taps** (4 with Livre agora). Before: the same taps, but on a phone "Perto de mim" was below the title and intro, and directions for a location card were at the bottom of a long detail.

### F2. Plan a stop on a trip

1. Type the town in the search field (first on the screen).
2. **50 kW+** or **150 kW+** chip.
3. Tap a card → **Como chegar**.

**Typing + 3 taps.** Before: the same, but the chips were long ("Rápido (50 kW ou mais)") and scrolled off the screen on a phone.

### F3. Check one charger (a code from the sticker, a shared link)

1. Type or paste the code (`LSB-00123`), or open `?posto=` / `/posto-*.html` → the site opens straight on that charger.

**0–1 taps.**

### F4. Browse the map

1. Phones: the floating **Mapa** button (desktop: the map is always beside the list).
2. Pan/zoom and tap a marker → a summary sheet; tap it to open the card in the list.
3. **Pesquisar nesta área** narrows the list to the visible area.
4. The floating **Lista** button goes back, with the same card open.

Before: a "Lista | Mapa" switch scrolled away with the page; now one floating button is always on screen.

### F5. Narrow down (plug, operator, region, DC voltage, site status)

1. **Filtros** chip (always first in the row) → a sheet (a bottom sheet on phones) with every filter.
2. Tick what you want: the list updates behind the sheet and the button says how many results you'll get (**Ver 3772 locais**).
3. **Ver …** closes the sheet.

**3 taps for one filter.** Before: "Mais filtros" opened in the page, pushing the results down, with no count. The active-filter count shows on the chip (**Filtros 2**), and **Limpar (2)** sits at the end of the chip row and at the foot of the sheet.

### F6. Share a site or a location

Open the card → **Partilhar** (next to Como chegar, at the top). **2 taps.**

### F7. The network in numbers

**Rede** tab → summary (KPIs, sockets by status) → sub-tabs for each topic. **1–2 taps.**

### F8. Slice the network

**Explorar** tab → **Filtros** (in the sticky bar, with the active count) jumps to the lists, which are the filters → tap a line to keep only it; **Medir por** switches the measure; the active filters show in the bar with × and **Limpar**. **2–3 taps.** The lists stay in the page (not in a sheet): on Explorar the filters are the content.

Rede has no filters (its row of buttons jumps between sections), so there is no Filtros button there.

### F9. Operator: my anomalies this week

**Operadores** tab → pick the operator. **2 taps.**

### F11. Check a charger on the way (Por confirmar)

The **map is the entry**, not the list: the question is "what is near where I'm going?". Tap a mark → its card, with the questions to answer and **Como chegar** first; then, under "Já lá foste?", where to answer. **2 taps.** On desktop the list is beside the map and holds what the map shows; **Mapa | Lista**, always in view above them, gives each the whole width. Doubts and leads have a colour **and** a shape each (`--k-*` in `confirmar.css`), checked for contrast and colour blindness in both themes.

### F10. Change language, theme or vision

Language: **PT** / **EN** in the top bar, **1 tap**. Theme and vision: gear → option, **2 taps** (as before, with the "Aparência" button).

## 4. Procurar, top to bottom

| Zone | Content | Rule |
| --- | --- | --- |
| Search | field + **Perto de mim** | first thing on the screen; on phones the H1 is for screen readers and SEO only |
| Chip row | **Filtros** (pinned) · Livre agora · 50 kW+ · 150 kW+ · (MCS) · Cartão bancário · Cadeira de rodas · Limpar | one row, scrolls sideways on phones; the labels say what they filter, and the long explanation goes in `title` |
| Result line | "8754 locais" · "● Ao vivo · 17:50" | how many, and how fresh; the full sentence goes in `title` |
| Card | name, **top kW** (and the **distance** with Perto de mim); town, operator; one mark per socket + "N de M livres"; plugs; every kind of price there is, each named in plain words (Taxa do operador, Sem contrato, Fora da MOBI.E, Só no NAP; never compared) | everything you need to pick, with no tap |
| Detail | **Como chegar · Partilhar** first, then sockets, fees, photos, usage, comments, technical notes (folded) | the action first, the evidence after |
| Floating button (phones) | **Mapa** / **Lista** | always on screen, above the tab bar |

"Juntar por local" changes the view rather than filtering, so it lives in the Filtros sheet under **Vista** (on by default).

## 5. Information budget

There is not much on screen: what you need to decide is visible, and everything else is **one tap away** (folded), never removed.

| Where | Visible | One tap away |
| --- | --- | --- |
| **Card** (at most 5 lines) | name + top kW (+ distance); town, operator (just the town on a card with several zones, since the zones name them); socket marks + "N de M livres"; a quiet line with the plugs; a quiet line with **each kind of price** that exists, named (the operator fee and the ad-hoc price matter to different drivers, so neither hides the other) | the price per socket, everything else (open the card) |
| **Detail** | Como chegar · Partilhar; a row of quiet links (Mapa detalhado, Preço no ohmigo, OpenStreetMap); one compact block per socket (status, plug, kW, the prices that exist) | **Uso ao longo do tempo** (folded); **Ficha técnica e notas** (folded): price and data notes, operator, payment, models, OSM tags |
| **Comments** | the latest three, or just "Comentar" when there are none | the rest, on olh'o'posto |
| **Footer** | page links; one credit line (© O Carro Elétrico, NAP, DGEG, © OpenStreetMap contributors) | **Fontes, licença e notas** (folded): snapshot, licence, every source |

Rules: no explanatory paragraph between a control and its result; no text that repeats another (the footer says prices are without VAT, so the detail doesn't); no jargon on a card ("hub", "OPC", "ad-hoc").

## 6. Design system

The rules are coded at the end of `assets/site/app.css` ("Design system (v2)").

- **Colour.** One accent (`--ink`) for the primary action and the current choice (pressed chips, current page, filter count). Everything else is neutral. The **status colours (`--s-*`) are the only other colours** and always come with a shape and text. Badges (price, plug, hub) are neutral outlines.
- **Controls:**
  - **Primary:** filled accent, one per view: Perto de mim, Como chegar, Ver N.
  - **Secondary:** tonal neutral, no border: Partilhar, map tools.
  - **Chip/toggle:** hairline outline; pressed = filled accent.
  - **Icon button:** settings, close.
  - **Floating:** ink-on-paper pill, for the view switch only.
- **Surfaces.** Cards on `--card` with a hairline `--line` border and a soft shadow. Sheets and dialogs are rounded with a dimmed backdrop; on phones they come up from the bottom.
- **Type.** Nunito, `--step-*` scale. H1 is `--step-3` (smaller than before); card names are `1rem`/800 and the top kW `1.15rem`/900.
- **Text.** Show only what helps the decision. Explanations go in `title`, in folded "technical notes", or in the sheet, not in the page flow. KPI footnotes are hidden on phones.
- **Targets.** 44 px on touch (`pointer: coarse`), 40 px otherwise.

## 7. Next steps (not done yet)

- Nothing open. Add here what a flow still needs.
