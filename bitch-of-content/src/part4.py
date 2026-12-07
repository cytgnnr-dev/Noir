from engine import *

# ================================================================ 12 MISTAKES
CH = '12 · Mistakes'
chapter_cover(12, 'Common Mistakes<br><em style="font-style:italic;font-weight:500">&amp; What to Avoid</em>', 'The No-No Issue',
              [('CONTENT MISTAKES', 'Generic, cluttered, forgettable'), ('STRATEGY MISTAKES', 'Chasing, deleting, disappearing'),
               ('MINDSET MISTAKES', 'Comparing, panicking, giving up early')], 'ch12', 'Common Mistakes and What to Avoid', hot=True, deco='heart', badge='AVOID|THESE!')

MIST = [
    ('Being generic', '“Outfit inspo” with nothing that makes it yours.', 'Add a who and a feeling: outfits <i>for</i> someone, <i>for</i> a moment.'),
    ('A weak first slide', 'A pretty picture with no reason to keep swiping.', 'Write a specific promise on slide one (Ch. 08).'),
    ('Text nobody can read', 'Tiny font, busy background, words hidden by buttons.', 'High contrast, short lines, away from edges and bottom.'),
    ('Too many slides', 'Fifteen slides of the same idea.', 'Cut until every slide adds something new.'),
    ('Random sounds', 'A trending sound that clashes with the mood.', 'Match the feeling first, the trend second (Ch. 07).'),
    ('Using photos you don’t own', 'Reposting Pinterest pictures without permission.', 'Use your own photos or properly licensed ones.'),
    ('Chasing every trend', 'Trends that have nothing to do with your niche.', 'Only join a trend when you can give it your angle.'),
    ('Changing niche every week', 'Viewers never learn what you’re about.', 'Commit to your niche formula for at least a month.'),
    ('Deleting “flops”', 'Removing posts after a quiet day.', 'Leave them up, learn from them, post a better version.'),
    ('Ignoring comments', 'Free ideas and community, left on read.', 'Reply early; turn the best comments into posts.'),
    ('Comparing yourself', 'Measuring your start against someone’s peak.', 'Compare only with your own typical results.'),
    ('Engagement bait', 'Fake twists, “comment X”, misleading promises.', 'Honest hooks and natural reasons to comment.'),
]


def mcards(items, start):
    return '<div class="g2" style="gap:3.6mm">' + ''.join(
        f'<div class="card"><div style="display:flex;gap:3mm;align-items:baseline"><span class="n" style="font-size:17pt;margin:0">{k:02d}</span><h3 style="margin:0">{t}</h3></div>'
        f'<p class="small" style="margin:1.6mm 0 1.6mm">{p}</p><p class="small" style="margin:0"><span class="lab" style="margin:0 1.5mm 0 0;padding:.4mm 2mm">Fix</span><b>{f}</b></p></div>'
        for k, (t, p, f) in enumerate(items, start=start)) + '</div>'


page(head('Oops', 'Twelve mistakes <em>we’re not making anymore</em>',
          'None of these are fatal. All of them are common. Spot yours, fix one at a time.') + mcards(MIST[:6], 1) +
     box('Honest self-check', '<p>Read all twelve mistakes, then circle the three you make most often. Write them below and fix <b>one per week</b> — not all at once.</p><div class="g3" style="gap:5mm">' + lines(1) + lines(1) + lines(1) + '</div>'), chapter=CH)
page(head('Oops, continued', 'Strategy &amp; mindset <em>mistakes</em>') + mcards(MIST[6:], 7) +
     box('Red flag radar', '<div class="g2" style="gap:0 8mm">' + checklist(['I deleted a post this month because it was “quiet”', 'My last six posts look like six different accounts', 'I haven’t replied to comments in a week']) + checklist(['I copied a trend that had nothing to do with my niche', 'My first slide could belong to anyone', 'I’m comparing myself to accounts 100 times my size']) + '</div><p class="small" style="margin-top:2mm">Ticked two or more? Pick the matching fix from the cards and make it your focus for the next two weeks.</p>', 'cream') +
     '<div class="pull" style="margin-top:7mm">You don’t need to avoid every mistake. You need to stop repeating the same one for months without noticing.</div>',
     chapter=CH)

