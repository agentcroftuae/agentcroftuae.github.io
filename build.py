# Writes the five static pages of Larkwick, an invented shop used for testing.
from pathlib import Path
P=Path(__file__).parent
SC=[("Rain on Slate","#5c7489","Wet stone, moss and a little smoke. The first ten minutes after a downpour."),
("Kitchen Garden","#5f8a4e","Tomato leaf, basil and warm soil. Green, fresh and not at all sweet."),
("Woodshed","#9a5b34","Split cedar, resin and cold air. The one people buy for themselves."),
("Late Plum","#7a2f57","Dark plum, clove and red wine. Best from October, and at dinner."),
("Sunday Linen","#7f8fc4","Clean cotton, pear and a hint of iris. Quiet enough for a bedroom."),
("Harbour Wall","#2f7f86","Sea salt, driftwood and lemon peel. A cold day out, minus the parking.")]
def candle(c,w=150):
    return f'<svg viewBox="0 0 120 150" width="{w}" aria-hidden="true"><path d="M60 12c9 11 12 17 12 24a12 12 0 0 1-24 0c0-7 3-13 12-24z" fill="#ff9e6d"/><path d="M60 24c4 6 6 9 6 13a6 6 0 0 1-12 0c0-4 2-7 6-13z" fill="#ffe3a6"/><path d="M60 46v14" stroke="#33203a" stroke-width="3"/><rect x="22" y="58" width="76" height="82" rx="9" fill="{c}"/><rect x="22" y="58" width="76" height="13" rx="6" fill="#fff" opacity=".35"/><rect x="34" y="86" width="52" height="36" rx="3" fill="#fff"/><path d="M42 99h36M48 109h24" stroke="{c}" stroke-width="4" stroke-linecap="round"/></svg>'
