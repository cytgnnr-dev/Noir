from engine import *

# ================================================================ COVER
COVER = f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 30% 25%,#ffd9ea 0%,#ff9fcc 38%,#ff4fa3 70%,#e81f80 100%)"></div>
<div style="position:absolute;left:-30mm;top:-20mm;width:150mm;height:90mm;border-radius:50%;background:radial-gradient(ellipse at center,rgba(255,255,255,.55),rgba(255,255,255,0) 70%)"></div>
<div style="position:absolute;top:12mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-weight:800;font-size:6.6pt;letter-spacing:.32em;text-transform:uppercase;color:#1a0f13">
  <span>Edition 01</span><span>The Creator Issue</span><span>2026</span></div>
<div style="position:absolute;top:17mm;left:16mm;right:16mm;height:1.2pt;background:#1a0f13"></div>
<div style="position:absolute;top:24mm;left:12mm;right:12mm">{chrome('BITCH', 300, '100%', vb=(1000, 300), spacing=6)}</div>
<div style="position:absolute;top:84mm;left:0;right:0;text-align:center;font-family:Bodoni;font-style:italic;font-weight:500;font-size:46pt;line-height:1;color:#1a0f13">of</div>
<div style="position:absolute;top:100mm;left:12mm;right:12mm">{chrome('CONTENT', 222, '100%', vb=(1000, 232), spacing=4)}</div>
<div style="position:absolute;top:152mm;left:0;right:0;display:flex;justify-content:center">
  <div style="background:#1a0f13;color:#fff;border-radius:20mm;padding:2.6mm 7mm;font-family:Anton;font-size:15pt;letter-spacing:.2em">THE TIKTOK GROWTH GUIDE</div></div>
<div style="position:absolute;top:171mm;left:0;right:0;text-align:center;font-family:Bodoni;font-style:italic;font-size:17pt;color:#1a0f13">Create. Post. Grow. Repeat.</div>
<div style="position:absolute;left:18mm;top:190mm;width:78mm">
  <div style="font-family:Anton;font-size:16pt;line-height:1.05;color:#fff;text-shadow:0 .4mm 0 #b0125e">SLIDESHOWS<br>THAT SLAY</div>
  <div style="font-size:7.8pt;color:#1a0f13;margin:1mm 0 5mm;line-height:1.4">The slide-by-slide formula for photo posts people actually swipe through</div>
  <div style="font-family:Anton;font-size:16pt;line-height:1.05;color:#fff;text-shadow:0 .4mm 0 #b0125e">CAPTIONS, SOUNDS<br>&amp; THE FIRST SECOND</div>
  <div style="font-size:7.8pt;color:#1a0f13;margin:1mm 0 5mm;line-height:1.4">How to stop the scroll and start the comments</div>
  <div style="font-family:Bodoni;font-style:italic;font-size:15pt;line-height:1.1;color:#1a0f13">+ the exclusive<br>caption collection</div>
