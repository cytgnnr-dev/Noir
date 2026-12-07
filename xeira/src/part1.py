from engine import *

MARK = '''<svg viewBox="0 0 200 200" width="{w}" height="{w}" xmlns="http://www.w3.org/2000/svg">
<circle cx="100" cy="100" r="70" fill="none" stroke="#d9b2b7" stroke-width="{s}"/>
<circle cx="100" cy="100" r="78" fill="none" stroke="#5a464a" stroke-width="{s}"/>
<line x1="38" y1="38" x2="162" y2="162" stroke="#f1e2d9" stroke-width="{s}"/>
<line x1="162" y1="38" x2="38" y2="162" stroke="#f1e2d9" stroke-width="{s}"/>
<path d="M100 92 C100.4 97 103 99.6 108 100 C103 100.4 100.4 103 100 108 C99.6 103 97 100.4 92 100 C97 99.6 99.6 97 100 92Z" fill="#f1e2d9"/>
</svg>'''


def mark(w='34mm', s=0.8):
    return MARK.format(w=w, s=s)


# ---------------------------------------------------------------- COVER
RG_DEF = '<defs><linearGradient id="rg" x1="0" y1="0" x2="0.25" y2="1"><stop offset="0" stop-color="#fbefe8"/><stop offset=".45" stop-color="#e6c5c3"/><stop offset=".72" stop-color="#c3979c"/><stop offset="1" stop-color="#f0dcd4"/></linearGradient></defs>'
ROSEGOLD = "background:linear-gradient(175deg,#fbefe8 0%,#e6c5c3 45%,#c3979c 70%,#f0dcd4 100%);-webkit-background-clip:text;background-clip:text;color:transparent"
COVER = f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 65% 50% at 50% 42%,#221a1c 0%,#0d0b0c 60%,#070708 100%)"></div>
<div style="position:absolute;inset:9mm;border:.5pt solid #3a3033;border-radius:2mm"></div>
<div style="position:absolute;left:37mm;right:37mm;top:36mm;height:214mm;border:.7pt solid #8f6f74;border-radius:68mm 68mm 0 0"></div>
<div style="position:absolute;left:41mm;right:41mm;top:40mm;height:210mm;border:.5pt solid #3a3033;border-radius:64mm 64mm 0 0"></div>
<div style="position:absolute;top:19mm;left:20mm;right:20mm;display:flex;justify-content:space-between;font-size:6.6pt;letter-spacing:.5em;text-transform:uppercase;color:#ecdccf">
  <span>XEIRA</span><span style="color:#8f6f74;letter-spacing:.34em">Edition 01 &nbsp;·&nbsp; 2026</span></div>
<div style="position:absolute;top:62mm;left:0;right:0;display:flex;justify-content:center">{mark('40mm', .7)}</div>
<div style="position:absolute;top:30mm;left:96.5mm">{spark('7mm', '#ecdccf')}</div>
<div style="position:absolute;top:100mm;left:150mm">{spark('3.2mm', '#d9b2b7')}</div>
<div style="position:absolute;top:84mm;left:52mm">{spark('2.4mm', '#8f6f74')}</div>
<div style="position:absolute;top:226mm;left:58mm">{spark('2.6mm', '#d9b2b7')}</div>
<div style="position:absolute;top:118mm;left:0;right:0;text-align:center">
  <div style="font-family:Cormorant;font-style:italic;font-size:28pt;color:#d9b2b7;line-height:1">The</div>
  <svg viewBox="0 0 600 130" style="width:150mm;height:32.5mm;display:block;margin:1mm auto 0" xmlns="http://www.w3.org/2000/svg">{RG_DEF}
  <text x="306" y="108" text-anchor="middle" font-family="Cormorant" font-weight="300" font-size="140" letter-spacing="15" fill="url(#rg)">XEIRA</text></svg>
  <div style="font-size:10.5pt;letter-spacing:1.05em;color:#ecdccf;margin:1mm 0 0 1.05em;font-weight:300">METHOD</div>
  <div style="display:flex;align-items:center;justify-content:center;gap:3mm;margin:10mm auto 7mm"><i style="width:12mm;height:.5pt;background:#8f6f74"></i>{spark('3mm')}<i style="width:12mm;height:.5pt;background:#8f6f74"></i></div>
  <div style="font-family:Cormorant;font-style:italic;font-size:17pt;line-height:1.3;color:#ead8d3">The Art of Turning Relatable Content<br>Into Viral Reach.</div>