NAV=[("shop.html","Shop"),("refills.html","Refills"),("about.html","About"),("delivery.html","Delivery and help")]
def page(f,title,desc,body):
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in NAV)
    (P/f).write_text(f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#3b1f3f">
<meta property="og:site_name" content="Larkwick"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" href="logo-mark.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Karla:wght@400;600&family=Young+Serif&display=swap">
<link rel="stylesheet" href="style.css"></head><body>
<header><a class="brand" href="index.html"><img src="logo-mark.png" alt="Larkwick logo" width="38" height="38">Larkwick</a><nav aria-label="Main">{nav}</nav></header>
<main>{body}</main>
<footer><p class="test"><strong>Larkwick is not a real shop.</strong> It was invented to test software. Nothing here is for sale and no orders can be placed.</p></footer>
</body></html>
''',encoding="utf-8",newline="\n")
card=lambda n,c,d:f'<li>{candle(c)}<h3>{n}</h3><p>{d}</p><p class="price">£18 <span>220g, about 45 hours</span></p></li>'
page("index.html","Larkwick | Refillable soy candles, hand-poured in Derbyshire","Small-batch soy candles in jars you keep. Scents from real British places, poured by hand in Derbyshire, with refills from £12.",
f'''<section class="hero"><div><h1>Keep the jar. Refill the candle.</h1><p>Hand-poured soy candles that smell of real places: a wet slate roof, a tomato plant, a woodshed in January. When yours burns down, we send a refill and the jar stays on your shelf.</p><p><a class="btn" href="shop.html">See the six scents</a> <a href="refills.html">How refills work</a></p></div><div class="shelf">{candle("#7a2f57",190)}{candle("#5c7489",150)}{candle("#5f8a4e",170)}</div></section>
<section><h2>This winter's favourites</h2><ul class="grid">{"".join(card(*SC[i]) for i in (2,3,0))}</ul></section>
<section class="band"><div><h2>Why people come back</h2><p>Two thirds of a candle's cost to the planet is the jar. So we made one worth keeping, and a refill that drops straight in. It costs £12 instead of £18 and takes about a minute.</p></div><div><h2>Made by two people</h2><p>Nell pours and Tom packs, in a small workshop near Matlock. We make around 300 candles a week, in small batches, and every one is checked by hand before it leaves.</p></div></section>
<section><h2>Good to know</h2><ul class="facts"><li><b>Soy wax and cotton wicks.</b> No paraffin and no dyes.</li><li><b>Free UK delivery over £40.</b> Otherwise it is £3.95, in two to three working days.</li><li><b>Gift sets from £46.</b> Three scents, wrapped, with a note in your words.</li></ul></section>
<section><h2>Not sure which one?</h2><p>For a kitchen, try Kitchen Garden, because it cuts through cooking without fighting it. For a bedroom, choose Sunday Linen, the quietest of the six. For a hallway or a big room, Woodshed and Harbour Wall carry the furthest. If you are buying for someone else and have no idea what they like, Rain on Slate is the one people say they never expected to love.</p><p>Still stuck? Order the gift set, keep your favourite and give the other two away. We will not tell anyone.</p></section>
<section><h2>Questions we get a lot</h2><h3>Can I refill the jar myself with another brand?</h3><p>You can try, but ours is a slightly unusual size, so most refills will rattle. Ours drop straight in, and there is no wax to melt on the hob.</p><h3>How strong are they?</h3><p>Strong enough to notice when you walk in, gentle enough to eat dinner beside. We test every batch in an ordinary living room with the door open.</p><h3>Are they safe around pets?</h3><p>Keep any candle out of reach and the room aired. If your pet has breathing trouble, ask your vet first.</p><h3>Do you sell to shops?</h3><p>Not at the moment. Selling direct keeps the refill at £12, and it means we hear from the people who burn them.</p></section>
<section><h2>The letter</h2><p>Once a month Nell writes a short letter about what we are making, which scent is nearly ready and what went wrong in the workshop. New scents go to letter readers first, usually a week before everyone else, and there is one offer a season rather than one a day.</p></section>
<section><h2>What people tell us</h2><p>Mostly that the jar has ended up holding pens, teaspoons or a small cactus. We take that as a compliment, although we would still rather sell you a refill. The other thing we hear is that the scents are quieter than expected at first and then missed when they are gone. That is exactly how we want them to be, so we have never made a stronger version, however often we are asked.</p></section>''')
page("shop.html","Shop all candles | Larkwick","Six refillable soy candles, £18 each, and a three-candle gift set for £46.",
f'''<h1>Six scents, one good jar</h1><p class="lead">Every candle is £18 and burns for about 45 hours. Not sure where to start? Woodshed is our best seller, and Sunday Linen is the gentlest.</p><ul class="grid">{"".join(card(*s) for s in SC)}</ul>
<section class="band"><div><h2>Gift set of three, £46</h2><p>Pick any three scents. We wrap them, add a handwritten note and leave the prices off.</p></div><div><h2>Workplace and wedding orders</h2><p>We take orders of 20 candles or more with four weeks' notice.</p></div></section>''')
page("refills.html","Candle refills from £12 | Larkwick","Keep your jar and refill it for £12. Drops straight in, no melting and no mess.",
'''<h1>Refill it in about a minute</h1><p class="lead">A refill costs £12, comes without a jar and burns for the same 45 hours.</p><ol class="steps"><li><h3>Clean the jar</h3><p>Pour in hot water, wait for the last of the wax to float, then wipe the jar dry.</p></li><li><h3>Drop in the refill</h3><p>It arrives as a solid candle, slightly smaller than the jar. No melting needed.</p></li><li><h3>Light it</h3><p>Let the first burn reach the edges, so that it settles into the glass.</p></li></ol><h2>Refill club</h2><p>Choose how often you want one and we post it before you run out. Members pay £11 a refill, and can skip or stop whenever they like.</p>''')
page("about.html","About Larkwick | Candles made by two people","Nell and Tom make refillable soy candles by hand in a small workshop near Matlock, Derbyshire.",
'''<h1>It started with a smell nobody sold</h1><p class="lead">In 2023 Nell wanted a candle that smelled like her grandad's greenhouse. She could find plenty called "garden", and none that smelled like one.</p><p>So she made it, badly, about forty times. Kitchen Garden was the forty-first. Friends asked for one, then their friends did, and by the next Christmas the kitchen was no longer big enough.</p><p>Today it is Nell and Tom, a small workshop near Matlock, and six scents. We sell mostly online, with a few markets in November and December.</p><h2>What we care about</h2><ul class="facts"><li><b>Scents that are true.</b> If it is called Rain on Slate, it should smell of rain on slate.</li><li><b>Less to throw away.</b> The jar is meant to outlive a dozen candles.</li><li><b>Plain talk.</b> We tell you what is in it, how long it lasts and who will like it.</li></ul>''')
page("delivery.html","Delivery and help | Larkwick","UK delivery costs, returns and candle care from Larkwick.",
'''<h1>Delivery and help</h1><h2>Delivery</h2><p>UK delivery is £3.95 and takes two to three working days. It is free over £40. We do not post outside the UK yet.</p><h2>Returns</h2><p>Send back anything unlit within 30 days for a full refund. If it arrives broken, we replace it without asking for the pieces.</p><h2>Getting the most from your candle</h2><ul class="facts"><li><b>Trim the wick</b> to about 5mm before each burn.</li><li><b>Burn it for two hours or more</b> the first time.</li><li><b>Stop at the last centimetre</b> of wax, then order a refill.</li></ul>''')