</div>
<div style="position:absolute;left:122mm;top:186mm;transform:rotate(7deg)">{phone('POV: you finally<br>stopped posting<br>for nobody', 'cream', emo='📱', dots=6, on=0)}</div>
<div style="position:absolute;left:108mm;top:178mm;transform:rotate(-14deg)">{bow('24mm', '#fff')}</div>
<div style="position:absolute;left:170mm;top:252mm;transform:rotate(12deg)">{diamond('16mm', '#eef0f3')}</div>
<div style="position:absolute;left:24mm;top:52mm">{sparkle('9mm', '#fff')}</div>
<div style="position:absolute;left:165mm;top:146mm">{starburst('80|CAPTIONS|INSIDE', '31mm', '#0e0b0c', '#fff', 12, fs=12)}</div>
<div style="position:absolute;left:176mm;top:90mm">{sparkle('7mm', '#fff')}</div>
<div style="position:absolute;left:160mm;top:140mm">{star('5mm', '#1a0f13')}</div>
<div style="position:absolute;left:96mm;top:262mm">{sparkle('5mm', '#fff')}</div>
<div style="position:absolute;left:16mm;bottom:12mm;display:flex;align-items:flex-end;gap:3mm">{barcode('#1a0f13')}<span style="font-size:5.8pt;letter-spacing:.28em;color:#1a0f13;font-weight:800">DIGITAL EDITION</span></div>
'''
page(COVER, cls='hot', bare=True)

# ================================================================ INSIDE COVER
page(f'''
<div style="position:absolute;inset:0;background:var(--cream)"></div>
<div style="position:absolute;top:36mm;left:0;right:0;display:flex;justify-content:center">{bow('30mm')}</div>
<div style="position:absolute;top:66mm;left:0;right:0;text-align:center">
  <div style="font-family:Anton;font-size:34pt;letter-spacing:.06em;color:#0e0b0c">BITCH <span style="font-family:Bodoni;font-style:italic;font-weight:500;color:#ff2e8f">of</span> CONTENT</div>
  <div style="font-weight:800;font-size:7.4pt;letter-spacing:.4em;color:#0e0b0c;margin-top:2mm">THE TIKTOK GROWTH GUIDE</div>
  <div style="font-family:Bodoni;font-style:italic;font-size:14pt;color:#ff2e8f;margin-top:4mm">Create. Post. Grow. Repeat.</div>
</div>
<div style="position:absolute;left:36mm;right:36mm;bottom:26mm;font-size:7.3pt;line-height:1.65;color:#6e5a61;text-align:center">
  <p style="font-weight:800;letter-spacing:.3em;color:#0e0b0c;font-size:6.4pt">FIRST EDITION &nbsp;·&nbsp; 2026</p>
  <p>© 2026 Bitch of Content. All rights reserved. No part of this publication may be reproduced, shared or resold without written permission,
  except for short quotations in reviews. Licensed for the personal use of the purchaser — please don’t forward it to your group chat, however much they beg.</p>
  <p><b>The honest bit.</b> This guide is educational. It shares strategies, frameworks and experience — not promises. TikTok performance is unpredictable:
  algorithms change, trends move and no method can guarantee views, followers, virality or income. Results depend on your content, your niche, your consistency and plenty of factors nobody controls.</p>
  <p>TikTok is a trademark of its respective owner. This guide is independent and not affiliated with, endorsed or sponsored by TikTok or ByteDance.
  App features and menu names change often; where this guide describes them, it does so in general terms.</p>