</div>
<div style="position:absolute;bottom:22mm;left:20mm;right:20mm;border-top:.5pt solid #3a3033;padding-top:5mm;display:flex;justify-content:space-between;align-items:center;font-size:6.2pt;letter-spacing:.34em;text-transform:uppercase;color:#bfa3a6">
  <span>The 5R Method</span>{spark('2mm')}<span>30-Day Challenge</span>{spark('2mm')}<span>100 Ideas &nbsp;·&nbsp; 50 Hooks</span></div>
'''
page(COVER, cls='deep', bare=True)

# ---------------------------------------------------------------- COPYRIGHT
page(f'''
<div style="position:absolute;top:40mm;left:0;right:0;display:flex;justify-content:center">{mark('18mm', 1)}</div>
<div style="position:absolute;top:70mm;left:0;right:0;text-align:center">
  <svg viewBox="0 0 600 50" style="width:140mm;height:11.7mm;display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg">{RG_DEF}
  <text x="304" y="38" text-anchor="middle" font-family="Cormorant" font-weight="400" font-size="40" letter-spacing="6" fill="url(#rg)">THE XEIRA METHOD</text></svg>
  <div style="font-family:Cormorant;font-style:italic;font-size:14pt;color:#d9b2b7;margin-top:2mm">The Art of Turning Relatable Content Into Viral Reach.</div>
</div>
<div style="position:absolute;left:40mm;right:40mm;bottom:28mm;font-size:7.3pt;line-height:1.65;color:#8d8d94;text-align:center">
  <p style="color:#d9b2b7;letter-spacing:.3em;text-transform:uppercase;font-size:6.2pt">First Edition &nbsp;·&nbsp; 2026</p>
  <p>© 2026 XEIRA. All rights reserved. No part of this publication may be reproduced, distributed or transmitted in any form
  without prior written permission, except for brief quotations in reviews. This copy is licensed for the personal use of the purchaser.</p>
  <p><b style="color:#b9b9bf;font-weight:500">Disclaimer.</b> This book is an educational guide. Its strategies are frameworks for thinking about,
  creating and testing content — not promises. Reach on any platform depends on many factors outside anyone’s control,
  including algorithm changes, timing and audience behavior. No views, followers or income are guaranteed.</p>
  <p>TikTok is a trademark of its respective owner. This book is independent and is not affiliated with, endorsed or sponsored by TikTok or ByteDance.
  Platform features and menu names change over time; where this book describes them, it describes them in general terms.</p>
</div>''', cls='deep', bare=True)


# ---------------------------------------------------------------- TOC (rendered late: needs page numbers)
def toc(n):
    rows = ''
    for i, pg in enumerate(PAGES, start=1):
        if pg['toc'] and pg['toc'][0].isdigit():
            num, title = pg['toc']
            rows += (f'<a href="#p{i}" style="display:flex;align-items:baseline;gap:5mm;padding:2.05mm 0;border-bottom:.5pt solid #222226">'
                     f'<span style="font-family:Cormorant;font-style:italic;font-size:14pt;color:#d9b2b7;width:9mm">{num}</span>'
                     f'<span style="font-family:Cormorant;font-size:15.5pt;color:#f3f2ef;flex:1">{title}</span>'
                     f'<span style="font-size:7.6pt;letter-spacing:.2em;color:#b9b9bf">{i:02d}</span></a>')
    bonus = ''
    for i, pg in enumerate(PAGES, start=1):
        if pg['toc'] and pg['toc'][0].startswith('B'):
            bonus += (f'<a href="#p{i}" style="display:flex;justify-content:space-between;padding:1.6mm 0;border-bottom:.5pt solid #222226;font-size:8.4pt">'
                      f'<span>{pg["toc"][1]}</span><span style="letter-spacing:.2em;color:#b9b9bf;font-size:7.4pt">{i:02d}</span></a>')
    extra = ''
    for key in ('begin', 'final'):
        try:
            i = find_page(key)
        except KeyError:
            continue
        extra += (f'<a href="#p{i}" style="display:flex;justify-content:space-between;padding:1.6mm 0;border-bottom:.5pt solid #222226;font-size:8.4pt">'
                  f'<span>{PAGES[i-1]["toc"][1]}</span><span style="letter-spacing:.2em;color:#b9b9bf;font-size:7.4pt">{i:02d}</span></a>')
    return f'''
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:5mm">
  <div><div class="kicker">Contents</div><h2 style="margin:0">Inside <em>the method</em></h2></div>
  <div class="tiny" style="text-align:right;max-width:60mm">Twelve chapters, one framework,<br>and a vault of ready-to-use material.</div>