# ================================================================ 13 CAPTION COLLECTION
CH = '13 · Caption Collection'
chapter_cover(13, 'Bonus: Exclusive<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">Caption Collection</em>', 'The Bonus Issue',
              [('80 CAPTIONS', 'Hooks, POVs, comment starters &amp; more'), ('EIGHT CATEGORIES', 'From outfits to “part 2”'),
               ('MAKE THEM YOURS', 'Copy the structure, add your details')], 'ch13', 'Bonus: Exclusive Caption Collection', deco='bow', badge='80|CAPTIONS')

CAPS = [
    ('Slideshow hooks', 'for slide one', [
        'things that make you look expensive (on a budget)', 'signs you’re the mum friend of the group', 'outfits for girls who are always cold',
        'habits that quietly changed my life', 'things nobody tells you about your first job', 'ranking my outfits from “ate” to “left crumbs”',
        'my pinterest board vs. my actual life', 'red flags but make it fashion', 'things i do that i swear are normal', 'small things that make my day better']),
    ('POV captions', 'drop them right in', [
        'POV: you said “one episode” at 10pm', 'POV: you finally cleaned your room and now you live in a showroom', 'POV: your group chat when someone suggests plans',
        'POV: it’s sunday night and you remember everything', 'POV: you’re the friend who has plasters, snacks and a charger', 'POV: you tried a new hairstyle and regret it immediately',
        'POV: you’re getting ready and the outfit is not outfitting', 'POV: you said you’d save money this month', 'POV: you’re pretending to be a morning person', 'POV: you walk in and the playlist is yours']),
    ('Relatable &amp; funny', 'for the “this is me” crowd', [
        'not me doing all of these in one day', 'my personality is 40% iced coffee and 60% overthinking', 'the last one is my entire personality',
        'i’m not dramatic, i’m cinematic', 'this is your sign to stop reading signs', 'sorry i can’t, i have plans (with my bed)',
        'tell me you’re a girl’s girl without telling me', 'normalise leaving the party early', 'my comfort zone sent me a postcard', 'this post was sponsored by my 3am thoughts']),
    ('Outfits &amp; fashion', 'for the girls who serve', [
        'rating my outfits by compliments vs. “aren’t you cold?”', 'outfits that say “i have my life together” (i don’t)', 'one jacket, five personalities',
        'dressing like the main character of a film nobody’s made yet', 'capsule wardrobe but make it chaotic', 'what i wore this week as a person who is always late',
        'outfits for when you want to look rich but have £12', 'pinterest outfits i actually recreated', 'my uniform for pretending i’m productive', 'cosy but make it fashion']),
    ('Beauty &amp; self-care', 'glow without the cringe', [
        'my skincare routine vs. my skincare routine after 11pm', 'products i’d repurchase even if i was broke', 'everyday makeup for people who are always running late',
        'a soft reset sunday in 7 slides', 'self-care that costs £0', 'things i stopped doing to my hair', 'my “i woke up like this” takes 40 minutes',
        'beauty habits my 15-year-old self needed to hear', 'the routine that saved my mornings', 'glow-up but it’s mostly drinking water and sleeping']),
    ('Lifestyle &amp; aesthetic', 'for the dreamy, the cosy &amp; the curated', [
        'a week of pretending i’m a morning person', 'small room, big main-character energy', 'romanticising my 9–5 because it’s all i’ve got',
        'little things that make my flat feel like home', 'my desk set-up for a semester of chaos', 'cafés i’d move into if they let me',
        'my week in photos (and what actually happened)', 'the cosiest corners of my day', 'living like a pinterest board on a supermarket budget', 'an ode to slow sundays']),
    ('Comment starters', 'natural, never bait', [
        'be honest: which one are you, 2 or 5?', 'which one should be part 2?', 'say the one you’d add to this list', 'unpopular opinion: number 4 is the best one',
        'tell me i’m not the only one', 'team flash photos or natural light?', 'what’s your version of this?', 'which slide called you out the most?',
        'rate this from 1 to “immediately saving”', 'i need your recommendations for the next one']),
    ('Series &amp; part 2', 'give them a reason to follow', [
        'part 2 because you lot asked so nicely', 'day 3 of posting until it works', 'a new “signs you’re…” every sunday', 'part 1 of an embarrassing series',
        'chapter 2 of my villain era', 'continuing this until someone stops me', 'episode 4: the comeback', 'you voted, i delivered — part 3',
        'the series nobody asked for (but everyone watches)', 'final part… for now']),
]
assert sum(len(c[2]) for c in CAPS) == 80


