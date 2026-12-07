from engine import *

BV = 'Bonus Vault'

# ---------------------------------------------------------------- divider
page(f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at 50% 40%,#211a1c 0%,#070708 70%)"></div>
<div style="position:absolute;left:45mm;right:45mm;top:34mm;height:170mm;border:.7pt solid #8f6f74;border-radius:60mm 60mm 0 0"></div>
<div style="position:absolute;left:49mm;right:49mm;top:38mm;height:166mm;border:.5pt solid #3a3033;border-radius:56mm 56mm 0 0"></div>
<div style="position:absolute;top:28mm;left:101.5mm">{spark('7mm', '#ecdccf')}</div>
<div style="position:absolute;top:150mm;left:58mm">{spark('2.6mm', '#8f6f74')}</div>
<div style="position:absolute;top:86mm;left:146mm">{spark('3mm', '#d9b2b7')}</div>
<div style="position:absolute;top:82mm;left:0;right:0;text-align:center">
  <div style="font-size:6.6pt;letter-spacing:.5em;color:#d9b2b7;text-transform:uppercase">The XEIRA</div>
  <div style="font-family:Cormorant;font-weight:300;font-size:64pt;line-height:1;color:#f3f2ef;margin-top:4mm">Bonus</div>
  <div style="font-family:Cormorant;font-style:italic;font-size:64pt;line-height:1;color:#d9b2b7">Vault</div>
  <div style="font-family:Cormorant;font-style:italic;font-size:15pt;color:#d4c4c4;margin-top:8mm;line-height:1.35">Ready-to-use material for<br>every day of your content.</div>
</div>
<div style="position:absolute;left:20mm;right:20mm;bottom:24mm;border-top:.5pt solid #3a3033;padding-top:5mm;display:grid;grid-template-columns:repeat(4,1fr);gap:3mm 6mm;font-size:7.6pt;color:#cfcfd3">
  <span><i class="serif" style="color:#d9b2b7;font-size:11pt">i.</i>&nbsp; 100 video ideas</span><span><i class="serif" style="color:#d9b2b7;font-size:11pt">ii.</i>&nbsp; 50 viral hooks</span>
  <span><i class="serif" style="color:#d9b2b7;font-size:11pt">iii.</i>&nbsp; 30 content prompts</span><span><i class="serif" style="color:#d9b2b7;font-size:11pt">iv.</i>&nbsp; 30-day calendar</span>
  <span><i class="serif" style="color:#d9b2b7;font-size:11pt">v.</i>&nbsp; Pre-upload checklist</span><span><i class="serif" style="color:#d9b2b7;font-size:11pt">vi.</i>&nbsp; Performance tracker</span>
  <span><i class="serif" style="color:#d9b2b7;font-size:11pt">vii.</i>&nbsp; Brainstorm worksheet</span><span><i class="serif" style="color:#d9b2b7;font-size:11pt">viii.</i>&nbsp; One idea, ten variations</span>
</div>''' if True else '', cls='opener', bare=True, anchor='bonus')
PAGES[-1]['inner'] = (lambda b: (lambda n: b + opener_folio(n)))(PAGES[-1]['inner'])

# ---------------------------------------------------------------- 100 ideas
IDEAS = [
    ('Mornings &amp; routines', [
        'When your alarm goes off and you immediately start negotiating with yourself.',
        'POV: you can’t find your keys — and they’re in your hand.',
        'Checking the weather app, then opening the window to check if it’s right.',
        'The “five more minutes” that somehow becomes forty.',
        'Planning a full breakfast the night before and eating crackers over the sink.',
        'Being showered, dressed and ready — and still somehow late.',
        'My morning routine online vs. my actual morning routine.',
        'Hearing your alarm sound in public and feeling instant stress.',
        'Putting on a “productive” playlist and then scrolling for an hour.',
        'Doing your makeup perfectly on the one day nobody sees you.']),
    ('Work &amp; school', [
        'When someone says “quick question” and it is never quick.',
        'Typing “per my last email”, deleting it, typing it again.',
        'Pretending to understand a word in a meeting and googling it under the table.',
        'The silence when someone asks for a volunteer.',
        'Opening a document to start working and reorganizing your desktop instead.',
        'Camera off in a meeting: what you’re actually doing.',
        'Passing your manager twice in the same hallway and not knowing what face to make.',
        'The group project where you become the leader against your will.',
        'Feeling productive because you wrote a to-do list.',
        'Friday, 4:55 p.m., and someone sends a “small” new task.']),
    ('Friendship', [
        'The friend who’s “five minutes away” while still in the shower.',
        'Making plans with excitement and secretly hoping they get cancelled.',
        'Your best friend telling you gossip and you processing it in real time.',
        'A voice note that was supposed to be 30 seconds and lasts eight minutes.',
        'The group chat after someone asks “who’s free Saturday?”',
        'A full conversation with your best friend using only eye contact.',
        'When your friend starts with “don’t be mad” and you’re already mad.',
        'Pretending you’ve seen the show everyone is talking about.',
        'Your friend telling a story you were there for — completely wrong.',
        'Leaving a party and immediately calling your friend to discuss everyone.']),
    ('Family &amp; home', [
        'When your mom texts “call me when you can” with no context.',
        'A parent asking you to “quickly help with the phone” for two minutes.',
        'The family group chat sharing the same blurry photo three times.',
        'Being called downstairs only to be asked to take something upstairs.',
        'Acting like a polite guest in your own home when your parents have visitors.',
        'The way someone in every family guards the heating thermostat.',
        'Hiding the snacks you bought from your siblings.',
        '“We have food at home.” The food at home:',
        'Being asked “so, are you seeing anyone?” at every family event.',
        'Cleaning your whole room because guests are coming who won’t even see it.']),
    ('Dating &amp; relationships', [
        'Planning the perfect reply for an hour and sending “haha yeah”.',
        'They viewed your story but haven’t answered your message.',
        'Getting ready for two hours and wanting to go home after ten minutes.',
        'Your friends analyzing one text message like professional detectives.',
        '“We need to talk” — and your whole life flashing before your eyes.',
        'Saying “I don’t mind where we eat” and minding very much.',
        'Rehearsing a casual “hey” in the mirror.',
        'The first time you have to eat messy food in front of them.',
        'Being in a relationship and still overthinking a single emoji.',
        'Forgetting the name of their family member and it now being too late to ask.']),
    ('Social moments &amp; introverts', [
        'Hearing the doorbell and freezing like it’s a home invasion.',
        'Saying “you too” when the waiter says “enjoy your meal”.',
        'Practicing your coffee order in line and still getting it wrong.',
        'Leaving a party “to go to the bathroom” and going home.',
        'When someone waves and you’re not sure it’s at you.',
        'Walking in the same direction as someone you’ve already said goodbye to.',
        'Your social battery hitting 1% in the middle of a conversation.',
        'Answering “good, you?” before they’ve finished asking how you are.',
        'Pretending to text so you don’t look alone.',
        'Replaying a conversation from three years ago at 2 a.m.']),
    ('Money &amp; adulting', [
        'Checking your bank balance with one eye closed.',
        '“It’s only €4” — said for the sixth time this week.',
        'Feeling like a real adult because you bought paper towels.',
        'Being on hold so long you finish an entire podcast episode.',
        'Payday excitement vs. the silence three days later.',
        'Saying “I’ll cook at home tonight” and ordering takeout at 9 p.m.',
        'Realizing your “small” subscriptions add up to a phone bill.',
        'Opening a letter that looks official and feeling instant fear.',
        'Making a budget spreadsheet and never opening it again.',
        'Postponing a phone call for a week because it feels like a boss fight.']),
    ('Phone &amp; internet life', [
        'Closing an app and opening it again one second later.',
        'Writing a long comment and deleting it.',
        'Your weekly screen-time report arriving like a personal attack.',
        'Taking forty photos to post one.',
        'Saving recipes you will never, ever cook.',
        'Phone at 2% and you’re nowhere near home.',
        'Accidentally liking an old photo while deep in someone’s profile.',
        'Watching “typing…” appear and disappear.',
        'Saying “I’m going to sleep” and then watching videos for an hour.',
        'Searching for a video you saw yesterday and never finding it again.']),
    ('Self-improvement attempts', [
        'Starting a new habit on Monday… next Monday.',
        'Buying a beautiful planner and using it for three days.',
        'Drinking water for one day and expecting a full glow-up.',
        'Getting ready for the gym being the entire workout.',
        'Making a five-year plan at 1 a.m. and forgetting it by breakfast.',
        'Listening to a productivity podcast instead of being productive.',
        'Cleaning your entire room to avoid one important task.',
        'A walk around the block and calling it a full reset.',
        'Promising yourself an early night — every single night.',
        'Journaling once and feeling spiritually enlightened.']),
    ('Seasons &amp; small joys', [
        'The first cold morning when you finally wear your favorite coat.',
        'Finding money in last winter’s jacket pocket.',
        'The Sunday evening mood shift at exactly 6 p.m.',
        'Your favorite song coming on shuffle at the perfect moment.',
        'The quiet joy of cancelled plans on a rainy day.',
        'Fresh bedsheets and acting like it’s a five-star hotel.',
        'Hearing the first Christmas song of the year and having opinions.',
        'Summer evenings where you feel like the main character.',
        'The first day back after vacation.',
        'When your food arrives and it looks exactly like the picture.']),
]
assert sum(len(x[1]) for x in IDEAS) == 100


def idea_block(cat, items, start):
    rows = ''.join(
        f'<div style="display:flex;gap:4mm;padding:1.55mm 0;border-bottom:.5pt solid #221e20;font-size:8.7pt">'
        f'<span class="serif" style="font-style:italic;color:#d9b2b7;font-size:10.5pt;width:9mm;flex:none">{k:03d}</span>'
        f'<span>{t}</span><span class="box" style="margin:0 0 0 auto;align-self:center"></span></div>'
        for k, t in enumerate(items, start=start))
    return f'<h3 style="margin:5mm 0 1.5mm;font-size:17pt">{cat}</h3>{rows}'


for pi in range(5):
    c1, c2 = IDEAS[pi * 2], IDEAS[pi * 2 + 1]
    head = section_head(f'Bonus i &nbsp;·&nbsp; Ideas {pi*20+1:03d}–{pi*20+20:03d}', '100 relatable <em>video ideas</em>',
                        'Adapt each idea to your niche: change the setting, the character or the detail. Tick the box when you’ve filmed it.' if pi == 0 else None)
    page(head + idea_block(*c1, pi * 20 + 1) + idea_block(*c2, pi * 20 + 11), chapter=BV,
         toc=('B1', '100 relatable video ideas') if pi == 0 else None, anchor='b-ideas' if pi == 0 else None)

# ---------------------------------------------------------------- 50 hooks
HOOKS = [
    ('The Specific Moment', ['When you ___ and immediately regret it.', 'When someone says “___” and you know exactly what’s coming.', 'That moment when you realize ___.', 'When you’re the only one who ___.', 'The exact second you ___.', 'When you tell yourself “just five minutes” of ___.', 'When ___ happens and you have to act normal.', 'Me trying to ___ without anyone noticing.', 'What actually goes through my head when ___.', 'When your ___ texts “___” with no context.']),
    ('The POV', ['POV: you’re the friend who ___.', 'POV: it’s ___ and you still haven’t ___.', 'POV: you just said “___” and can’t take it back.', 'POV: your ___ is about to ask you to ___.', 'POV: you’re trying to act normal after ___.', 'POV: the ___ group chat at 11 p.m.', 'POV: you grew up with ___.', 'POV: you finally ___ and nobody noticed.']),
    ('The Callout', ['If you’ve ever ___, this is for you.', 'Tell me you’re a ___ without telling me you’re a ___.', 'This is for the people who ___.', 'Only ___ will understand this.', 'If your ___ also ___, we need to talk.', 'Raise your hand if you ___.', 'For everyone who pretends to ___.', '___ people, this one’s for you.']),
    ('The Confession', ['I’m not proud of this, but I ___.', 'Something I’ve never admitted: ___.', 'I’m a grown adult and I still ___.', 'Things I do that I’m pretending are normal: ___.', 'My most embarrassing habit is ___.', 'I need to confess something about ___.', 'Nobody told me ___, so I ___.', 'I have a ___ problem and I’m not ready to fix it.']),
    ('Contradiction &amp; Question', ['Nobody talks about how ___ ___ is.', 'Why does nobody admit that ___?', 'Unpopular opinion: ___.', 'Is it just me, or does ___ ___?', 'Are you a ___ or a ___ person?', 'Which one are you: ___, ___ or ___?', 'We all say ___, but we actually ___.', 'Can we talk about how ___?']),
    ('Story &amp; Contrast', ['How it started vs. how it’s going: ___.', 'Expectation vs. reality: ___.', 'Me at the start of ___ vs. me at the end.', 'What I said vs. what I meant: ___.', 'I tried ___ for one week. Here’s what happened.', 'The ___ that changed how I see ___.', 'Things that happen every single time you ___.', 'Rating ___ from “fine” to “I’m moving to another country”.']),
]
assert sum(len(h[1]) for h in HOOKS) == 50


def hook_group(title, items, start):
    cells = ''.join(
        f'<div style="display:flex;gap:3mm;padding:1.7mm 0;border-bottom:.5pt solid #221e20;font-size:8.5pt;break-inside:avoid">'
        f'<span class="serif" style="font-style:italic;color:#d9b2b7;font-size:10.5pt;width:6mm;flex:none">{k:02d}</span><span>{t}</span></div>'
        for k, t in enumerate(items, start=start))
    return f'<div class="nobreak" style="margin-bottom:4mm"><h3 style="margin:2mm 0 1mm">{title}</h3><div style="columns:2;column-gap:8mm">{cells}</div></div>'


n = 1
hp1 = ''
for g in HOOKS[:3]:
    hp1 += hook_group(*g, n); n += len(g[1])
hp2 = ''
for g in HOOKS[3:]:
    hp2 += hook_group(*g, n); n += len(g[1])
page(section_head('Bonus ii &nbsp;·&nbsp; Hooks 01–26', '50 ready-to-adapt <em>hooks</em>',
                  'Fill the blanks with a moment from your Recognition Bank. Use your audience’s exact words wherever you can.') + hp1,
     chapter=BV, toc=('B2', '50 ready-to-adapt hooks'), anchor='b-hooks')
page(section_head('Bonus ii &nbsp;·&nbsp; Hooks 27–50', '50 hooks <em>(continued)</em>') + hp2 +
     callout('How to use them', '<p>Pick a hook type that suits the moment, not the other way round. Draft three versions from different groups, read them out loud and keep the one that names the situation fastest. Track which groups perform best for you in your tracking template.</p>'),
     chapter=BV)

# ---------------------------------------------------------------- 30 prompts
PROMPTS = [
    ('What did you do as a child that you assumed every family did?', 'Storytime · “Was this just my family?”'),
    ('What tiny thing instantly ruins your mood?', 'Facial reaction · list'),
    ('What do you say out loud that you never actually mean?', 'Inner voice · text vs. reality'),
    ('Which rule did your family have that no other family seemed to have?', 'Skit · you and your parent'),
    ('What was the most “adult” thing you did this week — and how did it feel?', 'POV'),
    ('What thought do you have every day at the same time?', 'Specific moment'),
    ('Which conversation do you rehearse in your head before having it?', 'Inner voice'),
    ('What do you pretend to understand?', 'Confession'),
    ('What is your most irrational everyday fear?', 'Mid-action start'),
    ('What do you do when nobody is watching?', 'Confession · list'),
    ('What does your inner voice say when you’re running late?', 'Inner voice'),
    ('When did you first feel old?', 'Storytime'),
    ('What do you buy every time you go shopping, even if you don’t need it?', 'List · callout'),
    ('What do you do to avoid a phone call?', 'Skit · escalation'),
    ('Which sentence from your parents do you now catch yourself saying?', 'Expectation vs. reality'),
    ('What is your comfort ritual after a bad day?', 'Quiet validation · POV'),
    ('What are you weirdly competitive about?', 'Confession'),
    ('In which situation does everyone act confident but nobody knows what they’re doing?', 'POV · callout'),
    ('What tiny victory made your whole day recently?', 'Small joys · list'),
    ('What do you plan for every weekend and never do?', 'Expectation vs. reality'),
    ('Which small social rule do you not understand?', 'Contradiction'),
    ('What did you think adult life would be like when you were twelve?', 'Then vs. now'),
    ('What do people say to you more than anything else?', 'Compilation · list'),
    ('Which habit of your best friend do you know by heart?', 'Send-to video'),
    ('What happens in your head in the five minutes before you fall asleep?', 'Inner voice'),
    ('Which season or holiday turns you into a different person?', 'Seasonal · POV'),
    ('What argument do you have again and again — with others or yourself?', 'Two-character skit'),
    ('Which trend did you join and secretly regret?', 'Confession · storytime'),
    ('What do you do “just in case” that nobody else seems to do?', 'Question · “is it just me?”'),
    ('What is your audience tired of pretending about?', 'Quiet validation'),
]
assert len(PROMPTS) == 30


def prompt_rows(items, start):
    return ''.join(
        f'<div style="display:grid;grid-template-columns:11mm 1fr 44mm;gap:3mm;align-items:baseline;padding:2mm 0;border-bottom:.5pt solid #221e20">'
        f'<span class="serif" style="font-style:italic;color:#d9b2b7;font-size:13pt">{k:02d}</span>'
        f'<span class="serif" style="font-size:12.5pt;line-height:1.18;color:#f3f2ef">{q}</span>'
        f'<span style="font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:#a8888c;text-align:right">{f}</span></div>'
        for k, (q, f) in enumerate(items, start=start))


page(section_head('Bonus iii &nbsp;·&nbsp; Prompts 01–15', '30 content <em>prompts</em>',
                  'Questions that unlock moments. Answer each one honestly in your notes — the answer is the idea, the right column suggests a format.') +
     prompt_rows(PROMPTS[:15], 1), chapter=BV, toc=('B3', '30 content prompts'), anchor='b-prompts')
page(section_head('Bonus iii &nbsp;·&nbsp; Prompts 16–30', 'Content prompts <em>(continued)</em>') +
     prompt_rows(PROMPTS[15:], 16) +
     '<p class="tiny" style="margin-top:4mm">Tip: ask your audience the same questions in a video or comment. Their answers become your next ideas — and they already know the moment is relatable.</p>',
     chapter=BV)

# ---------------------------------------------------------------- calendar
CAL_TASK = ['Identity &amp; audit', 'Moment mining', 'Recognition Bank', 'Style signature', 'POV video', 'Batch day', 'Week review',
            'Three hooks', 'Cut dead air', 'Mid-action start', 'Works on mute', 'The turn', 'The loop', 'Week review',
            'Which one are you?', 'Video reply', 'Send-to video', 'Save-worthy list', 'Stitch / duet', 'Batch day', 'Week review',
            'Your formula', 'New situation', 'New perspective', 'Series part 1', 'Series part 2', 'Escalation', 'Experiment', 'Big review', 'Plan next 30']
PREP = {1, 6, 14, 20, 29}
cells = ''
for d in range(1, 31):
    post = d not in PREP
    cells += f'''<div style="border:.5pt solid #332c2f;border-radius:2.5mm;padding:2.2mm 2.4mm;height:41mm;display:flex;flex-direction:column;background:{'#131012' if not post else '#121214'}">
<div style="display:flex;justify-content:space-between;align-items:baseline"><span class="serif" style="font-size:16pt;font-style:italic;color:#d9b2b7;line-height:1">{d:02d}</span>
<span style="font-size:5.2pt;letter-spacing:.2em;color:{'#f3f2ef' if post else '#76767d'}">{'POST' if post else 'PREP'}</span></div>
<div style="font-size:6.6pt;color:#cfcfd3;margin-top:1mm;line-height:1.3">{CAL_TASK[d-1]}</div>
<div style="font-size:5.2pt;letter-spacing:.2em;color:#76767d;margin-top:auto">IDEA</div><div style="border-bottom:.5pt solid #3a3033;height:4.5mm"></div>
<div style="font-size:5.2pt;letter-spacing:.2em;color:#76767d;margin-top:1.4mm">HOOK</div><div style="border-bottom:.5pt solid #3a3033;height:4.5mm"></div>
<div style="display:flex;align-items:center;font-size:5.4pt;letter-spacing:.2em;color:#a8888c;margin-top:1.8mm"><span class="box" style="width:2.6mm;height:2.6mm;margin-right:1.5mm"></span>DONE</div></div>'''
page(section_head('Bonus iv', 'The 30-day <em>posting calendar</em>') +
     '<p class="small" style="margin:-1mm 0 3mm">Matches the 30-Day XEIRA Challenge (Ch. 12). Fill in idea and hook before each week starts; tick “done” when the day’s task is complete.</p>' +
     f'<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:2.4mm">{cells}</div>',
     chapter=BV, toc=('B4', '30-day posting calendar'), anchor='b-cal')

# ---------------------------------------------------------------- checklist
CHECK = [
    ('The idea', ['The 5R Pre-Flight Score is 7 or higher', 'There is a shared situation <i>and</i> a specific detail', 'I could name the person a viewer would send this to', 'It fits my identity statement']),
    ('The hook', ['The situation is clear within about two seconds', 'Visual, text and verbal hook point at the same moment', 'No “hey guys”, no “wait for it”', 'I wrote at least three hooks and chose the best']),
    ('Retention', ['Dead air and pauses are cut', 'Something changes every few seconds', 'The payoff resolves the hook’s promise', 'The video ends right after the payoff (ideally loops)']),
    ('Reaction', ['There is a natural reason to comment, share or save', 'The hook promises only what the video delivers', 'I know what I will reply to the first comments']),
    ('Technical', ['Face and key details are well lit', 'Audio is clear; speech has captions', 'On-screen text sits inside the safe zone', 'Text is readable on a small screen', 'I watched the final export once with sound and once muted']),
    ('Publishing', ['Caption adds context and includes searchable words', 'A few relevant hashtags — no long generic lists', 'Cover frame looks good on my profile grid', 'Video is logged in my tracking template']),
]
blocks = ''
for t, items in CHECK:
    rows = ''.join(f'<div style="display:flex;align-items:flex-start;padding:1.5mm 0;font-size:8.3pt;line-height:1.4"><span class="box" style="margin-top:.4mm"></span><span>{i}</span></div>' for i in items)
    blocks += f'<div class="card" style="padding:3.8mm 4.5mm"><h3 style="margin:0 0 1mm;font-size:14pt">{t}</h3>{rows}</div>'
page(section_head('Bonus v', 'The pre-upload <em>checklist</em>',
                  'Two minutes before you press “post”. Every unchecked box is an easy improvement.') +
     f'<div class="g2" style="gap:4mm">{blocks}</div>',
     chapter=BV, toc=('B5', 'Pre-upload checklist'), anchor='b-check')

# ---------------------------------------------------------------- tracker
cols = ['#', 'Date', 'Video / idea', 'Format', 'Hook type', 'Views', 'Avg. watch', 'Full %', 'Shares', 'Comm.', 'Saves', 'Follows', '5R', 'Note']
widths = ['4%', '7%', '17%', '9%', '9%', '6.5%', '7%', '6%', '6%', '6%', '5.5%', '6%', '4%', '7%']
cg = ''.join(f'<col style="width:{w}">' for w in widths)
th = ''.join(f'<th style="font-size:5.2pt;letter-spacing:.12em;padding:0 1mm 2mm 0">{c}</th>' for c in cols)
trs = ''.join('<tr>' + f'<td class="serif" style="font-style:italic;color:#d9b2b7;font-size:10pt;padding:0;height:9.4mm;vertical-align:middle">{r:02d}</td>' +
              ''.join('<td style="border-left:.5pt solid #221e20;padding:0"></td>' for _ in cols[1:]) + '</tr>' for r in range(1, 18))
page(section_head('Bonus vi', 'Video performance <em>tracker</em>') +
     '<p class="small" style="margin:-1mm 0 3mm">Log every video two to three days after posting. Numbers come from your video analytics; the 5R score is the one you gave the idea before filming.</p>' +
     f'<table class="t" style="table-layout:fixed;font-size:7pt">{cg}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>' +
     '<div class="g3" style="gap:4mm;margin-top:1mm"><div class="card" style="padding:3mm 4mm"><p class="tiny" style="margin:0"><b style="color:#d9b2b7">Full %</b> — share of viewers who watched the whole video. Your clearest retention signal.</p></div>'
     '<div class="card" style="padding:3mm 4mm"><p class="tiny" style="margin:0"><b style="color:#d9b2b7">Shares ÷ views</b> — compare this ratio, not raw shares, to see what is truly sendable.</p></div>'
     '<div class="card" style="padding:3mm 4mm"><p class="tiny" style="margin:0"><b style="color:#d9b2b7">Note</b> — what you changed or tested. Without it, numbers can’t teach you anything.</p></div></div>',
     chapter=BV, toc=('B6', 'Video performance tracker'), anchor='b-track')


# ---------------------------------------------------------------- worksheet
def field(label, n=1):
    return f'<div style="font-size:6pt;letter-spacing:.28em;text-transform:uppercase;color:#d9b2b7;margin-top:3mm">{label}</div>' + \
        ''.join('<div style="height:10mm;border-bottom:.5pt solid #3a3033"></div>' for _ in range(n))


fmt = ''.join(f'<span style="display:inline-flex;align-items:center;margin:0 4mm 1.6mm 0;font-size:7.8pt"><span class="box" style="margin-right:1.6mm"></span>{f}</span>'
              for f in ['POV', 'List', 'Two-character skit', 'Inner voice', 'Expectation vs. reality', 'Storytime', 'Facial reaction', 'Stitch / duet'])
beats = ''.join(f'<div style="display:grid;grid-template-columns:18mm 1fr;align-items:end;gap:2mm"><span style="font-size:6pt;letter-spacing:.22em;color:#a8888c;padding-bottom:1mm">{b}</span><div style="height:9.5mm;border-bottom:.5pt solid #3a3033"></div></div>'
                for b in ['HOOK', 'CONTEXT', 'BUILD', 'TURN', 'PAYOFF', 'LOOP'])
score = ''.join(f'<div style="text-align:center"><div style="font-size:6pt;letter-spacing:.2em;color:#a8888c">{r}</div><div style="border:.5pt solid #5a464a;border-radius:2mm;height:13mm;margin-top:1.2mm"></div></div>'
                for r in ['R1', 'R2', 'R3', 'R4', 'R5', 'TOTAL'])
page(section_head('Bonus vii', 'Content brainstorming <em>worksheet</em>') +
     f'''<div class="g2" style="gap:8mm">
<div>{field('01 · The moment', 2)}{field('02 · The feeling it triggers')}{field('03 · The hidden thought')}{field('04 · The specific detail')}{field('05 · Who would you send it to?')}
<div style="font-size:6pt;letter-spacing:.28em;text-transform:uppercase;color:#d9b2b7;margin:4mm 0 2mm">06 · Format</div>{fmt}</div>
<div>{field('07 · Hook A — specific moment')}{field('08 · Hook B — POV')}{field('09 · Hook C — question or confession')}
<div style="font-size:6pt;letter-spacing:.28em;text-transform:uppercase;color:#d9b2b7;margin:4mm 0 0">10 · Six-beat plan</div>{beats}
<div style="font-size:6pt;letter-spacing:.28em;text-transform:uppercase;color:#d9b2b7;margin:4.5mm 0 1mm">11 · 5R Pre-Flight Score</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:2mm">{score}</div></div></div>''' +
     field('12 · Notes, details &amp; possible variations', 4) +
     '<p class="tiny" style="margin-top:5mm">Print this page or recreate it in your notes app — one worksheet per idea. Ideas that score 8 or more go straight into your calendar.</p>',
     chapter=BV, toc=('B7', 'Content brainstorming worksheet'), anchor='b-work')