</div>
{rows}
<div class="g2" style="margin-top:6mm;grid-template-columns:1.6fr 1fr;gap:9mm">
  <div><h4 style="margin-top:0">The Bonus Vault</h4><div style="columns:2;column-gap:6mm">{bonus}</div></div>
  <div><h4 style="margin-top:0">Also inside</h4>{extra}</div>
</div>'''


page(toc, chapter='Contents')

# ---------------------------------------------------------------- BEFORE YOU BEGIN
page(section_head('A note before you begin', 'Nobody can promise you <em>a viral video.</em>',
                  'Not a course, not a coach, not this book. What can be learned is the craft underneath it.') + '''
<div class="cols">
<p>Some videos make people stop scrolling, recognize themselves and send the video to a friend. Others, with the same lighting and the same trending sound, disappear without a trace. The difference is rarely luck and almost never equipment. It is a set of decisions — about what you show, how you open, how you structure the next fifteen seconds and what you do once the video is live.</p>
<p>This book is about those decisions. It focuses on one kind of content in particular: <b>relatable content</b>, the videos that make viewers think <i>“that’s literally me.”</i> It is the most accessible strategy for small accounts, because it requires attention rather than resources.</p>
<h3>How to read this book</h3>
<p><b>Chapters 01–04</b> build the thinking: what XEIRA stands for, how TikTok distributes videos, who you are creating for and why relatability works.</p>
<p><b>Chapter 05</b> is the core: the 5R Method. Come back to it often — every later chapter connects to it.</p>
<p><b>Chapters 06–11</b> are the practical toolkit: hooks, shareable formats, video structure, posting strategy, analytics and common mistakes.</p>
<p><b>Chapter 12</b> turns everything into a 30-day plan. The <b>Bonus Vault</b> gives you the raw material: ideas, hooks, prompts, a calendar, a checklist and templates.</p>
</div>
<div class="rule"></div>
<div class="g3">
  <div class="card"><span class="n">i.</span><h3>No fake numbers</h3><p class="small">You won’t find invented screenshots, follower counts or income claims here. Examples are illustrations, not trophies.</p></div>
  <div class="card"><span class="n">ii.</span><h3>No “secret hacks”</h3><p class="small">Everything in this book is explained, so you understand <i>why</i> it works and can adapt it when the platform changes.</p></div>
  <div class="card"><span class="n">iii.</span><h3>Always an action</h3><p class="small">Every chapter ends in something to do. Keep a notes app open — the exercises only work if you actually write.</p></div>
</div>''', chapter='Before you begin', toc=('X', 'A note before you begin'), anchor='begin')

# ================================================================ 01 THE XEIRA STORY
CH = '01 — The XEIRA Story'
chapter_opener(1, 'The XEIRA <em>Story</em>',
               'Every account starts with a single decision: what it wants people to feel.',
               ['Where XEIRA began', 'The turning point', 'The mirror philosophy', 'The four XEIRA principles'],
               'ch1', 'The XEIRA Story', 0)

page(section_head('The beginning', 'It started with <em>a feeling,</em> not a strategy.') + '''
<div class="cols">
<p>XEIRA began the way most accounts begin: small, quiet and unsure of its direction. A few videos here, a trend there, the familiar cycle of posting something, checking it too often and wondering why it didn’t travel.</p>
<p>The turning point wasn’t a new camera, a trending sound or a posting hack. It was a decision about <b>direction</b>. Instead of trying to look interesting, the account started capturing the moments people actually live — the wave at someone who wasn’t waving at you, the mental rehearsal before a phone call, the “I’ll start on Monday” that never quite starts.</p>
<p>Within roughly a week of committing to that direction, the account’s reach grew noticeably. Videos began traveling beyond the people who already followed, and the response felt different: viewers weren’t just watching, they were recognizing themselves.</p>
<p>That week didn’t prove that XEIRA had found a magic formula. It proved something more useful: <b>relatability is a lever.</b> When people see themselves in a video, they behave differently. They watch until the end. They comment with their own version of the story. They send it to the person it reminds them of.</p>
<p>Those behaviors are exactly what short-form platforms are designed to notice and reward. Seen that way, growth stops being a mystery and becomes a question of craft: how do you create that moment of recognition on purpose, again and again?</p>
<p>This book is the answer XEIRA has built since — a method for doing deliberately what most creators only stumble into by accident.</p>
</div>
<div class="pull">“People don’t share what impresses them. They share what explains them.”<small>The idea behind XEIRA</small></div>
''' + callout('A note on honesty', '''<p>A strong first week is encouraging, but it is not proof of a universal system — and it would be dishonest to present it that way. What follows is a framework: a structured way of thinking, creating and testing, built on how short-form platforms respond to viewer behavior. Use it, adapt it, and judge it by your own results.</p>'''),
     chapter=CH)

page(section_head('The philosophy', 'Windows <em>&amp;</em> mirrors',
                  'Most content asks to be admired. Relatable content asks to be recognized.') + '''