def capblock(title, sub, items, start, two=False):
    rows = ''.join(
        f'<div style="display:flex;gap:2.5mm;align-items:baseline;padding:1.35mm 0;border-bottom:.6pt dashed #e3c6d0;font-size:8.6pt">'
        f'<span style="font-family:Anton;font-size:9pt;color:#ff2e8f;width:7mm;flex:none">{k:02d}</span><span>{t}</span></div>'
        for k, t in enumerate(items, start=start))
    return (f'<div class="card nb" style="padding:3.6mm 4.5mm"><div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:1mm">'
            f'<h3 style="margin:0">{title}</h3><span class="tiny">{sub}</span></div>' + (f'<div style="columns:2;column-gap:7mm">{rows}</div>' if two else rows) + '</div>')


n = 1
blocks = []
for k, (t, s, it) in enumerate(CAPS):
    blocks.append(capblock(t, s, it, n, two=k in (2, 5))); n += len(it)

page(head('Bonus', 'The caption collection <em>01–30</em>',
          'Copy the structure, swap in your own details. The best caption is the one that sounds like you on a good day.') +
     '<div class="g2" style="gap:4mm;align-items:start">' + blocks[0] + blocks[1] + '</div>' + '<div style="margin-top:4mm">' + blocks[2] + '</div>',
     chapter=CH)
page(head('Bonus', 'The caption collection <em>31–60</em>') +
     '<div class="g2" style="gap:4mm;align-items:start">' + blocks[3] + blocks[4] + '</div><div style="margin-top:4mm">' + blocks[5] + '</div>',
     chapter=CH)
page(head('Bonus', 'The caption collection <em>61–80</em>') +
     '<div class="g2" style="gap:4mm;align-items:start">' + blocks[6] + blocks[7] + '</div>' +
     box('How to make them yours', '<div class="g2" style="gap:0 8mm">' + ol([
         '<b>Pick the structure,</b> not the words: “things that make you look ___ (on a ___)”.',
         '<b>Add your niche detail:</b> your city, your job, your hobby, your audience’s words.']) + ol([
         '<b>Read it out loud.</b> If it doesn’t sound like you texting a friend, rewrite it.',
         '<b>Track what works.</b> Note which caption types get the most comments and saves.'], 2) + '</div>') +
     box('Exercise · Your caption bank', '<p>Write ten captions of your own using five different categories above. Save them in a “caption bank” note — and add every caption that performs well for you.</p>' + lines(1), 'cream'),
     chapter=CH)

# ================================================================ 14 FINAL WORDS
CH = '14 · Final Words'
chapter_cover(14, 'Final<br><em style="font-style:italic;font-weight:500">Words</em>', 'The Last Issue',
              [('THE REAL SECRET', 'There isn’t one — and that’s good news'), ('YOUR NEXT 30 DAYS', 'A simple plan to start today'),
               ('CREATE. POST. GROW.', 'Repeat.')], 'ch14', 'Final Words', hot=True, deco='star', badge='XOXO')