</div>''', bare=True)


# ================================================================ CONTENTS (late-rendered)
def contents(n):
    rows = ''
    for i, pg in enumerate(PAGES, start=1):
        t = pg['toc']
        if t and t[0].isdigit():
            rows += (f'<a href="#p{i}" style="display:grid;grid-template-columns:15mm 1fr 14mm;align-items:baseline;padding:2.15mm 0;border-bottom:.6pt solid #3a2a30">'
                     f'<span style="font-family:Anton;font-size:15pt;color:#ff2e8f">{t[0]}</span>'
                     f'<span style="font-family:Bodoni;font-weight:500;font-size:14.5pt;color:#fff">{t[1]}</span>'
                     f'<span style="text-align:right;font-weight:800;font-size:7.4pt;letter-spacing:.2em;color:#f9d3e3">{i:02d}</span></a>')
    sp = find_page('insights')
    qz = find_page('quiz')
    return f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 70% 40% at 80% 10%,#3a1d2a 0%,#0e0b0c 65%)"></div>
<div style="position:absolute;top:14mm;left:18mm;width:120mm">{chrome('CONTENTS', 150, '100%', vb=(760, 165), anchor='start', spacing=4)}</div>
<div style="position:absolute;top:22mm;right:18mm">{sparkle('8mm', '#ff2e8f')}</div>
<div style="position:absolute;top:44mm;left:18mm;right:18mm;font-family:Bodoni;font-style:italic;font-size:13pt;color:#f3c7d9">Everything you need, in the order you need it. Tap a chapter to jump there.</div>
<div style="position:absolute;top:56mm;left:18mm;right:18mm">{rows}
<a href="#p{sp}" style="display:flex;justify-content:space-between;align-items:center;margin-top:5mm;background:#ff2e8f;border-radius:4mm;padding:3mm 5mm;color:#fff">
<span><span style="font-weight:800;font-size:6.4pt;letter-spacing:.28em">SPECIAL SECTION &nbsp;</span><span style="font-family:Bodoni;font-style:italic;font-size:13pt">Real-World Creator Insights: Growing With Slideshows</span></span>
<span style="font-weight:800;font-size:7.4pt;letter-spacing:.2em">{sp:02d}</span></a>
<a href="#p{qz}" style="display:flex;justify-content:space-between;align-items:center;margin-top:2.5mm;background:#f9d3e3;border-radius:4mm;padding:3mm 5mm;color:#0e0b0c">
<span><span style="font-weight:800;font-size:6.4pt;letter-spacing:.28em">THE MAGAZINE QUIZ &nbsp;</span><span style="font-family:Bodoni;font-style:italic;font-size:13pt">What’s your content era?</span></span>
<span style="font-weight:800;font-size:7.4pt;letter-spacing:.2em">{qz:02d}</span></a></div>
<div style="position:absolute;bottom:10mm;left:18mm;right:18mm;display:flex;justify-content:space-between;font-size:6.2pt;letter-spacing:.28em;color:#a8949b">
<span>CREATE. POST. GROW. REPEAT.</span><span class="pill" style="background:#fff;color:#0e0b0c"><i></i>{n:02d}</span></div>'''


page(contents, cls='black', bare=True)

# ================================================================ 01 WELCOME
CH = '01 · Welcome'
chapter_cover(1, 'Welcome to<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">Bitch of Content</em>', 'The Welcome Issue',
              [('THE HONEST TRUTH', 'Why nobody can promise you a viral video'), ('THE MINDSET', 'Thinking like a creator, not a lottery player'),
               ('HOW TO USE THIS GUIDE', 'Read it, do it, repeat it')], 'ch1', 'Welcome to Bitch of Content', deco='bow', badge='START|HERE!')

page(head('Hello, gorgeous', 'Welcome to <em>the club.</em>',
          'You’re here because you want your content to actually go somewhere. Good. Let’s be honest with each other from page one.') + '''
<div class="cols">
<p>Being a “bitch of content” has nothing to do with being mean. It means being <b>unapologetic about creating</b>: posting the slideshow even though your cousin might see it, testing the idea that feels a little too specific, showing up again after a quiet week instead of deleting the app in a dramatic huff.</p>
<p>It means treating your account like a creative project with a strategy behind it — not a slot machine you feed photos into and pray.</p>
<h3>Let’s get one thing straight</h3>
<p>Nobody can promise you a viral video. Not me, not the guru with the ring light, not the girl whose third post somehow hit the For You page of half the internet. TikTok is <b>unpredictable</b>. The same post can flop on Tuesday and fly on Thursday. Trends die overnight. The algorithm changes without sending you a memo.</p>
<p>What you <i>can</i> control is everything that improves your odds: how well you understand your audience, how strong your first slide is, how good your captions are, how consistently you show up and how honestly you look at your results. That is what this guide is about.</p>
<h3>Why slideshows?</h3>
<p>Photo slideshows are one of the most accessible formats on TikTok. You don’t need to talk to the camera, learn complicated editing or film yourself in public. You need good pictures, a sharp idea, strong text and the right sound. This guide covers video too, but gives slideshows the spotlight they deserve.</p>
</div>
''' + box('The diva disclaimer', '<p>Everything in this guide is a strategy, a framework or an experience — never a guarantee. If someone sells you “guaranteed viral”, hold onto your wallet and walk away in your best heels.</p>', 'dark'),
     chapter=CH)