<div class="cols">
<p>Picture two kinds of videos. The first is a <b>window</b>: it shows a life the viewer doesn’t have — the flawless morning routine, the dream apartment, the perfect body of work. Windows can be beautiful and they can perform well, but they demand something to show off, and they quietly invite comparison.</p>
<p>The second is a <b>mirror</b>: it reflects the viewer’s own life back at them, sharper and funnier than they could have put it themselves. A mirror needs no budget and no status. It needs observation, honesty and timing — which is why it is the most democratic strategy on the platform, and why small accounts can compete with it.</p>
</div>''' + table(['', 'Window content', 'Mirror content'], [
    ['The viewer thinks', '“I want that.”', '“That’s me.”'],
    ['Typical reaction', 'Admire, save, move on', 'Comment, tag, share'],
    ['What it requires', 'Resources, status, aesthetics', 'Observation, honesty, timing'],
    ['Main risk', 'Comparison fatigue', 'Being too generic'],
], widths=['26%', '37%', '37%']) + '''
<h4>The four XEIRA principles</h4>
<div class="g2" style="gap:4mm">
 <div class="card"><span class="n">01</span><h3>Specific beats general</h3><p class="small">“Being tired” is a topic. “Re-reading the same email four times because your brain refuses to load” is a moment. Moments travel.</p></div>
 <div class="card"><span class="n">02</span><h3>Honest beats perfect</h3><p class="small">Viewers forgive imperfect lighting. They don’t forgive feeling sold to. Real reactions carry more weight than polished ones.</p></div>
 <div class="card"><span class="n">03</span><h3>Systems beat luck</h3><p class="small">One video can go well by accident. An account grows when you understand why it went well and can repeat the conditions.</p></div>
 <div class="card"><span class="n">04</span><h3>Patience beats panic</h3><p class="small">Deleting, rebranding and changing niche after three quiet videos resets the learning. Give each experiment a fair chance.</p></div>