# ---------------------------------------------------------------- 1 -> 10 variations
LENSES = [
    ('Situation', 'Keep the format, swap the moment for a related one.'),
    ('Perspective', 'Tell the same moment from the other person’s side.'),
    ('Escalation', 'Push the same situation one level further.'),
    ('Reversal', 'Flip the roles: what if it happened the other way round?'),
    ('Time', 'Show it in the past, the future or “ten years later”.'),
    ('Life stage', 'The same moment as a teenager, student, parent, retiree.'),
    ('Expectation vs. reality', 'Contrast how you imagined it with how it went.'),
    ('Inner voice', 'Add the thoughts behind the scene as on-screen text.'),
    ('Format swap', 'Turn a skit into a list, a POV into a facial reaction.'),
    ('Series', 'Make it “part 2” — continue the story or add a new type.'),
]
lcards = ''.join(f'<div class="card" style="padding:3.6mm 4.5mm"><div style="display:flex;gap:3mm;align-items:baseline"><span class="serif" style="font-style:italic;font-size:17pt;color:#d9b2b7;line-height:1">{k:02d}</span><h3 style="margin:0;font-size:14pt">{t}</h3></div><p class="small" style="margin:1.5mm 0 0">{d}</p></div>'
                 for k, (t, d) in enumerate(LENSES, start=1))
