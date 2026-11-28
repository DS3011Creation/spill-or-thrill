#!/usr/bin/env python3
"""Generates the static pages in website/ with a shared head, nav, CTA band and footer."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])

NAV = [
    ("games.html", "Games"),
    ("how-to-play.html", "How to play"),
    ("closer.html", "Closer"),
    ("features.html", "Features"),
    ("safety.html", "Safety"),
    ("faq.html", "FAQ"),
]

PLAY_SVG = ('<svg class="play-icon" viewBox="0 0 24 24" aria-hidden="true"><path fill="#22E4D6" d="M3.6 2.3 13.4 12l-9.8 9.7c-.4-.2-.6-.6-.6-1.1V3.4c0-.5.2-.9.6-1.1z"/>'
            '<path fill="#FF8A00" d="m16.6 8.8-3.2 3.2 3.2 3.2 3.7-2.1c.9-.5.9-1.7 0-2.2z"/><path fill="#FF1744" d="M3.6 2.3c.3-.2.8-.2 1.2 0l11.8 6.5-3.2 3.2z"/>'
            '<path fill="#C3F7F2" d="M3.6 21.7 13.4 12l3.2 3.2-11.8 6.5c-.4.2-.9.2-1.2 0z"/></svg>')

def store_btn(cls="btn-light"):
    return (f'<a class="btn {cls}" href="#get-the-app" aria-disabled="true">{PLAY_SVG}'
            '<span><small>Coming soon</small>Google Play</span></a>')

_I = {
    "offline": '<path d="M2 8.8a15 15 0 0 1 4.2-2.6M10 5.1a15 15 0 0 1 12 3.7M5 12.5a10 10 0 0 1 3.2-2M15.4 10.9a10 10 0 0 1 3.6 1.6M8.5 16a5 5 0 0 1 7 0M12 20h.01M3 3l18 18"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "speaker": '<path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>',
    "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.7-4.3L4 8"/><path d="M4 4v4h4M4 13a8 8 0 0 0 14.7 4.3L20 16"/><path d="M20 20v-4h-4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14a5 5 0 0 1 5.5 5"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.5 3.2 8.2 7.5 9.5 4.3-1.3 7.5-5 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "clock": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
    "wheel": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="1.5"/><path d="M12 3v7.5M4.2 16.5l6.5-3.7M19.8 16.5l-6.5-3.7"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "share": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="m8.2 10.8 7.6-3.6M8.2 13.2l7.6 3.6"/>',
    "bell": '<path d="M6 9a6 6 0 0 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
}
def icon(name, tone=""):
    return (f'<span class="icon {tone}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{_I[name]}</svg></span>')

def nav(active):
    links = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    mlinks = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in [("./", "Home")] + NAV + [("contact.html", "Contact")])
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="./"><img src="img/logo.svg" alt="" width="34" height="34">Spill or Thrill</a>
    <ul class="nav-links">{links}</ul>
    <a class="btn btn-hot btn-nav" href="#get-the-app">Get the app</a>
    <details class="menu">
      <summary aria-label="Menu"><span class="bars"><span></span></span>Menu</summary>
      <nav class="menu-panel" aria-label="Site">{mlinks}<a class="btn btn-hot" href="#get-the-app">Get the app</a></nav>
    </details>
  </div>
</header>'''

CTA = f'''<section class="cta-band" id="get-the-app" aria-labelledby="cta-title">
  <div class="wrap">
    <img class="mark" src="img/logo.svg" alt="Spill or Thrill app icon" width="144" height="144">
    <div>
      <h2 id="cta-title">Coming soon to <span class="spill">Android</span>.</h2>
      <p class="lede">Spill or Thrill is on its way to Google Play. The download link will appear right here when it goes live.</p>
      <div class="ctas">{store_btn()}<a class="btn btn-ghost" href="how-to-play.html">Learn how to play</a></div>
    </div>
  </div>
</section>'''

FOOTER = '''<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="./"><img src="img/logo.svg" alt="" width="34" height="34">Spill or Thrill</a>
        <p>The after-dark party game for 2 to 8 adults. Spill a secret, or take the thrill.</p>
      </div>
      <div><h4>Play</h4><ul>
        <li><a href="games.html">All games</a></li><li><a href="how-to-play.html">How to play</a></li>
        <li><a href="closer.html">Closer for couples</a></li><li><a href="features.html">Features</a></li></ul></div>
      <div><h4>Help</h4><ul>
        <li><a href="faq.html">FAQ</a></li><li><a href="safety.html">Safety and 18+</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h4>Legal</h4><ul>
        <li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms of use</a></li></ul></div>
    </div>
    <div class="foot-base"><span>© 2026 Spill or Thrill. Formerly Truth or Trouble.</span><span class="age">18+ only</span></div>
  </div>
</footer>
<script src="js/site.js"></script>'''

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">')

def head(title, desc):
    return f'''<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12050C">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/logo.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="css/site.css">'''

def page_hero(crumb, eyebrow, title, lede, extra=""):
    return f'''<section class="page-hero">
  <div class="wrap">
    <ol class="crumbs"><li><a href="./">Home</a></li><li aria-current="page">{crumb}</li></ol>
    <p class="eyebrow">{eyebrow}</p>
    <h1>{title}</h1>
    <p class="lede">{lede}</p>{extra}
  </div>
</section>'''

def next_links(prev, nxt):
    return f'''<section class="band" aria-label="Keep reading"><div class="wrap"><div class="next-links">
  <a href="{prev[0]}"><small>← Previous</small><b>{prev[1]}</b></a>
  <a class="r" href="{nxt[0]}"><small>Next →</small><b>{nxt[1]}</b></a>
</div></div></section>'''

def write(fname, title, desc, active, body, cta=True):
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!--page-start-->
{head(title, desc)}
</head>
<body>
{nav(active)}
<main id="main">
{body}
</main>
{CTA if cta else ""}
{FOOTER}
<!--page-end-->
</body>
</html>
'''
    (OUT / fname).write_text(doc)

# ------------------------------------------------------------------ Home
home = f'''<section class="hero" aria-labelledby="hero-title">
  <div class="embers" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
  <div class="wrap">
    <div>
      <h1 id="hero-title" class="wordmark"><span class="spill">Spill</span><span class="or">or</span><span class="thrill">Thrill</span></h1>
      <p class="tagline">Spill a secret, or take the thrill.</p>
      <p class="lede">The after-dark party game for 2 to 8 adults. Pass one phone around, spin for who goes next, and turn up the heat when the room is ready. Plus Closer, just for couples.</p>
      <div class="ctas">{store_btn()}<a class="btn btn-ghost" href="#try">Try a card</a></div>
      <div class="stats" aria-label="At a glance">
        <div><b>14</b><span>games</span></div>
        <div><b>~600</b><span>cards in English</span></div>
        <div><b>5</b><span>languages</span></div>
        <div><b>2–8</b><span>players</span></div>
      </div>
    </div>
    <div class="hero-art">
      <div class="phone"><img src="img/wheel.webp" alt="The Spin the Wheel screen choosing the next player" width="540" height="1200"></div>
      <div class="float-card t" aria-hidden="true"><b>Truth · Bold</b>What would your search history title be if it were a movie?</div>
      <div class="float-card d" aria-hidden="true"><b>Dare · Wild</b>Make up a rap about everyone in the room, one line each.</div>
    </div>
  </div>
</section>

<section class="band" id="try" aria-labelledby="try-title">
  <div class="wrap demo-grid">
    <div>
      <p class="eyebrow">Try it right here</p>
      <h2 id="try-title" style="margin-top:.6rem">Pick your poison.</h2>
      <p class="lede" style="margin-top:1rem">Spill answers a Truth. Thrill takes a Dare. Choose the heat and draw a card from the real deck.</p>
      <div class="controls">
        <div class="choose" role="group" aria-label="Truth or dare">
          <button type="button" id="pick-spill" class="b-spill" aria-pressed="true"><span>Spill</span><small>Answer a Truth</small></button>
          <button type="button" id="pick-thrill" class="b-thrill" aria-pressed="false"><span>Thrill</span><small>Take a Dare</small></button>
        </div>
        <div class="heat" role="group" aria-label="Heat level">
          <button type="button" id="heat-chill" data-heat="chill" aria-pressed="false">Chill<em>1 pt</em></button>
          <button type="button" id="heat-bold" data-heat="bold" aria-pressed="true">Bold<em>2 pt</em></button>
          <button type="button" id="heat-wild" data-heat="wild" aria-pressed="false">Wild<em>3 pt · 18+</em></button>
        </div>
      </div>
    </div>
    <article class="card" id="card" data-kind="truth" aria-live="polite">
      <div class="card-top">
        <div class="who"><span id="who">Asha</span><small>your turn</small></div>
        <div class="chips"><span class="chip k" id="chip-kind">Truth</span><span class="chip" id="chip-heat">Bold</span></div>
      </div>
      <p class="card-text" id="card-text">Asha, what is something you pretended to be good at just to impress people?</p>
      <div class="card-foot"><span class="pts" id="pts">Done +2</span><button type="button" class="again" id="draw">Draw another</button></div>
    </article>
  </div>
</section>

<section class="band alt" aria-labelledby="moods-title">
  <div class="wrap">
    <div class="section-head split">
      <div class="stack"><p class="eyebrow">14 games, 5 moods</p><h2 id="moods-title">Whatever the night turns into.</h2></div>
      <a class="arrow-link" href="games.html">See every game</a>
    </div>
    <div class="grid-3">
      <a class="tile" href="games.html#party"><span class="tag c-party">Party</span><h3>Loud, quick and everyone in.</h3>
        <ul class="pills"><li>Spin the Wheel</li><li>Dare</li><li>Charades</li><li>Hot Seat</li><li>Most Likely To</li></ul></a>
      <a class="tile" href="games.html#fun"><span class="tag c-fun">Fun</span><h3>Easy choices and big laughs.</h3>
        <ul class="pills"><li>This or That</li><li>Would You Rather</li><li>Never Have I Ever</li></ul></a>
      <a class="tile" href="games.html#deep"><span class="tag c-deep">Deep talk</span><h3>Get to know each other.</h3>
        <ul class="pills"><li>Truth</li><li>How Well Do You Know Me</li><li>Love Language Quiz</li></ul></a>
      <a class="tile" href="games.html#couples"><span class="tag c-couples">Romance &amp; couples</span><h3>Just the two of you.</h3>
        <ul class="pills"><li>Couple</li><li>Couple Bingo</li><li>Closer</li></ul></a>
      <a class="tile spicy" href="games.html#spicy"><span class="tag c-spicy">18+ Spicy</span><h3>Wild cards only. No warm-up.</h3>
        <ul class="pills"><li>Spicy Truth or Dare</li><li>Spicy Never Have I Ever</li><li>Spicy Couple</li></ul></a>
      <a class="tile" href="how-to-play.html#heat"><span class="tag c-fun">Heat levels</span><h3>You set how far it goes.</h3>
        <p>Chill is light, Bold is cheekier, Wild is everything. Bolder cards score 1, 2 or 3 points.</p></a>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="start-title">
  <div class="wrap">
    <div class="section-head split">
      <div class="stack"><p class="eyebrow">Up and running in a minute</p><h2 id="start-title">Three taps to the first card.</h2></div>
      <a class="arrow-link" href="how-to-play.html">Full rules</a>
    </div>
    <ol class="steps">
      <li><h3>Pick a game</h3><p>Tap a suggestion on Home to start now, or browse games by mood.</p></li>
      <li><h3>Add the players</h3><p>2 to 8 nicknames with a picture each. Names are saved for next time.</p></li>
      <li><h3>Pass the phone</h3><p>Whoever is named at the top reads the card. Done scores, skip moves on.</p></li>
    </ol>
  </div>
</section>

<section class="band alt" aria-labelledby="screens-title" style="overflow:hidden">
  <div class="wrap section-head"><p class="eyebrow">Inside the app</p><h2 id="screens-title">One phone. The whole room.</h2></div>
  <div class="reel" tabindex="0" aria-label="App screenshots, scroll sideways">
    <figure class="shot"><div class="phone"><img src="img/games.webp" alt="Games screen with Spin the Wheel featured" loading="lazy" width="540" height="1200"></div><figcaption><b>Choose a game</b>Featured picks and every mode in one place.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/wheel.webp" alt="Spin the wheel picking a player" loading="lazy" width="540" height="1200"></div><figcaption><b>Spin the Wheel</b>It picks the player, then Truth or Dare.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/truth.webp" alt="A Bold truth card" loading="lazy" width="540" height="1200"></div><figcaption><b>Answer the card</b>Cards call players by name.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/dare.webp" alt="A Bold dare card" loading="lazy" width="540" height="1200"></div><figcaption><b>Or take the dare</b>Done scores. A skip costs a point.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/heat.webp" alt="Choosing Chill, Bold or Wild" loading="lazy" width="540" height="1200"></div><figcaption><b>Set the heat</b>Chill, Bold or Wild, worth 1, 2 or 3.</figcaption></figure>
  </div>
</section>

<section class="band" aria-labelledby="closer-title" style="background: radial-gradient(50rem 30rem at 20% 0%, rgba(255,143,177,.12), transparent 60%), var(--night)">
  <div class="wrap split">
    <div class="stack">
      <p class="eyebrow">Just for couples</p>
      <h2 id="closer-title">Closer. <span style="color:var(--pink)">A slower game for two.</span></h2>
      <p class="lede">Sixty romantic moments for two consenting partners, each with a simple illustration that shows what to do.</p>
      <ul class="ticks love">
        <li>Starts sweet with slow dances and whispered compliments, then gets warmer.</li>
        <li>Suggestive, never explicit. Ask first, and skip anything for free.</li>
      </ul>
      <a class="arrow-link" href="closer.html">Discover Closer</a>
    </div>
    <figure><img src="img/closer.webp" alt="Three Closer cards: Slow dance, Shoulder massage and Taste test, each with a stick-figure illustration" loading="lazy" width="1400" height="925"></figure>
  </div>
</section>

<section class="band alt" aria-labelledby="feat-title">
  <div class="wrap">
    <div class="section-head split">
      <div class="stack"><p class="eyebrow">The details</p><h2 id="feat-title">Built for a real night in.</h2></div>
      <a class="arrow-link" href="features.html">All features</a>
    </div>
    <div class="grid-3">
      <div class="tile">{icon("offline")}<h3>Works offline</h3><p>No sign-up and no Wi-Fi needed to play.</p></div>
      <div class="tile">{icon("globe", "lilac")}<h3>Five languages</h3><p>English, Hindi, Marathi, Gujarati and Spanish.</p></div>
      <div class="tile">{icon("speaker", "gold")}<h3>Read aloud</h3><p>The phone can read each card to the room.</p></div>
      <div class="tile">{icon("moon", "pink")}<h3>Light or dark</h3><p>Follows your phone, or pick one yourself.</p></div>
      <div class="tile">{icon("trophy", "hot")}<h3>Real stakes</h3><p>Streak bonuses and double-point final rounds.</p></div>
      <div class="tile">{icon("refresh")}<h3>Always fresh</h3><p>Cards you have played go to the back of the deck.</p></div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="adult-title">
  <div class="wrap">
    <div class="adult-box">
      <div class="seal" aria-hidden="true">18+</div>
      <div>
        <h2 id="adult-title">For adults only</h2>
        <p>Spill or Thrill is made for players 18 and over. Wild cards and 18+ Spicy games are clearly marked, and everyone confirms they are an adult first. Spicy never means explicit. Skip anything, any time.</p>
        <a class="arrow-link" href="safety.html">How we keep it safe</a>
      </div>
    </div>
  </div>
</section>'''
write("index.html", "Spill or Thrill",
      "Spill or Thrill is an after-dark truth-or-dare party game for Android. 14 games, three heat levels, five languages, and Closer, a game just for couples. 18+.",
      "./", home)

# ------------------------------------------------------------------ Games
def game(name, sub, desc, sample, label="Sample card", chips=(), spicy=False):
    ch = "".join(f'<span class="chip{" hot" if c in ("18+", "Wild only") else ""}">{c}</span>' for c in chips)
    return f'''<article class="game{" spicy" if spicy else ""}">
  <header><div><h3>{name}</h3><p class="sub">{sub}</p></div><div class="meta">{ch}</div></header>
  <p>{desc}</p>
  <div class="sample"><small>{label}</small>{sample}</div>
</article>'''

def mood(id_, cls, title, blurb, games):
    if len(games) == 5:
        games = [games[0].replace('class="game', 'class="game wide', 1)] + games[1:]
    grid = "grid-3" if len(games) == 3 else "grid-2"
    return f'''<div class="mood-block" id="{id_}">
  <div class="mood-title {cls}"><span class="dot"></span><h2>{title}</h2><p>{blurb}</p></div>
  <div class="{grid}">{"".join(games)}</div>
</div>'''

games_body = page_hero("Games", "14 games, 5 moods", "Every game in the box.",
    "Games are grouped by mood, so you can start loud, get curious and end up somewhere warmer. Each one uses the same heat levels, so the same game can be gentle or bold.",
    '<nav class="jump" aria-label="Moods"><a href="#party">Party</a><a href="#fun">Fun</a><a href="#deep">Deep talk</a><a href="#couples">Romance &amp; couples</a><a href="#spicy">18+ Spicy</a><a href="#chaos">Chaos moments</a></nav>')
games_body += '<section class="band"><div class="wrap">' + "".join([
  mood("party", "c-party", "Party", "Loud, quick and everyone in.", [
    game("Spin the Wheel", "The wheel decides", "Spin to pick who plays, then spin again for Truth or Dare. Everyone gets an even number of turns.", "Riya, truth or dare?", "On screen", ("Featured", "2–8")),
    game("Dare", "Do what the card says", "Do the dare in front of the group. Some dares come with a timer.", "Narrate the next minute of the game like a nature documentary.", chips=("2–8",)),
    game("Charades", "Act it out", "Only the named player reads the card, then acts it out without words. The group shouts guesses before the timer ends.", "Act out: a penguin on ice skates", chips=("60 s timer",)),
    game("Hot Seat", "60 seconds of questions", "The named player sits in the hot seat while the group asks rapid-fire questions until the timer ends.", "Hot seat: Kabir, the group asks you rapid-fire questions about your childhood. Answer fast, no thinking.", chips=("60 s timer",)),
    game("Most Likely To", "Point on three", "Read the question, count to three and everyone points at who fits best. Most votes explains.", "Who is most likely to become famous by accident?"),
  ]),
  mood("fun", "c-fun", "Fun", "Easy choices and big laughs.", [
    game("This or That", "Quick picks", "Two options, no thinking. Tap your pick to see how other players usually choose, then defend it.", "Beach or Mountains? <span class='muted'>· 54% usually pick Beach</span>"),
    game("Would You Rather", "Choose, then defend it", "Pick one of the two options and convince the group you chose right. After you pick, see what share of people usually agree.", "Would you rather have everyone read your messages or hear your thoughts for a day?"),
    game("Never Have I Ever", "Hands up if you have", "Read the line out. Everyone who has done it raises a hand, and the group can ask for the story.", "Never have I ever waved back at someone who was waving at the person behind me."),
  ]),
  mood("deep", "c-deep", "Deep talk", "Get to know each other.", [
    game("Truth", "Answer honestly", "Read the question out loud and answer it truthfully. Skip if you'd rather not.", "Arjun, what is the most awkward first impression someone has had of you?"),
    game("How Well Do You Know Me", "Guess their answer", "The named player secretly thinks of their answer about themselves. Everyone else guesses, then they reveal. Every correct guess scores the card's points.", "Which emoji does Meera send the most?"),
    game("Love Language Quiz", "Find how you feel loved", "Ten quick choices, one person at a time. You get your love language on a card you can share with friends.", "A long walk where we really talk, or a thoughtful present for no reason at all?", "Sample question"),
  ]),
  mood("couples", "c-couples", "Romance &amp; couples", "Just the two of you. These open when exactly 2 people are playing, and skipping is always free.", [
    game("Couple", "For partners", "Questions and dares made for two people who know each other well.", "What is a habit of your partner's you secretly find adorable?", chips=("2 only",)),
    game("Couple Bingo", "How much have you two done?", "A board of things couples do. Tap every square that is true for you two and race for three in a line.", "Cooked a meal together · Have a song that is “ours” · Kissed in the rain", "Sample squares", ("2 only",)),
    game("Closer", "Just the two of you", "A romantic game for two partners. Each card shows the pose and tells you what to do. Ask before any touch, and skip anything at all. <a href='closer.html'>More about Closer</a>.", "Hold hands and look into each other's eyes without talking or laughing until the timer ends.", chips=("2 only", "Illustrated")),
  ]),
  mood("spicy", "c-spicy", "18+ Spicy", "Adults only. These use Wild cards only, and everyone playing confirms they are 18 or older before the game opens.", [
    game("Spicy Truth or Dare", "The wheel, turned up", "Spin to pick who plays, then Truth or Dare, using only Wild cards. Skip anything you like.", "Rohan, what is the funniest way you have embarrassed yourself in front of a crush's friends?", chips=("18+", "Wild only"), spicy=True),
    game("Spicy Never Have I Ever", "Bold confessions", "Read the line out. Everyone who has done it raises a hand. Wild cards only, so expect cheeky stories.", "Never have I ever sent a flirty text and instantly regretted it.", chips=("18+", "Wild only"), spicy=True),
    game("Spicy Couple", "Turn up the heat", "Flirty questions and dares for partners, Wild cards only. Ask first, and skip anything at all.", "Describe your partner in exactly three words and explain each.", chips=("18+", "2 only"), spicy=True),
  ]),
]) + '''<div class="mood-block" id="chaos">
  <div class="mood-title c-fun"><span class="dot"></span><h2>Chaos moments</h2><p>Every few turns the game drops a group moment on everyone. Switch them off in Settings if you want a calmer game.</p></div>
  <div class="grid-3">
    <div class="tile"><span class="tag c-party">Seat swap</span><p>Everyone swap seats with the person across from them. Last one seated reads the next card out loud.</p></div>
    <div class="tile"><span class="tag c-party">Freeze</span><p>Everybody freeze in the pose you are in. Whoever moves first reads the next card in a dramatic voice.</p></div>
    <div class="tile"><span class="tag c-party">Compliment chain</span><p>Starting with the player on the left, each person gives the next one a sincere compliment.</p></div>
  </div>
</div></div></section>''' + next_links(("./", "Home"), ("how-to-play.html", "How to play"))
write("games.html", "Games · Spill or Thrill", "All 14 Spill or Thrill games by mood: Party, Fun, Deep talk, Romance & couples and 18+ Spicy, with a sample card for each.", "games.html", games_body)

# ------------------------------------------------------------------ How to play
htp = page_hero("How to play", "Rules", "How to play.",
    "One phone, passed around the room. Here is everything from the first tap to the final score.",
    '<nav class="jump" aria-label="On this page"><a href="#start">Getting started</a><a href="#heat">Heat levels</a><a href="#scoring">Scoring</a><a href="#turn">A turn</a><a href="#settings">Settings</a></nav>')
htp += '''<section class="band" id="start"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Getting started</p><h2>Five steps, then you're playing.</h2></div>
  <ol class="steps five">
    <li><h3>Choose a language</h3><p>Pick it on first launch. Menus and cards follow it, and you can change it in Settings.</p></li>
    <li><h3>Confirm you're 18+</h3><p>Everyone playing should be an adult. You confirm once each time the app opens.</p></li>
    <li><h3>Start in one tap</h3><p>Tap a game under Suggested tonight and add names later, or tap Play game.</p></li>
    <li><h3>Add players</h3><p>Choose 2 to 8 players, type nicknames and tap a picture to change it.</p></li>
    <li><h3>Pick a game</h3><p>Choose a mood, a game, the heat and how many rounds: 8, 10, 15 or 20.</p></li>
  </ol>
</div></section>

<section class="band alt" id="heat"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Heat levels</p><h2>Set the heat.</h2><p class="lede">Every game uses the same three levels. Bolder cards score more.</p></div>
  <div class="levels">
    <div class="level"><b>Chill</b><span>Light and easy. Perfect for a first round or a new group.</span><span class="p">1 point a card</span></div>
    <div class="level"><b>Bold</b><span>Cheekier and more personal.</span><span class="p">2 points a card</span></div>
    <div class="level wild"><b class="thrill">Wild</b><span>Everything, including the boldest cards. 18+.</span><span class="p">3 points a card</span></div>
  </div>
</div></section>

<section class="band" id="scoring"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Scoring</p><h2>Raise the stakes.</h2><p class="lede">Scores are just for fun. The game keeps a scoreboard for the night and crowns a winner at the end.</p></div>
  <div class="table-wrap"><table>
    <thead><tr><th scope="col">What happens</th><th scope="col">Points</th><th scope="col">Notes</th></tr></thead>
    <tbody>
      <tr><td>Complete a card</td><td><b>+1 / +2 / +3</b></td><td>Chill, Bold or Wild.</td></tr>
      <tr><td>Second card in a row</td><td><b>+1 bonus</b></td><td>Streak bonus on top of the card.</td></tr>
      <tr><td>Third card in a row and beyond</td><td><b>+2 bonus</b></td><td>The streak bonus tops out here.</td></tr>
      <tr><td>Final rounds (showdown)</td><td><b>Double</b></td><td>About the last quarter of the game scores double.</td></tr>
      <tr><td>Skip in a party game</td><td><b>−1</b></td><td>Never takes a score below zero. The turn clock running out counts as a skip.</td></tr>
      <tr><td>Skip in a couples game</td><td><b>0</b></td><td>Skipping is always free in Couple, Couple Bingo and Closer.</td></tr>
      <tr><td>Report a card</td><td><b>0</b></td><td>The card is hidden for good on this phone, at no cost.</td></tr>
      <tr><td>How Well Do You Know Me</td><td><b>Card points each</b></td><td>Every player who guesses right scores.</td></tr>
    </tbody>
  </table></div>
</div></section>

<section class="band alt" id="turn"><div class="wrap split">
  <div class="stack">
    <p class="eyebrow">A turn</p><h2>What a turn looks like.</h2>
    <ul class="ticks">
      <li>The player named at the top holds the phone. Cards often call people by name.</li>
      <li>Read the card out, or tap the speaker to have it read aloud.</li>
      <li>Answer cards are on a 30-second clock, which you can switch off.</li>
      <li>Some dares have their own timer. Tap Start timer when you're ready.</li>
      <li>Tap <b>Done</b> to score or <b>Skip</b> to pass. Then hand the phone on.</li>
      <li>Every 4 to 6 turns a chaos moment pulls the whole group in.</li>
    </ul>
  </div>
  <div class="phone" style="width:min(17rem,100%)"><img src="img/dare.webp" alt="A dare card with Skip and Done buttons" loading="lazy" width="540" height="1200"></div>
</div></section>

<section class="band" id="settings"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Settings</p><h2>Make it yours.</h2></div>
  <div class="grid-3">
    <div class="tile">{I_globe}<h3>Language</h3><p>Switch the app and cards between five languages.</p></div>
    <div class="tile">{I_moon}<h3>Theme</h3><p>Auto follows your phone. Or choose Light or Dark.</p></div>
    <div class="tile">{I_speaker}<h3>Read cards aloud</h3><p>Or tap the speaker on any single card.</p></div>
    <div class="tile">{I_clock}<h3>Turn clock</h3><p>30 seconds to answer, or it counts as a skip.</p></div>
    <div class="tile">{I_spark}<h3>Chaos moments</h3><p>Group events every few turns. On by default.</p></div>
    <div class="tile">{I_bell}<h3>Sound and vibration</h3><p>Beeps on new cards and timers, plus haptics.</p></div>
  </div>
</div></section>'''.format(I_globe=icon("globe", "lilac"), I_moon=icon("moon", "pink"), I_speaker=icon("speaker", "gold"),
                           I_clock=icon("clock", "hot"), I_spark=icon("spark"), I_bell=icon("bell", "gold"))
htp += next_links(("games.html", "Games"), ("closer.html", "Closer"))
write("how-to-play.html", "How to play · Spill or Thrill", "Rules for Spill or Thrill: setup, heat levels, scoring with streaks and double-point rounds, turns and settings.", "how-to-play.html", htp)

# ------------------------------------------------------------------ Closer
closer = page_hero("Closer", "Just for couples", "Closer. <span style=\"color:var(--pink)\">A slower game for two.</span>",
    "A romantic, non-explicit game for exactly two consenting adult partners. Every card has a pink-and-blue illustration that shows you what to do.")
closer += f'''<section class="band"><div class="wrap split">
  <figure><img src="img/closer.webp" alt="Three Closer cards: Slow dance, Shoulder massage and Taste test" width="1400" height="925"></figure>
  <div class="stack">
    <h2>Before you start</h2>
    <p class="muted">Closer opens with a short promise you both agree to.</p>
    <ul class="ticks love">
      <li>Ask before any touch or kiss.</li>
      <li>Either of you can skip a card or stop at any time, no reason needed. Skipping never costs points.</li>
      <li>Nothing here involves undressing. Keep it sweet and romantic.</li>
    </ul>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Three heat levels</p><h2>From sweet to warm.</h2><p class="lede">Twenty cards at each level. Real cards from the game, with sample names.</p></div>
  <div class="grid-3">
    <article class="game"><header><div><h3>Chill</h3><p class="sub">Sweet and talky</p></div><span class="chip">1 pt</span></header>
      <div class="sample" style="border-left-color:var(--pink)"><small>Card</small>Riya, give Arjun three compliments that have nothing to do with looks.</div></article>
    <article class="game"><header><div><h3>Bold</h3><p class="sub">Closer and slower</p></div><span class="chip">2 pt</span></header>
      <div class="sample" style="border-left-color:var(--pink)"><small>Card · 90 s</small>Arjun, give Riya a slow shoulder and neck massage. Riya says when to go softer or stronger.</div></article>
    <article class="game spicy"><header><div><h3>Wild</h3><p class="sub">Warm, never graphic</p></div><span class="chip hot">3 pt · 18+</span></header>
      <div class="sample"><small>Card</small>Riya, describe in a whisper how you would like your next date night to end. Keep it romantic, not graphic.</div></article>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><p class="eyebrow">More for two</p><h2>Other games for couples.</h2></div>
  <div class="grid-3">
    <a class="tile" href="games.html#couples">{icon("heart", "pink")}<h3>Couple</h3><p>Questions and dares for two people who know each other well.</p><span class="arrow-link">See game</span></a>
    <a class="tile" href="games.html#couples">{icon("spark", "gold")}<h3>Couple Bingo</h3><p>Tap every square that is true for you two and race for three in a line.</p><span class="arrow-link">See game</span></a>
    <a class="tile" href="games.html#deep">{icon("share", "lilac")}<h3>Love Language Quiz</h3><p>Ten quick choices each, then share your result as an image.</p><span class="arrow-link">See game</span></a>
  </div>
</div></section>'''
closer += next_links(("how-to-play.html", "How to play"), ("features.html", "Features"))
write("closer.html", "Closer · Spill or Thrill", "Closer is a romantic, non-explicit game for two consenting partners inside Spill or Thrill, with an illustration on every card.", "closer.html", closer)

# ------------------------------------------------------------------ Features
feats = [
  ("offline", "", "Works offline", "No account, no sign-up and no Wi-Fi needed to play. Everything you need is on the phone."),
  ("users", "gold", "2 to 8 players", "Pass one phone around. Nicknames and pictures are saved, so next time starts faster."),
  ("wheel", "hot", "Spin the Wheel", "Spin to pick who plays, then spin again for Truth or Dare. Turns stay even."),
  ("bolt", "hot", "Suggested tonight", "Home suggests three games and starts one in a single tap. Add names later."),
  ("globe", "lilac", "Five languages", "English, हिन्दी, मराठी, ગુજરાતી and Español, for both the app and the cards."),
  ("speaker", "gold", "Read aloud", "Turn on read-aloud, or tap the speaker on any card, and the phone reads it to the room."),
  ("moon", "pink", "Light and dark themes", "Auto follows your phone's setting. Dark is kinder in a dim room."),
  ("trophy", "hot", "Scoring with stakes", "Streak bonuses, a one-point skip cost, double-point final rounds and a night's scoreboard."),
  ("clock", "", "Turn clock and timers", "A 30-second answer clock you can switch off, plus timed dares, charades and hot seats."),
  ("spark", "gold", "Chaos moments", "Every few turns the whole group gets pulled into a quick challenge."),
  ("refresh", "", "Fresh cards first", "The app remembers what you have played, so regulars see new cards first. You can reset it any time."),
  ("share", "lilac", "Share your result", "Love Language Quiz results become an image you can share through your phone's share sheet."),
  ("flag", "pink", "Report a card", "Hide any card for good on your phone. Reporting never costs points."),
  ("shield", "", "Clear 18+ labels", "Wild cards and 18+ Spicy games are marked, with an adults-only check before they open."),
  ("bag", "gold", "Remove ads once", "The app is supported by ads. A one-time purchase removes them for good, and you can restore it."),
]
fb = page_hero("Features", "Features", "Everything in the app.",
    "Built for real nights with real people: one phone, no sign-up, and as much or as little heat as the room wants.")
fb += '<section class="band"><div class="wrap"><div class="grid-3">' + "".join(
    f'<div class="tile">{icon(i, t)}<h3>{h}</h3><p>{p}</p></div>' for i, t, h, p in feats) + '</div></div></section>'
fb += '''<section class="band alt" style="overflow:hidden">
  <div class="wrap section-head"><p class="eyebrow">Screens</p><h2>Take a look around.</h2></div>
  <div class="reel" tabindex="0" aria-label="App screenshots, scroll sideways">
    <figure class="shot"><div class="phone"><img src="img/games.webp" alt="Games screen" loading="lazy" width="540" height="1200"></div><figcaption><b>Games</b>Featured picks and every mode.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/heat.webp" alt="Difficulty and card language" loading="lazy" width="540" height="1200"></div><figcaption><b>Heat and language</b>Set both before you start.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/wheel.webp" alt="Spin the wheel" loading="lazy" width="540" height="1200"></div><figcaption><b>The wheel</b>Picks the next player.</figcaption></figure>
    <figure class="shot"><div class="phone"><img src="img/truth.webp" alt="Truth card" loading="lazy" width="540" height="1200"></div><figcaption><b>Truth</b>Score as you go.</figcaption></figure>
  </div>
</section>'''
fb += next_links(("closer.html", "Closer"), ("safety.html", "Safety and 18+"))
write("features.html", "Features · Spill or Thrill", "Spill or Thrill features: offline play, 2 to 8 players, five languages, read-aloud, themes, scoring, chaos moments and more.", "features.html", fb)

# ------------------------------------------------------------------ Safety
sb = page_hero("Safety", "Safety and 18+", "Bold, never unsafe.",
    "Spill or Thrill is made for adults who want a cheeky night, not an uncomfortable one. These rules are built into the game.")
sb += f'''<section class="band"><div class="wrap">
  <div class="adult-box">
    <div class="seal" aria-hidden="true">18+</div>
    <div><h2>Adults only</h2>
      <p>Everyone playing must be 18 or older. The app asks you to confirm this when it opens. 18+ Spicy games ask again, for everyone in the room, before they start. Wild cards carry an 18+ label wherever they appear.</p></div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <div class="section-head"><p class="eyebrow">House rules</p><h2>The rules every game follows.</h2></div>
  <div class="grid-2">
    <div class="tile">{icon("shield")}<h3>Skip anything, any time</h3><p>No reason needed. In party games a skip costs one point. In couples games it is always free.</p></div>
    <div class="tile">{icon("heart", "pink")}<h3>Consent first</h3><p>Closer is for two consenting adult partners. Ask before any touch or kiss, and either of you can stop at any time.</p></div>
    <div class="tile">{icon("lock", "gold")}<h3>Keep it private and safe</h3><p>Never share private info, contact strangers, share intimate media, drink anything you don't want to, or do anything unsafe.</p></div>
    <div class="tile">{icon("flag", "hot")}<h3>Report a card</h3><p>Tap Report card and choose a reason: offensive, unsafe, too explicit or doesn't make sense. It is skipped for free and never shows again on that phone.</p></div>
    <div class="tile">{icon("spark", "lilac")}<h3>Spicy, not explicit</h3><p>Even the boldest cards stay playful. Nothing in the game involves undressing or explicit content.</p></div>
    <div class="tile">{icon("bag")}<h3>No ads beside 18+ content</h3><p>Banners and video ads never appear next to Wild cards or 18+ Spicy games. Cards themselves never show ads.</p></div>
  </div>
  <p class="muted" style="margin-top:1.5rem">Scores are just for fun and have no value.</p>
</div></section>'''
sb += next_links(("features.html", "Features"), ("faq.html", "FAQ"))
write("safety.html", "Safety · Spill or Thrill", "How Spill or Thrill keeps an 18+ party game safe: adults-only checks, consent rules, free skips and card reporting.", "safety.html", sb)

# ------------------------------------------------------------------ FAQ
def qa(q, a):
    return f'<details><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>'
faq = page_hero("FAQ", "Questions", "Frequently asked questions.",
    'Can\'t find your answer? <a href="contact.html">Get in touch</a>.')
faq += '<section class="band"><div class="wrap narrow">' + f'''
<div class="faq-group"><h2>The game</h2><div class="faq">
{qa("What is Spill or Thrill?", "An offline, pass-the-phone party game for adults. Spill means answering a Truth, Thrill means taking a Dare, and there are 14 games in all, from Charades to a romantic game for couples.")}
{qa("How many people can play?", "2 to 8 players on one phone. Couples games, including Closer, are for exactly 2.")}
{qa("Is it only truth or dare?", 'No. There are 14 games across five moods, including Would You Rather, Never Have I Ever, Most Likely To, Hot Seat, Charades, How Well Do You Know Me and a Love Language Quiz. <a href="games.html">See them all</a>.')}
{qa("What do Chill, Bold and Wild mean?", "They set how cheeky the cards get. Chill is light, Bold is more personal, and Wild includes everything and is 18+. Bolder cards score 1, 2 or 3 points.")}
{qa("How long is a game?", "You choose 8, 10, 15 or 20 rounds before you start.")}
{qa("Who was Truth or Trouble?", "That was the game's earlier name. It is the same game with a new name and a new look.")}
</div></div>
<div class="faq-group"><h2>Safety and comfort</h2><div class="faq">
{qa("Is it explicit?", "No. Spicy cards are flirty and bold, but nothing involves undressing or explicit content. Closer is romantic and suggestive at most.")}
{qa("What if someone doesn't want to do a card?", "They skip it, no questions asked. In party games a skip costs one point. In couples games it is free. You can also report a card to hide it for good.")}
{qa("Why is it 18+?", "Some cards are about dating, crushes and flirting, so the game is made for adults. The app asks players to confirm they are 18 or older.")}
</div></div>
<div class="faq-group"><h2>The app</h2><div class="faq">
{qa("Where can I download it?", "Spill or Thrill is coming soon to Google Play for Android. The link will appear on this site when it is live.")}
{qa("Is it on iPhone?", "Not yet. It is Android only for now.")}
{qa("Does it need the internet?", "No. You can play fully offline. The internet is only used for ads and for the optional purchase that removes them.")}
{qa("Is it free?", "The game is supported by ads, which never appear on the card screen. A one-time purchase removes ads for good.")}
{qa("Which languages are there?", "English, Hindi, Marathi, Gujarati and Spanish, for both the menus and the cards.")}
{qa("Will we see the same cards every time?", "The app remembers what you have played and shows new cards first. You can reset this in Settings with Forget played cards.")}
{qa("Do I need an account?", "No. There is no sign-up. Names, settings and played cards stay on your phone.")}
</div></div>''' + '</div></section>'
faq += next_links(("safety.html", "Safety and 18+"), ("contact.html", "Contact"))
write("faq.html", "FAQ · Spill or Thrill", "Answers about Spill or Thrill: players, heat levels, safety, languages, offline play, ads and downloads.", "faq.html", faq)

# ------------------------------------------------------------------ Contact
cb = page_hero("Contact", "Contact", "Say hello.",
    "Questions, ideas for new cards, or something that didn't feel right? We read everything.")
cb += f'''<section class="band"><div class="wrap grid-2">
  <div class="tile">{icon("mail")}<h3>Email us</h3>
    <p>The support address will be listed here when the app launches on Google Play.</p>
    <div class="copy-row"><code id="support-email">Support email coming soon</code></div>
  </div>
  <div class="tile">{icon("flag", "hot")}<h3>Report a card</h3>
    <p>The fastest way is inside the app: tap <b>Report card</b> on any card and pick a reason. It is hidden at once and never shows again on that phone.</p>
  </div>
  <div class="tile">{icon("spark", "gold")}<h3>Suggest a card</h3>
    <p>Have a truth, dare or Closer moment you'd love to see? Send it over and tell us which heat level it fits.</p>
  </div>
  <div class="tile">{icon("shield")}<h3>Privacy questions</h3>
    <p>Read the <a href="privacy.html">privacy policy</a>, or email us to ask about your data.</p>
  </div>
</div></section>'''
write("contact.html", "Contact · Spill or Thrill", "How to contact Spill or Thrill, report a card or suggest new ones.", "contact.html", cb)

# ------------------------------------------------------------------ Privacy
pb = page_hero("Privacy policy", "Legal", "Privacy policy.", "Last updated 28 November 2026.")
pb += '''<section class="band"><div class="wrap"><div class="prose">
<p class="note"><b>Draft.</b> This policy describes how the app works today. Have it reviewed before you publish on Google Play, and add your support email.</p>
<p>Spill or Thrill ("the app", "we") is a party game for Android. This policy explains what information the app uses and why. In short: you don't create an account, and the game itself works offline on your phone.</p>
<h2>Information kept on your phone</h2>
<p>To make the game work, the app saves the following on your device only. We do not receive it.</p>
<ul>
  <li>Your language, theme, sound, vibration, read-aloud, turn clock and chaos settings.</li>
  <li>Player nicknames and the profile pictures chosen from the app's built-in set.</li>
  <li>Which cards you have played, so new cards come first, and which cards you reported, so they stay hidden.</li>
  <li>Whether you bought the one-time "Remove ads" purchase.</li>
</ul>
<p>You can clear played cards in Settings, or remove everything by clearing the app's storage or uninstalling it.</p>
<h2>Advertising</h2>
<p>The app shows ads through Google AdMob. Google may collect device identifiers, such as your advertising ID, approximate location from your IP address, and information about ad interactions, in order to show and measure ads. Ads never appear on the card screen or next to 18+ content.</p>
<p>Where the law requires it, for example in the EEA and the UK, the app asks for your consent with Google's User Messaging Platform before ads load. You can change your choice any time in Settings under <b>Privacy choices</b>. Learn more in <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses information from apps that use its services</a>.</p>
<h2>Purchases</h2>
<p>The optional "Remove ads" purchase is handled by Google Play Billing. We do not receive your payment details. Google Play tells the app only whether the purchase was made.</p>
<h2>Card reports</h2>
<p>Reporting a card hides it on your phone. If the app offers to send the report by email, it opens your own email app with the card and reason filled in, and nothing is sent unless you send it.</p>
<h2>Children</h2>
<p>The app is for adults aged 18 and over and is not directed at children. We do not knowingly collect information from anyone under 18.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may have rights to access, correct or delete personal data, and to withdraw consent. Because the game keeps your data on your phone, you can delete it yourself at any time. For advertising data, use Privacy choices in the app or your device's ad settings.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update the date at the top of this page.</p>
<h2>Contact</h2>
<p>Questions about privacy? See the <a href="contact.html">contact page</a>.</p>
</div></div></section>'''
write("privacy.html", "Privacy policy · Spill or Thrill", "How the Spill or Thrill app handles your information.", "", pb, cta=False)

# ------------------------------------------------------------------ Terms
tb = page_hero("Terms of use", "Legal", "Terms of use.", "Last updated 28 November 2026.")
tb += '''<section class="band"><div class="wrap"><div class="prose">
<p class="note"><b>Draft.</b> Have these terms reviewed before you publish.</p>
<h2>1. Who can play</h2>
<p>Spill or Thrill is for adults aged 18 and over. By using the app you confirm that you and everyone you play with are at least 18.</p>
<h2>2. Play responsibly</h2>
<ul>
  <li>Every card is optional. Skip anything you do not want to do.</li>
  <li>Only do what is safe, legal and comfortable for everyone involved. Ask before any physical contact, and stop when anyone asks.</li>
  <li>Never share private information, contact strangers, share intimate media or drink anything you don't want to.</li>
</ul>
<p>You are responsible for your own actions while playing. We are not responsible for what players choose to say or do.</p>
<h2>3. Scores</h2>
<p>Points and scores are just for fun and have no monetary or other value.</p>
<h2>4. Purchases</h2>
<p>The one-time "Remove ads" purchase is sold through Google Play and follows Google Play's terms and refund policies. You can restore it from Settings on the same Google account.</p>
<h2>5. The app and its content</h2>
<p>The app, its cards, illustrations, logo and name belong to Spill or Thrill. You may use the app for personal, non-commercial play. Please don't copy, resell or redistribute its content.</p>
<h2>6. No warranty</h2>
<p>The app is provided as it is. We work to keep it running well, but we can't promise it will always be free of errors.</p>
<h2>7. Changes</h2>
<p>We may update these terms. If we do, we will change the date at the top of this page.</p>
<h2>8. Contact</h2>
<p>See the <a href="contact.html">contact page</a>.</p>
</div></div></section>'''
write("terms.html", "Terms of use · Spill or Thrill", "The terms for using the Spill or Thrill app.", "", tb, cta=False)

# ------------------------------------------------------------------ 404
nf = '''<section class="page-hero" style="min-height:50vh"><div class="wrap">
  <p class="eyebrow">404</p><h1>This card got skipped.</h1>
  <p class="lede">The page you're looking for isn't here. No points lost.</p>
  <div class="ctas" style="margin-top:1rem"><a class="btn btn-hot" href="./">Back to home</a><a class="btn btn-ghost" href="games.html">See the games</a></div>
</div></section>'''
write("404.html", "Page not found · Spill or Thrill", "This page could not be found.", "", nf)
print("ok")