</div>''', chapter=CH)

# ================================================================ 02 UNDERSTANDING TIKTOK
CH = '02 — Understanding TikTok'
chapter_opener(2, 'Understanding <em>TikTok</em>',
               'Before you can create for the feed, you have to understand how the feed decides.',
               ['How a video finds its audience', 'The signals that matter', 'How viewers really scroll', 'Myths worth forgetting'],
               'ch2', 'Understanding TikTok', 1)

RINGS = '''<svg viewBox="0 0 520 300" width="100%" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke-width="0.8">
<circle cx="150" cy="150" r="138" stroke="#2f2f35"/><circle cx="150" cy="150" r="100" stroke="#45454c"/>
<circle cx="150" cy="150" r="64" stroke="#6d6d74"/><circle cx="150" cy="150" r="30" stroke="#d9b2b7"/></g>
<circle cx="150" cy="150" r="3" fill="#f3f2ef"/>
<g font-size="8.5" fill="#b9b9bf" letter-spacing="2" text-anchor="middle">
<text x="150" y="154" font-size="7" fill="#f3f2ef">TEST</text>
<text x="150" y="104">EXPAND</text><text x="150" y="68">WIDEN</text><text x="150" y="30">BROAD</text></g>
<g font-size="9.5" fill="#cfcfd3">
<line x1="300" y1="44" x2="300" y2="256" stroke="#2f2f35" stroke-width="0.8"/>
<text x="318" y="52" fill="#f3f2ef" font-size="10.5">1 · Test group</text>
<text x="318" y="67" fill="#8d8d94">A limited set of viewers sees the video.</text>
<text x="318" y="102" fill="#f3f2ef" font-size="10.5">2 · Read the behavior</text>
<text x="318" y="117" fill="#8d8d94">Do they stay, rewatch, share, comment?</text>
<text x="318" y="152" fill="#f3f2ef" font-size="10.5">3 · Expand — or slow down</text>
<text x="318" y="167" fill="#8d8d94">Strong signals: shown to more people</text>
<text x="318" y="181" fill="#8d8d94">with similar interests.</text>
<text x="318" y="216" fill="#f3f2ef" font-size="10.5">4 · Repeat</text>
<text x="318" y="231" fill="#8d8d94">Each wider circle is earned by how</text>
<text x="318" y="245" fill="#8d8d94">the previous one responded.</text></g>
</svg>'''

page(section_head('Distribution', 'How a video <em>finds its audience</em>') + '''
<div class="cols">
<p>The For You feed is a recommendation system. Its job is simple to describe and hard to execute: show each person videos they are likely to enjoy, so they keep watching. Every new video is, in effect, a question the system has to answer — <i>who will want to see this?</i></p>
<p>To answer it, a new video is generally shown to a limited group of viewers first. Some may follow you; many won’t. How that group behaves informs whether the video is shown to more people with similar interests. That is why a video from a small account can reach far beyond its follower count — and why a big account can still post a video that goes nowhere.</p>
<p>TikTok has publicly described the main inputs to its recommendations: <b>user interactions</b> (such as likes, shares, comments and whether someone watches a video to the end), <b>video information</b> (such as captions, sounds and hashtags) and, with less weight, <b>device and account settings</b> like language and country. It has also stated that follower count and an account’s past high-performing videos are not direct factors in the recommendation system.</p>
<p>For a creator, that last point is the encouraging one. You are not judged on your history; each video gets its own chance to prove itself.</p>
</div>
<div style="margin:2mm 0 1mm;padding:4mm 6mm 2.5mm;border:.5pt solid #29292e;background:#0f0f11">''' + RINGS + '''
<div class="tiny" style="margin-top:2mm">Simplified model for understanding — not an official description of TikTok’s internal system.</div></div>
''' + callout('Keep this in mind', '<p>Nobody outside TikTok knows the exact mechanics, and they change. What stays stable is the principle: <b>viewer behavior decides reach.</b> Every chapter of this book is ultimately about earning better behavior from the people who see your video.</p>'),
     chapter=CH)

page(section_head('Signals', 'Every action <em>is a vote</em>',
                  'You can’t control the algorithm. You can influence what viewers do — and that is what it listens to.') +
     table(['Signal', 'What it suggests', 'How you influence it'], [
         ['Watch time &amp; completion', 'The video held attention.', 'A strong hook, no dead air, a payoff worth waiting for (Ch. 06, 08).'],
         ['Rewatches', 'Something was worth seeing twice.', 'Loops, fast details, text people need a second look to catch.'],
         ['Shares', 'The video says something about the viewer or a friend.', 'Content people can “send to someone” (Ch. 04, 07).'],
         ['Comments', 'It started a conversation.', 'Leave room for opinions, confessions and “which one are you?”'],
         ['Saves', 'It has lasting value.', 'Lists, useful takeaways, ideas people want to revisit.'],
         ['Follows &amp; profile visits', 'Viewers want more of this.', 'A clear identity and series that promise a next episode (Ch. 03).'],
         ['Quick swipes, “Not interested”', 'The video didn’t match the viewer.', 'Hooks that set honest expectations; a clear audience.'],
     ], widths=['24%', '33%', '43%']) + '''
<div class="cols" style="margin-top:4mm">
<p><b>No single signal decides everything.</b> A video with modest likes but exceptional watch time can outperform a video with many likes that people abandon halfway. Think of signals as a combined picture of satisfaction: did this video make someone’s scroll better?</p>
<p>This is why chasing one metric is a trap. Asking for likes without giving people a reason to stay produces empty numbers. Designing for <b>genuine reactions</b> — recognition, laughter, the urge to tag someone — tends to move several signals at once.</p>
</div>
<div class="pull" style="margin-top:3mm">The algorithm is not your audience. It is a very fast observer of your audience.</div>
''', chapter=CH)

page(section_head('Viewer behavior', 'How people <em>really</em> scroll') + '''
<div class="g3" style="margin-bottom:5mm">
 <div class="card"><span class="n">1</span><h3>Stop</h3><p class="small">In the first moment, the viewer decides whether to pause. They react to movement, a face, a line of text that names their situation.</p></div>
 <div class="card"><span class="n">2</span><h3>Stay</h3><p class="small">Next they check whether the promise holds. If the video drifts, explains too much or delays the point, the thumb moves.</p></div>
 <div class="card"><span class="n">3</span><h3>Act</h3><p class="small">At the end, a small share of viewers comment, share, save or follow. Those actions come from feeling something, not from being asked.</p></div>