page(head('How this works', 'Your guide, <em>your rules.</em>') + '''
<div class="g3" style="margin-bottom:4mm">
 <div class="card"><span class="n">01</span><h3>Read in order</h3><p class="small">Chapters build on each other: algorithm first, then identity, then slideshows, captions, sounds and strategy.</p></div>
 <div class="card"><span class="n">02</span><h3>Do the exercises</h3><p class="small">Every chapter ends with something to do. Reading about posting is not posting, babe.</p></div>
 <div class="card"><span class="n">03</span><h3>Come back often</h3><p class="small">Use the checklists before you post and the caption collection whenever you’re stuck.</p></div>
</div>
<h4>The house rules <b>of Bitch of Content</b></h4>
<div class="g2" style="gap:3mm 8mm">''' + ol([
    '<b>Specific beats generic.</b> “Outfits I love” is a topic. “Outfits that say ‘I have my life together’ but I don’t” is content.',
    '<b>The first slide is the whole audition.</b> If it doesn’t stop the scroll, nothing else gets seen.',
    '<b>Consistency beats intensity.</b> Three posts a week for three months beats thirty posts in one panicked week.']) + ol([
    '<b>Data is feedback, not a verdict.</b> A flop is information. Read it, learn, post again.',
    '<b>Be generous.</b> Give people something: a laugh, a feeling, an idea, a reason to send it to a friend.',
    '<b>Never fake it.</b> No fake giveaways, fake numbers or misleading hooks. Your reputation is your brand.'], 3) + '''</div>
''' + box('Exercise · Your starting point', '''<p>Before you read on, write down three things in your notes app — no overthinking:</p>
<div class="g3" style="gap:4mm;margin-top:2mm"><div><p class="small"><b>1.</b> Why do you want to grow?</p>''' + lines(2) + '''</div>
<div><p class="small"><b>2.</b> What do you want people to feel?</p>''' + lines(2) + '''</div>
<div><p class="small"><b>3.</b> How many posts a week can you really manage?</p>''' + lines(2) + '</div></div>'),
     chapter=CH)


# ================================================================ QUIZ
QZ = [
    ('It’s posting day. What’s happening?', 'The slideshow is ready, it’s great — and then it gets 200 views.', 'You post whatever you made today. Yesterday a recipe, today a rant.', 'It’s been in drafts for 9 days. The font isn’t right yet.'),
    ('Your first slide usually says…', 'Something beautiful but vague, like “autumn mood”.', 'Whatever’s trending this week.', 'You’ve rewritten it 14 times and still hate it.'),
    ('Your profile grid looks like…', 'A gorgeous gallery nobody visits.', 'Six different accounts in a trench coat.', 'Three posts. Very curated. Very lonely.'),
    ('When a post flops, you…', 'Feel confused — it was SO good.', 'Change your whole niche the next day.', 'Take it as a sign to stop posting for a while.'),
    ('Your captions are mostly…', 'Aesthetic one-liners and a sparkle emoji.', 'Whatever comes to mind, plus #fyp.', 'Long, careful, edited — if you post at all.'),
    ('Your analytics…', 'You check views, then close the app sadly.', 'What analytics?', 'You’d need posts to have analytics, babe.'),
]
qrows = ''.join(
    f'<div class="nb" style="margin-bottom:3.2mm"><div style="font-family:Bodoni;font-weight:700;font-size:12.5pt;color:#0e0b0c;margin-bottom:1.2mm"><span style="font-family:Anton;color:#ff2e8f;margin-right:2mm">{k:02d}</span>{q}</div>'
    + ''.join(f'<div style="display:flex;gap:2mm;font-size:8.2pt;line-height:1.35;margin:0 0 .9mm 8mm"><span style="flex:none;width:4.4mm;height:4.4mm;border-radius:50%;background:#0e0b0c;color:#fff;font-weight:800;font-size:6.4pt;display:flex;align-items:center;justify-content:center">{L}</span><span>{a}</span></div>'
              for L, a in zip('ABC', ans)) + '</div>'
    for k, (q, *ans) in enumerate(QZ, start=1))