page(head('Before you go', 'Now go be a <em>bitch of content.</em>') + '''
<div class="cols">
<p>Here’s the part where some guides tell you that if you just believe in yourself hard enough, the views will come. I won’t. You know better, and so do I.</p>
<p>What actually moves an account forward is far less glamorous: a clear niche, a strong first slide, captions that sound like you, sounds that match the mood, an honest look at your numbers and the stubbornness to post again after a quiet week. That’s it. That’s the “secret”.</p>
<p>TikTok will keep surprising you. Posts you love will flop, posts you almost didn’t publish will travel, trends will change while you’re still learning them. None of that means you’re doing it wrong. It means you’re doing it — and the people who keep doing it, while learning a little each time, are the ones who give themselves the best chance to grow.</p>
<p>So make the slideshow. Post the honest one. Read the comments. Try the weird idea in your 10%. And when something works, do it again, better.</p>
</div>
<h4>Your next <b>30 days</b></h4>
<div class="g2" style="gap:3.5mm">
 <div class="card"><span class="n">Week 1</span><p class="small"><b>Foundation.</b> Write your niche formula, build your aesthetic kit, glow up your profile, post three slideshows.</p></div>
 <div class="card"><span class="n">Week 2</span><p class="small"><b>Hooks &amp; slides.</b> Write three hooks per idea, use the slide-by-slide formula, start your sound library.</p></div>
 <div class="card"><span class="n">Week 3</span><p class="small"><b>Engagement.</b> Use caption formulas, reply to comments, turn one comment into a post, start a series.</p></div>
 <div class="card"><span class="n">Week 4</span><p class="small"><b>Review &amp; repeat.</b> Do your weekly reviews, find your best format, plan next month with the 70/20/10 mix.</p></div>
</div>
<div style="text-align:center;margin-top:8mm">''' + bow('22mm') + '''
<div style="font-family:Bodoni;font-style:italic;font-size:22pt;color:#0e0b0c;margin-top:3mm">Create. Post. Grow. <span style="color:#ff2e8f">Repeat.</span></div>
<div style="font-weight:800;font-size:6.4pt;letter-spacing:.4em;color:#6e5a61;margin-top:2mm">XOXO, BITCH OF CONTENT</div></div>''',
     chapter=CH)

# ================================================================ BACK COVER
page(f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 50% 40%,#3a1d2a 0%,#120d0f 60%,#0a0809 100%)"></div>
<div style="position:absolute;top:70mm;left:24mm;right:24mm">{chrome('BITCH OF CONTENT', 112, '100%', vb=(1000, 125), spacing=4)}</div>
<div style="position:absolute;top:98mm;left:0;right:0;text-align:center">
  <div style="display:inline-block;background:#ff2e8f;color:#fff;border-radius:20mm;padding:2.2mm 6mm;font-family:Anton;font-size:12pt;letter-spacing:.2em">THE TIKTOK GROWTH GUIDE</div>
  <div style="font-family:Bodoni;font-style:italic;font-size:16pt;color:#f3c7d9;margin-top:6mm">Create. Post. Grow. Repeat.</div></div>
<div style="position:absolute;top:140mm;left:0;right:0;display:flex;justify-content:center;gap:10mm;align-items:center">{sparkle('6mm', '#ff2e8f')}{bow('20mm', '#f9d3e3')}{sparkle('6mm', '#ff2e8f')}</div>
<div style="position:absolute;top:176mm;left:40mm;right:40mm;text-align:center;font-size:8.6pt;line-height:1.6;color:#cdb8c0">
A bold, honest guide to growing on TikTok with slideshows, captions, sounds and strategy — no fake promises, no guaranteed-viral nonsense, just the craft that gives you a real chance.</div>
<div style="position:absolute;left:16mm;right:16mm;bottom:14mm;display:flex;justify-content:space-between;align-items:flex-end">
<span style="font-size:6.2pt;letter-spacing:.3em;color:#a8949b">FIRST EDITION · 2026</span>
<div style="background:#fff;padding:1.5mm 2mm;border-radius:1mm">{barcode('#0e0b0c')}</div></div>''', cls='black', bare=True)