</div>
<div class="cols">
<p>Viewers on the For You feed are in a particular state: relaxed, half-attentive, often tired, sometimes bored, always one swipe away from leaving. They haven’t chosen you — the feed chose you for them. That changes how you must communicate.</p>
<p>You can’t warm up. You can’t introduce yourself. Many people watch with sound, but plenty don’t, and everyone reads on-screen text faster than they listen. The most effective relatable videos therefore make sense within a second, even on mute, and reward the viewer for every second they stay.</p>
<h3>Myths worth forgetting</h3>
<p><b>“You need followers first.”</b> Follower count isn’t a direct recommendation factor. Each video is tested on its own merit.</p>
<p><b>“The right hashtags make you go viral.”</b> Hashtags and captions help describe your content. They don’t replace a video people want to watch.</p>
<p><b>“A quiet video means you’re shadowbanned.”</b> Most of the time, the video simply didn’t connect. Check your notifications and the Community Guidelines if you suspect a real restriction — then look at the content.</p>
<p><b>“More posts always mean faster growth.”</b> Volume helps you learn, but ten rushed videos rarely beat three thoughtful ones.</p>
<p><b>“Deleting and reposting fixes it.”</b> A new version of the idea, with a better hook, is almost always the smarter move.</p>
</div>''', chapter=CH)

# ================================================================ 03 CONTENT IDENTITY
CH = '03 — Finding Your Content Identity'
chapter_opener(3, 'Finding Your <em>Content Identity</em>',
               'People don’t follow topics. They follow a feeling they can expect to get again.',
               ['Niche as a situation', 'The Identity Triangle', 'Understanding your audience', 'Building a recognizable style'],
               'ch3', 'Finding Your Content Identity', 0)

page(section_head('Your niche', 'A niche is a <em>situation,</em> not a subject.') + '''
<div class="cols">
<p>Traditional advice says: pick a niche — fitness, beauty, food, finance. For relatable content, that advice is incomplete. Topics are crowded and impersonal. What people actually connect with is a <b>shared situation</b>: a stage of life, a personality trait, a daily reality.</p>
<p>A relatable niche is defined by two things: <b>who</b> you are speaking to and <b>which moments</b> of their life you capture. “Food content” is a topic. “Cooking like someone who lives alone and refuses to buy a second pan” is a situation — and it instantly tells the right viewer: <i>this is for me.</i></p>
<p>The paradox of relatable niches is that the narrower the situation, the stronger the recognition. A viewer who has never been to university can still laugh at “first-generation students explaining their degree to relatives”, because the underlying feeling — being misunderstood by people who love you — is universal. Narrow situation, broad emotion.</p>
<p>Don’t worry about choosing perfectly. Your niche will sharpen as you post and read your comments. What matters is starting with a direction specific enough that your first viewers know why they should come back.</p>
</div>
<h4>Situation-based niches — examples</h4>''' + table(['Situation niche', 'Who it speaks to', 'Typical moments'], [
    ['Overthinkers in their twenties', 'People who replay every conversation', 'Analyzing a “k.” text, rehearsing small talk'],
    ['Introverts in office jobs', 'Quiet people in loud workplaces', 'Video calls with camera on, surprise birthday cake'],
    ['Living at home after graduating', 'Young adults back with their parents', '“Where are you going?”, the family group chat'],
    ['Night owls in a morning world', 'People whose energy arrives at 11 pm', '7 a.m. meetings, sudden midnight motivation'],
    ['The friend who plans everything', 'The organizer in every group', 'Shared spreadsheets, chasing replies, last-minute cancels'],
], widths=['30%', '34%', '36%']) + callout('Exercise · Your first draft', '''
<p>Complete the sentence in your notes — write three versions, then keep the one that feels most like you:</p>
<p class="serif" style="font-size:14pt;color:#f3f2ef;font-style:italic;margin-top:2mm">“I make videos for people who ____________, about the moments when ____________.”</p>''', 'ex'),
     chapter=CH)

TRI = '''<svg viewBox="0 0 300 250" width="100%" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke-width="0.8"><circle cx="110" cy="95" r="70" stroke="#8d8d94"/><circle cx="190" cy="95" r="70" stroke="#8d8d94"/><circle cx="150" cy="163" r="70" stroke="#8d8d94"/></g>
<g text-anchor="middle" font-size="9" letter-spacing="2.4" fill="#f3f2ef">
<text x="88" y="78">WHO</text><text x="212" y="78">WHAT</text><text x="150" y="203">HOW</text></g>
<g text-anchor="middle" font-size="7.2" fill="#8d8d94">
<text x="88" y="91">audience</text><text x="212" y="91">moments</text><text x="150" y="216">style</text></g>
<circle cx="150" cy="118" r="3" fill="#f3f2ef"/>
<text x="150" y="134" text-anchor="middle" font-size="7.4" letter-spacing="1.8" fill="#cfcfd3">IDENTITY</text>
</svg>'''

page(section_head('A framework', 'The Identity <em>Triangle</em>') + f'''
<div style="display:grid;grid-template-columns:72mm 1fr;gap:8mm;align-items:center;margin-bottom:3mm">
<div>{TRI}</div>
<div>
<p>A recognizable account sits where three answers overlap. Most creators have one or two of them. The ones viewers remember have all three.</p>
<h3 style="margin-top:3mm">Who — your audience</h3><p class="small">The person you picture when you write a hook. Not “everyone”, not “women 18–34”, but a person with a typical Tuesday, a group chat and a list of small frustrations.</p>
<h3>What — your moments</h3><p class="small">The recurring situations you capture. They come from your audience’s life, filtered through your own experience.</p>
<h3>How — your style</h3><p class="small">The way you show it: format, tone, visual signature, voice. This is what makes viewers recognize your video before they see your name.</p>
</div></div>
<div class="rule" style="margin-top:0"></div>
<h4 style="margin-top:0">Understanding your audience — eight questions</h4>
<div class="g2" style="gap:0 9mm">
{ol(['What does their completely normal Tuesday look like, hour by hour?', 'What do they complain about to friends — but never post?', 'What do they secretly do and assume nobody else does?', 'Which phrases and words do they use with each other?',])}
<div style="counter-reset:n 4">{'<ol class="x" style="counter-reset:n 4">' + ''.join(f'<li>{x}</li>' for x in ['What makes them feel awkward, guilty or quietly proud?', 'What do they look forward to every week?', 'Which situations do they find themselves in again and again?', 'Who are the people in their life — and how do those people annoy them?']) + '</ol>'}</div>
</div>
''' + callout('XEIRA note', '<p>You are allowed to be your own audience. Many of the strongest relatable accounts are made by people describing their own life with unusual honesty. The questions above simply help you notice what you have stopped seeing because it feels normal.</p>'),
     chapter=CH)

page(section_head('Style', 'Be recognizable <em>in two seconds</em>',
                  'If someone saw your video without your username, would they know it was yours?') + '''