page(section_head('Bonus viii', 'One idea, <em>ten variations</em>',
                  'A single video that worked is a seed. Run it through ten lenses and you have two weeks of content that still feels fresh.') +
     f'<div class="g2" style="gap:3.5mm">{lcards}</div>' +
     callout('The one rule', '<p>Change <b>one</b> lens per variation. If you change the situation, the perspective and the format at once, you lose what made the original work — and you won’t learn which change helped.</p>'),
     chapter=BV, toc=('B8', 'One idea, ten variations'), anchor='b-var')

EX = [
    ('Situation', 'The group chat goes silent after you suggest a date for the trip.'),
    ('Perspective', 'The friend who saw your message and is pretending they didn’t.'),
    ('Escalation', 'You send a follow-up. Then a poll. Then a spreadsheet.'),
    ('Reversal', 'Someone else sends the message — and you are the one ignoring it.'),
    ('Time', 'The same chat, ten years later: “so… are we still doing that trip?”'),
    ('Life stage', 'The parents’ group chat after a teacher asks for volunteers.'),
    ('Expectation vs. reality', 'Expectation: excited replies. Reality: one thumbs-up from your mom.'),
    ('Inner voice', 'What you type (“no worries!”) vs. what you think.'),
    ('Format swap', '“Types of people in every group chat” as a list video.'),
    ('Series', '“Group chat diaries, part 2: when someone finally replies.”'),
]
ex_rows = ''.join(f'<tr><td class="serif" style="font-style:italic;color:#d9b2b7;width:9mm">{k:02d}</td><td style="width:36mm">{l}</td><td style="color:#cfcfd3">{v}</td></tr>'
                  for k, (l, v) in enumerate(EX, start=1))