RES = [('A', 'The Hidden Gem', 'Your content is good — it just isn’t getting stopped for. You need sharper hooks and more specific first slides.', 'Ch. 08 · 06 · 04'),
       ('B', 'The Chaos Queen', 'Energy: unmatched. Direction: missing. Viewers don’t know why to follow. You need a niche and a system.', 'Ch. 03 · 11 · 10'),
       ('C', 'The Perfectionist', 'Your drafts are a museum. Done beats perfect — the algorithm can’t recommend a post that doesn’t exist.', 'Ch. 11 · 12 · 09')]
rcards = ''.join(f'<div class="card" style="padding:3.6mm 4.2mm"><div style="display:flex;align-items:center;gap:2mm;margin-bottom:1.2mm"><span style="font-family:Anton;font-size:9pt;background:#ff2e8f;color:#fff;border-radius:2mm;padding:.4mm 2mm">MOSTLY {L}</span></div>'
                 f'<h3 style="margin:0 0 1mm">{t}</h3><p class="small" style="margin:0 0 1.5mm">{d}</p><p class="tiny" style="margin:0"><b style="color:#ff2e8f;background:none">Start with:</b> {c}</p></div>' for L, t, d, c in RES)
page(f"""<div style="display:flex;justify-content:space-between;align-items:flex-start">
<div><div class="kicker">{sparkle('2.6mm')}The magazine quiz</div><h2 style="font-size:34pt">What’s your <em>content era?</em></h2>
<p class="lead" style="max-width:120mm;margin-bottom:4mm">Be honest. Circle one answer per question, count your letters — and find out which chapters to read twice.</p></div>
<div style="margin-top:-2mm">{starburst('TAKE THE|QUIZ!', '30mm', '#ff2e8f', '#fff', 8, fs=15)}</div></div>
<div style="columns:2;column-gap:8mm">{qrows}</div>
<h4 style="margin-top:1mm">Your <b>results</b></h4><div class="g3" style="gap:3.5mm">{rcards}</div>
<p class="tiny" style="margin-top:3mm">A tie? Congratulations, you’re a hybrid. Read both — and take the quiz again in 30 days.</p>""",
     cls='pink', chapter='Quiz · Your Content Era', toc=('Q', 'Quiz: What’s your content era?'), anchor='quiz')

# ================================================================ 02 ALGORITHM
CH = '02 · The Algorithm'
chapter_cover(2, 'Understanding TikTok<br><em style="font-style:italic;font-weight:500">&amp; Its Algorithm</em>', 'The Algorithm Issue',
              [('HOW THE FYP WORKS', 'What TikTok actually says about its recommendations'), ('THE SIGNALS', 'Watch time, swipes, shares, saves &amp; more'),
               ('MYTH BUSTING', 'Shadowbans, hashtags &amp; the follower myth')], 'ch2', 'Understanding TikTok and Its Algorithm', hot=True, deco='diamond', badge='MYTHS|BUSTED')

RINGS = '''<svg viewBox="0 0 520 200" width="100%" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke-width="1.2"><circle cx="100" cy="100" r="92" stroke="#f9d3e3"/><circle cx="100" cy="100" r="66" stroke="#ff8fc4"/><circle cx="100" cy="100" r="40" stroke="#ff2e8f"/></g>
<circle cx="100" cy="100" r="16" fill="#ff2e8f"/>
<g font-family="Anton" font-size="9" letter-spacing="1.6" text-anchor="middle" fill="#0e0b0c"><text x="100" y="103" fill="#fff" font-size="7">POST</text>
<text x="100" y="56">TEST</text><text x="100" y="30">EXPAND</text><text x="100" y="14" fill="#6e5a61">WIDER</text></g>
<g font-size="9.4" fill="#2a1f23">
<text x="220" y="34" font-family="Anton" font-size="12" fill="#ff2e8f">1 · SHOW IT TO A FEW</text><text x="220" y="49">A new post is shown to a limited group of viewers first.</text>
<text x="220" y="82" font-family="Anton" font-size="12" fill="#ff2e8f">2 · WATCH WHAT THEY DO</text><text x="220" y="97">Do they stay, swipe through, like, comment, share, save?</text>
<text x="220" y="130" font-family="Anton" font-size="12" fill="#ff2e8f">3 · SHOW IT TO MORE — OR NOT</text><text x="220" y="145">Strong reactions: more people with similar interests.</text>
<text x="220" y="160">Weak reactions: distribution slows down.</text></g>
</svg>'''