<div class="g2" style="gap:4mm;margin-bottom:4mm">
 <div class="card"><span class="tag">Format</span><h3>A recurring structure</h3><p class="small">A POV series, a “things that…” list, a two-character skit. Repeated formats teach viewers what to expect — and what to come back for.</p></div>
 <div class="card"><span class="tag">Visual</span><h3>A visual signature</h3><p class="small">The same corner of your room, a framing, a color, an object, a way you look into the camera. Small constants build familiarity.</p></div>
 <div class="card"><span class="tag">Voice</span><h3>A verbal signature</h3><p class="small">A recurring opening line, a way of writing on-screen text (all lowercase, for example), a tone: deadpan, dramatic, soft.</p></div>
 <div class="card"><span class="tag">Character</span><h3>A recurring persona</h3><p class="small">“My inner voice”, “my mom on the phone”, “the group chat”. Characters give viewers someone to recognize across videos.</p></div>
</div>
<p class="small">You don’t need all four on day one. Pick <b>one</b> constant and keep it for two weeks. Add a second when the first feels natural. Style is not decoration; it is a promise that the next video will feel like this one.</p>
''' + callout('Worksheet · Your identity statement', '''
<p class="small muted" style="margin-bottom:1mm">My audience (who):</p>''' + lines(1) + '''
<p class="small muted" style="margin:3mm 0 1mm">The moments I capture (what):</p>''' + lines(1) + '''
<p class="small muted" style="margin:3mm 0 1mm">My style constant (how):</p>''' + lines(1) + '''
<p class="small muted" style="margin:3mm 0 1mm">The feeling people should get from my videos:</p>''' + lines(1), 'ex'),
     chapter=CH)

# ================================================================ 04 RELATABILITY
CH = '04 — The Power of Relatability'
chapter_opener(4, 'The Power of <em>Relatability</em>',
               'The most powerful reaction on the internet is three words long: “that’s literally me.”',
               ['Why recognition makes people act', 'Sharing as communication', 'The Specificity Ladder', 'Generic vs. relatable rewrites'],
               'ch4', 'The Power of Relatability', 1)

page(section_head('Psychology', 'Why recognition <em>makes people act</em>') + '''
<div class="cols">
<p>Most of what we experience day to day goes unspoken. The small embarrassments, the private habits, the thoughts we assume are ours alone. When a video names one of those moments precisely, it produces a specific relief: <i>it’s not just me.</i></p>
<p>That relief is a strong emotion, and emotions drive action. A viewer who feels seen is more likely to watch to the end, to comment with their own version and — most importantly — to share.</p>
<h3>Sharing is a message</h3>
<p>People rarely share a video because it is “good content”. They share it because it says something they want to say. Sending a friend a video about overthinking a text is a way of saying “this is you” or “this is us” without typing a word. Tagging someone is a tiny act of connection.</p>
<p>Researchers who study why content spreads describe similar ideas. Jonah Berger’s work on <b>social currency</b> argues that people share things that make them look or feel a certain way to others. A study by Berger and Katherine Milkman on widely shared news articles found that content evoking high-arousal emotions — such as awe, anger or anxiety — was more likely to be shared than content evoking low-arousal emotions like sadness, and that positive content tended to be shared more than negative content.</p>
<p>Relatable content sits right in that zone. It is social currency (“this is so us”) wrapped in an emotional jolt (laughter, embarrassment, recognition).</p>
</div>
<div class="g3" style="margin-top:3mm">
 <div class="card"><span class="n">“</span><h3>“This is me”</h3><p class="small">Identity. The viewer comments to claim the experience.</p></div>
 <div class="card"><span class="n">→</span><h3>“This is you”</h3><p class="small">Connection. The viewer shares to tease or bond with a friend.</p></div>
 <div class="card"><span class="n">∞</span><h3>“This is us”</h3><p class="small">Belonging. The viewer follows to stay inside the group.</p></div>