blank = ''.join(f'<div style="display:grid;grid-template-columns:9mm 1fr;align-items:end"><span class="serif" style="font-style:italic;color:#8f6f74;font-size:11pt">{k:02d}</span><div style="height:6.4mm;border-bottom:.5pt solid #3a3033"></div></div>' for k in range(1, 11))
page(section_head('Bonus viii · Worked example', 'From one moment <em>to ten videos</em>') +
     '<div class="card" style="margin-bottom:3mm;padding:3.5mm 5mm"><span class="tag" style="margin-bottom:1mm">Original idea</span><p class="serif" style="font-size:15pt;font-style:italic;color:#f3f2ef;margin:0;line-height:1.25">“When you send a message to the group chat and nobody replies for six hours.”</p></div>' +
     f'<table class="t" style="margin-top:0">{"".join([])}<tbody>{ex_rows}</tbody></table>' +
     '<div style="font-size:6pt;letter-spacing:.28em;text-transform:uppercase;color:#d9b2b7;margin:3mm 0 0">Your turn · original idea</div><div style="height:7mm;border-bottom:.5pt solid #5a464a"></div>' +
     f'<div style="columns:2;column-gap:8mm;margin-top:1mm">{blank}</div>',
     chapter=BV)

# ---------------------------------------------------------------- final word
page(section_head('A final word', 'The method is <em>a starting point.</em>') + '''
<div class="cols">
<p>You now have everything this book can give you: a way of thinking about relatable content, a framework to structure it, a month-long plan and a vault of material to start with. What happens next depends on something no book can supply — your own observation, honesty and patience.</p>
<p>Some of your videos will travel further than you expect. Many will travel less far than you hoped. Both are part of the process, and both teach you something, as long as you keep looking at them with curiosity rather than judgment.</p>
<p>The creators who grow are rarely the ones with the best first video. They are the ones who keep noticing — the small moments, the exact words, the details nobody else bothered to film — and who keep showing up long enough for people to recognize them.</p>
<p>Return to the 5R Method whenever you feel stuck. Score your ideas. Read your comments. Change one thing at a time. And remember why relatable content works in the first place: because somewhere, someone is going to watch your video and feel a little less alone.</p>
</div>
<div style="text-align:center;margin-top:30mm">''' + spark('6mm', '#ecdccf') + '''
<div class="serif" style="font-style:italic;font-size:24pt;line-height:1.25;color:#f3f2ef;margin:6mm auto 0;max-width:130mm">“Make them feel seen.<br>The rest is craft.”</div>
<div style="font-size:6.4pt;letter-spacing:.5em;color:#d9b2b7;margin-top:6mm">— XEIRA</div></div>''',
     chapter='A final word', toc=('Y', 'A final word'), anchor='final')

# ---------------------------------------------------------------- back cover
page(f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at 50% 45%,#1f181a 0%,#070708 72%)"></div>
<div style="position:absolute;inset:9mm;border:.5pt solid #3a3033;border-radius:2mm"></div>
<div style="position:absolute;top:96mm;left:0;right:0;display:flex;justify-content:center">{spark('9mm', '#ecdccf')}</div>
<div style="position:absolute;top:118mm;left:0;right:0;text-align:center">
  <div style="font-family:Cormorant;font-weight:300;font-size:40pt;letter-spacing:.3em;margin-left:.3em;color:#f3f2ef">XEIRA</div>
  <div style="font-family:Cormorant;font-style:italic;font-size:15pt;color:#d9b2b7;margin-top:4mm">Relatable content, made with intention.</div>
</div>
<div style="position:absolute;bottom:22mm;left:0;right:0;text-align:center;font-size:6.2pt;letter-spacing:.4em;color:#8f6f74;text-transform:uppercase">The XEIRA Method &nbsp;·&nbsp; First Edition &nbsp;·&nbsp; 2026</div>
''', cls='deep', bare=True)