page(head('Decoding the FYP', 'How TikTok <em>decides</em>',
          'The For You page isn’t magic and it isn’t personal. It’s a recommendation system trying to keep each viewer happy.') + '''
<div class="cols">
<p>Every time you post, TikTok has to answer one question: <i>who would enjoy this?</i> To find out, a new post is generally shown to a small group of viewers first — some followers, but often many people who have never seen you before. How they react helps decide whether it gets shown to more people with similar interests.</p>
<p>TikTok has publicly explained that its recommendations are based on <b>user interactions</b> (like the posts people like, share, comment on, and watch to the end), <b>content information</b> (captions, sounds, hashtags) and, with less weight, <b>device and account settings</b> such as language and country. It has also stated that follower count and an account’s previous high-performing posts are <b>not direct factors</b> in its recommendations.</p>
<p>Translation: every post gets its own audition. A small account can reach far beyond its followers — and a big account can still flop. That is fantastic news for you.</p>
</div>
<div class="box cream" style="padding:5mm 5mm 3mm">''' + RINGS + '''<p class="tiny" style="margin:1mm 0 0">A simplified model for understanding — not an official diagram of TikTok’s internal system, which nobody outside the company knows in detail.</p></div>
''' + box('Read this twice', '<p>You can’t control the algorithm. You can only influence <b>what viewers do</b> with your post. Every chapter in this guide is really about one thing: giving people a reason to stop, stay and react.</p>', 'dark'),
     chapter=CH)

page(head('The signals', 'What viewers <em>tell TikTok</em>') + table(
    ['Signal', 'What it suggests', 'How you influence it'], [
        ['Staying / watching', 'The post held attention.', 'A strong first slide or second, no filler, a payoff at the end.'],
        ['Swiping through slides', 'The story pulled people forward.', 'Slides that build on each other and make people curious about the next one.'],
        ['Rewatching', 'Something was worth seeing twice.', 'Dense text, a twist on the last slide, a loop back to the start.'],
        ['Comments', 'The post started a conversation.', 'Opinions, “which one are you?”, relatable confessions.'],
        ['Shares', 'It says something about the viewer or a friend.', 'Content people send with “this is literally you”.'],
        ['Saves', 'It’s worth keeping.', 'Lists, tips, outfit ideas, routines, recipes.'],
        ['Follows', 'Viewers want more of you.', 'A clear niche and a reason to come back (Ch. 10).'],
        ['Quick swipe-aways', 'It didn’t match the viewer.', 'Honest hooks, a clear audience, a strong first moment.'],
    ], ['22%', '33%', '45%']) + '''
<h4>Myths, <b>busted</b></h4>
<div class="g2" style="gap:3mm">
 <div class="card"><h3>“I need followers first.”</h3><p class="small">Follower count isn’t a direct recommendation factor. Each post is tested on its own merits.</p></div>
 <div class="card"><h3>“The right hashtags make me viral.”</h3><p class="small">Hashtags help describe your post. They don’t replace a post people want to see.</p></div>
 <div class="card"><h3>“One flop means I’m shadowbanned.”</h3><p class="small">Usually the post just didn’t connect. Check your notifications and the Community Guidelines if you suspect a real restriction.</p></div>
 <div class="card"><h3>“Delete and repost to fix it.”</h3><p class="small">A new version with a better first slide is almost always the smarter move.</p></div>
</div>''', chapter=CH)