</div>''', chapter=CH)

LADDER = '''<svg viewBox="0 0 520 200" width="100%" xmlns="http://www.w3.org/2000/svg">
<g stroke-width="0.8" fill="none">
<rect x="0" y="150" width="120" height="44" stroke="#3a3a40"/><rect x="130" y="110" width="120" height="84" stroke="#55555b"/>
<rect x="260" y="60" width="120" height="134" stroke="#d9b2b7" stroke-width="1.1"/><rect x="390" y="20" width="120" height="174" stroke="#3a3a40" stroke-dasharray="3 3"/></g>
<g font-size="7.4" letter-spacing="1.8" fill="#8d8d94">
<text x="8" y="165">1 · GENERAL</text><text x="138" y="125">2 · SITUATION</text><text x="268" y="75" fill="#f3f2ef">3 · DETAIL</text><text x="398" y="35">4 · PRIVATE</text></g>
<g font-size="8" fill="#cfcfd3">
<text x="8" y="182">“Mondays are hard.”</text>
<text x="138" y="145">“When your alarm</text><text x="138" y="157">goes off on Monday.”</text>
<text x="268" y="95">“Checking if it’s 6:58</text><text x="268" y="107">or 7:58 and feeling</text><text x="268" y="119">betrayed either way.”</text>
<text x="268" y="150" fill="#f3f2ef" font-size="7.2" letter-spacing="1.6">THE SWEET SPOT</text>
<text x="398" y="55">“When Jess from my</text><text x="398" y="67">office does the thing</text><text x="398" y="79">with the stapler.”</text></g>
</svg>'''

page(section_head('A tool', 'The Specificity <em>Ladder</em>',
                  'Generic content is easy to agree with and easy to forget. Specific content is impossible to scroll past — up to a point.') + f'''
<div style="margin:2mm 0 4mm">{LADDER}</div>
<div class="cols">
<p><b>Level 1 — General.</b> A topic everyone agrees with. Nobody disagrees that Mondays are hard, and nobody feels anything either.</p>
<p><b>Level 2 — Situation.</b> A recognizable scene. Better, but still something a thousand other creators have filmed.</p>
<p><b>Level 3 — Detail.</b> The precise, slightly absurd detail that makes the viewer laugh because they have done exactly this. This is the sweet spot: <b>specific detail, universal feeling.</b></p>
<p><b>Level 4 — Private.</b> So specific it only makes sense to you and the people who know Jess. Inside jokes are fun to make and hard to share.</p>
</div>
<h4>Generic vs. relatable — rewrites</h4>''' + table(['Generic', 'Relatable (level 3)'], [
    ['“Being an introvert.”', '“Hearing the doorbell and immediately going silent like it’s a home invasion.”'],
    ['“Saving money is hard.”', '“Telling yourself it’s only €4 for the sixth time this week.”'],
    ['“Online shopping.”', '“Leaving something in your basket for three weeks so you can visit it.”'],
    ['“Texting anxiety.”', '“Typing ‘haha’, deleting it, typing ‘hahaha’, deciding that’s too much.”'],
    ['“Going to the gym.”', '“Walking past the weights section with the confidence of someone who’s lost.”'],
], widths=['32%', '68%']) + '''<p class="small muted">Test every idea with one question: <i>could this caption describe a thousand videos, or only this one?</i></p>''',
     chapter=CH)
