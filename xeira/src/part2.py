from engine import *

# ================================================================ 05 THE 5R METHOD
CH = '05 — The 5R Method'
chapter_opener(5, 'The 5R <em>Method</em>',
               'Five forces, one system. Every video you make either uses them — or works against them.',
               ['The framework at a glance', 'R1 · Relatability', 'R2 · Recognition', 'R3 · Retention', 'R4 · Reaction', 'R5 · Repetition', 'The 5R Pre-Flight Score'],
               'ch5', 'The 5R Method', 0)

CYCLE = '''<svg viewBox="0 0 400 330" width="100%" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#8d8d94" stroke-width="1.4"/></marker></defs>
<circle cx="200" cy="165" r="118" fill="none" stroke="#2a2a2f" stroke-width="0.8"/>
<g fill="none" stroke="#8d8d94" stroke-width="0.8" marker-end="url(#ah)">
<path d="M232,58 A118,118 0 0 1 300,112"/><path d="M314,190 A118,118 0 0 1 266,262"/>
<path d="M170,280 A118,118 0 0 1 112,246"/><path d="M84,150 A118,118 0 0 1 128,72"/></g>
<path d="M232,262 A118,118 0 0 0 168,282" fill="none" stroke="#2a2a2f"/>
<g text-anchor="middle">
<circle cx="200" cy="47" r="27" fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"/><text x="200" y="45" font-size="13" fill="#f3f2ef" font-family="Cormorant">R1</text><text x="200" y="57" font-size="5.6" letter-spacing="1.2" fill="#b9b9bf">RELATABILITY</text>
<circle cx="312" cy="129" r="27" fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"/><text x="312" y="127" font-size="13" fill="#f3f2ef" font-family="Cormorant">R2</text><text x="312" y="139" font-size="5.6" letter-spacing="1.2" fill="#b9b9bf">RECOGNITION</text>
<circle cx="269" cy="260" r="27" fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"/><text x="269" y="258" font-size="13" fill="#f3f2ef" font-family="Cormorant">R3</text><text x="269" y="270" font-size="5.6" letter-spacing="1.2" fill="#b9b9bf">RETENTION</text>
<circle cx="131" cy="260" r="27" fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"/><text x="131" y="258" font-size="13" fill="#f3f2ef" font-family="Cormorant">R4</text><text x="131" y="270" font-size="5.6" letter-spacing="1.2" fill="#b9b9bf">REACTION</text>
<circle cx="88" cy="129" r="27" fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"/><text x="88" y="127" font-size="13" fill="#f3f2ef" font-family="Cormorant">R5</text><text x="88" y="139" font-size="5.6" letter-spacing="1.2" fill="#b9b9bf">REPETITION</text>
<text x="200" y="160" font-family="Cormorant" font-size="30" fill="#f3f2ef" font-weight="300">5R</text>
<text x="200" y="178" font-size="6" letter-spacing="2.2" fill="#76767d">THE XEIRA METHOD</text></g>
</svg>'''

page(section_head('The framework', 'Five forces <em>at a glance</em>',
                  'The 5R Method connects what you make, how you make it and what you do once it is live into one repeating cycle.') + f'''
<div style="display:grid;grid-template-columns:82mm 1fr;gap:8mm;align-items:start">
<div>{CYCLE}</div>
<div>''' + table(['R', 'Question it answers'], [
    ['<span class="serif" style="font-size:12pt">R1</span> Relatability', 'Will people see themselves in this?'],
    ['<span class="serif" style="font-size:12pt">R2</span> Recognition', 'Do I truly understand the feeling behind it?'],
    ['<span class="serif" style="font-size:12pt">R3</span> Retention', 'Will they stay until the end?'],
    ['<span class="serif" style="font-size:12pt">R4</span> Reaction', 'Will they feel moved to respond?'],
    ['<span class="serif" style="font-size:12pt">R5</span> Repetition', 'Can I turn this into a repeatable format?'],
], widths=['42%', '58%']) + '''</div></div>
<div class="cols" style="margin-top:3mm">
<p><b>R1 and R2 happen before you film.</b> Relatability is about the content itself — the moment you choose. Recognition is the research behind it — the emotions, phrases and shared experiences that make the moment land. Together they decide <i>what</i> you make.</p>
<p><b>R3 and R4 happen while you create.</b> Retention is architecture: the hook, the pacing, the payoff. Reaction is design: leaving room for comments, building in reasons to share, giving people something to save. Together they decide <i>how</i> you make it.</p>
<p><b>R5 happens after you post.</b> Repetition means studying what worked and building variations of it, so one good video becomes a format and a format becomes a recognizable account. It feeds straight back into R1 — the cycle starts again, a little sharper each time.</p>
<p>The order matters. A brilliantly edited video about a moment nobody recognizes will struggle. A deeply relatable moment hidden behind a slow intro will never be seen. The method works because the five forces support each other.</p>
</div>''', chapter=CH)


def r_page(code, name, kicker, lead, intro, steps, example, exercise, key=''):
    big = f'''<div style="display:flex;align-items:flex-end;gap:7mm;margin-bottom:3mm">
<div class="serif" style="font-size:76pt;line-height:.75;font-weight:300;color:transparent;-webkit-text-stroke:.6pt #b9b9bf">{code}</div>
<div><div class="kicker" style="margin-bottom:1.5mm">{kicker}</div><h2 style="margin:0">{name}</h2></div></div>
<p class="lead" style="margin-bottom:4mm">{lead}</p>'''
    return big + f'''<div class="cols">{intro}<h4>How to apply it</h4>{ol(steps)}</div>''' + \
        f'''<div class="g2" style="gap:4mm;margin-top:1mm">{callout('Example', example)}{callout('Exercise', exercise, 'ex')}</div>''' + \
        (f'<div class="pull" style="margin-top:7mm">{key}<small>{code} · {name}</small></div>' if key else '')


page(r_page('R1', 'Relatability', 'The content', 'Creating content people instantly recognize themselves in.', '''
<p>Relatability is the raw material of the method. It is not a topic and not a trend — it is the moment when a viewer’s private experience appears on someone else’s screen. Strong relatable videos combine three ingredients:</p>
<p><b>A shared situation</b> that many people live through. <b>A specific detail</b> that makes it feel observed rather than generic. <b>An honest reaction</b> — the feeling everybody has but rarely shows.</p>
<p>Most weak relatable content has the situation but no detail (“when you’re tired”), or the detail but no shared situation (an inside joke). The detail is where your observation shows; it is what makes viewers trust that you really know this moment.</p>''',
    ['<b>Start with a moment, not a topic.</b> Ask “when did I last feel slightly embarrassed, annoyed or secretly proud?” rather than “what should I post about?”',
     '<b>Find the detail.</b> Replay the moment in slow motion. What exactly did you do, say, think? The odd little action is usually the punchline.',
     '<b>Exaggerate the reaction, not the situation.</b> Keep the scene realistic, push the emotion slightly — the face, the inner voice, the pause.',
     '<b>Remove what is only about you.</b> Names, places and circumstances only you know make the video private. Keep the universal core.'],
    '<p class="small"><b>Idea:</b> “Group projects.”<br><b>Relatable version:</b> the group chat goes silent the moment someone asks who will present — then four people “react” to the message with a thumbs up and nobody replies.</p>',
    '<p class="small"><b>Moment mining.</b> For three days, note five small moments a day in which you felt something mildly. Don’t judge them yet. On day four, circle the three with the most specific detail.</p>', key='“Specific detail, universal feeling.” That is the whole of relatability in four words.'),
     chapter=CH)

page(r_page('R2', 'Recognition', 'The understanding', 'Understanding audience emotions, situations and shared experiences.', '''
<p>If relatability is the moment, recognition is the understanding behind it. Recognition is knowing <i>why</i> a moment matters to your audience: the feeling it triggers, the thought people have but never say, the exact words they would use to describe it.</p>
<p>Creators often skip this step and rely on their own perspective. That works sometimes. Recognition makes it work more often, because you stop guessing what people feel and start listening to what they already say — in comments, captions, group chats and everyday conversation.</p>
<p>Recognition also covers <b>timing</b>. Some experiences are shared by everyone at the same moment: Sunday evenings, the first cold morning, exam season, the week after a vacation. Content about them lands harder because the viewer is living it right now.</p>''',
    ['<b>Mine comments.</b> Read comments on your own videos and on similar creators’ videos. Copy exact phrases — “why is this literally me” tells you what landed.',
     '<b>Map the emotion.</b> For each moment, write: situation → emotion → hidden thought. The hidden thought is often your best on-screen text.',
     '<b>Keep a shared-moments calendar.</b> Note recurring weekly and seasonal experiences in your niche and prepare ideas before they arrive.',
     '<b>Test your understanding.</b> Before filming, ask: would my audience say it exactly like this? If not, use their words, not yours.'],
    '<p class="small"><b>Situation:</b> Sunday, 9 p.m.<br><b>Emotion:</b> low-level dread.<br><b>Hidden thought:</b> “If I go to sleep now, it’s Monday faster.”<br>That last line is the hook.</p>',
    '<p class="small"><b>Build a Recognition Bank.</b> Make a note with three columns — Phrase, Emotion, Situation. Add 20 entries from real comments in your niche this week.</p>', key='Your audience has already written your best hooks. They are sitting in the comments.'),
     chapter=CH)

page(r_page('R3', 'Retention', 'The structure', 'Keeping viewers interested from the first second to the last.', '''
<p>A relatable idea only works if people stay long enough to recognize it. Retention is the structure that carries the viewer from the first frame to the payoff — and, ideally, back to the start again.</p>
<p>Retention rests on a simple contract: the opening makes a <b>promise</b> (“this is about a moment you know”), and every following second either moves towards the <b>payoff</b> or adds to it. The moment a viewer senses the video is stalling — a slow intro, a repeated beat, an explanation of the joke — the contract breaks.</p>
<p>Chapter 06 covers hooks and chapter 08 covers full video structure in detail. Here is the core of what retention asks from every relatable video.</p>''',
    ['<b>Start in the moment.</b> No greetings, no context-setting. The first frame should already be the situation.',
     '<b>Make the promise readable on mute.</b> One short line of on-screen text that names the moment.',
     '<b>Change something every few seconds.</b> A cut, an angle, a new line of text, an escalation — give the eye a reason to stay.',
     '<b>Hold the payoff until it is earned,</b> then end quickly. An ending that flows back into the first frame invites a rewatch.'],
    '<p class="small"><b>Weak:</b> “Hi guys, so today I want to show you what happens when my mom calls…”<br><b>Strong:</b> phone rings, screen shows “MOM”, you stare at it like it’s a bomb.</p>',
    '<p class="small"><b>The stopwatch test.</b> Watch your last three videos. Note the second at which the situation becomes clear. If it is later than about two seconds, rewrite the opening.</p>', key='Every second has one job: to earn the next second.'),
     chapter=CH)

page(r_page('R4', 'Reaction', 'The response', 'Encouraging comments, shares, saves and genuine engagement.', '''
<p>Reaction is what happens after recognition: the viewer feels something and wants to do something with that feeling. Your job is not to beg for engagement, but to <b>design a natural outlet</b> for it.</p>
<p>Each type of reaction has its own trigger. <b>Comments</b> come from having something to add — a confession, an opinion, their own version. <b>Shares</b> come from thinking of a specific person. <b>Saves</b> come from future value. <b>Follows</b> come from the promise of more.</p>
<p>Be careful with “comment X if…” prompts and misleading hooks. Viewers recognize empty bait quickly, and a hook that promises something the video doesn’t deliver tends to cost you watch time and trust.</p>''',
    ['<b>Leave a gap for comments.</b> End on a choice (“which one are you?”), a debatable detail or an unfinished confession.',
     '<b>Make it sendable.</b> Build the video around a role people can assign to a friend: the planner, the one who’s always late, the overthinker.',
     '<b>Give a reason to save.</b> Lists, “things that…” formats and checklists earn saves because they are worth revisiting.',
     '<b>Reply with video.</b> Answering a good comment with a new video turns one reaction into the next piece of content.'],
    '<p class="small">A video about the friend who always says “5 minutes away” while still at home. Natural reaction: tag that friend. No prompt needed — the role does the work.</p>',
    '<p class="small"><b>Reaction audit.</b> For your next five ideas, write next to each: who would this be sent to, and why? If you can’t name the person, sharpen the idea.</p>', key='Don’t ask for engagement. Create a feeling that needs somewhere to go.'),
     chapter=CH)

page(r_page('R5', 'Repetition', 'The system', 'Recognizing successful formats and developing new variations.', '''
<p>One successful video is an event. A successful format is an asset. Repetition is the discipline of noticing <i>why</i> something worked and building on it deliberately, instead of hoping lightning strikes twice.</p>
<p>The key is separating the <b>format</b> from the <b>content</b>. The format is the structure: a POV with an inner-voice text overlay, a two-character skit, a “things that…” list. The content is the specific moment. When a video performs well, keep the format and change the moment — or keep the moment and change one element of the format.</p>
<p>Repetition is also what builds identity. When viewers see a familiar structure, they know what kind of feeling they are about to get. That familiarity is a reason to follow. The bonus guide “One Idea, Ten Variations” turns this into a step-by-step process.</p>''',
    ['<b>Find your winners.</b> Compare your best three videos with your weakest three. What do the winners share — format, emotion, hook type, length?',
     '<b>Write the formula.</b> Describe the winning format in one sentence with blanks: “POV: you ___ and your inner voice says ___.”',
     '<b>Vary one element at a time.</b> New situation, new perspective, new setting or more escalation — so you learn what really drives results.',
     '<b>Name it as a series.</b> “Part 2”, a recurring title or a character name tells viewers there is more to come.'],
    '<p class="small"><b>Winning video:</b> overthinking a text from your boss.<br><b>Variations:</b> overthinking a text from your crush, from your landlord, from your mom (“call me”), and the boss’s perspective.</p>',
    '<p class="small"><b>Formula writing.</b> Take your best-performing video. Write its formula with blanks, then fill the blanks five different ways. That is your next week of content.</p>', key='Keep the structure. Change the moment. Learn from every variation.'),
     chapter=CH)

page(section_head('The scorecard', 'The 5R <em>Pre-Flight Score</em>',
                  'Score every idea before you film it. Two minutes of honesty can save an hour of editing.') +
     table(['R', 'Ask yourself', '0 points', '1 point', '2 points'], [
         ['Relatability', 'Is there a shared situation <i>and</i> a specific detail?', 'Topic only', 'Situation, no detail', 'Situation + sharp detail'],
         ['Recognition', 'Does it use my audience’s real feelings and words?', 'My assumption', 'Partly researched', 'Their exact words'],
         ['Retention', 'Is the moment clear in the first ~2 seconds, with a payoff?', 'Slow start', 'Clear start, weak end', 'Instant + strong payoff'],
         ['Reaction', 'Is there a natural reason to comment, share or save?', 'None', 'One trigger', 'Clear “send to” person'],
         ['Repetition', 'Could this become a format or series?', 'One-off', 'Maybe', 'Obvious variations'],
     ], widths=['16%', '36%', '15%', '16%', '17%']) + '''
<div class="g3" style="margin:4mm 0">
 <div class="card"><span class="n">8–10</span><h3>Film it</h3><p class="small">The idea is strong on every level. Spend your energy on execution.</p></div>
 <div class="card"><span class="n">5–7</span><h3>Sharpen it</h3><p class="small">Find the lowest score and improve that one R before filming. Usually it is the detail or the hook.</p></div>
 <div class="card"><span class="n">0–4</span><h3>Rethink it</h3><p class="small">Park the idea in your notes. It may become good later, combined with a better moment.</p></div>
</div>
<div class="cols">
<p>The score is not a prediction of views. Plenty of high-scoring videos will perform modestly and occasionally a rough idea will surprise you. What the score does is make your decisions <b>visible</b>. Over weeks, you will notice which R you habitually neglect — and that is the most valuable thing to fix.</p>
<p>Write the score next to each video in your tracking template (Bonus Vault). After a month, compare scores with results. If high scores and good results tend to line up, trust the scorecard more. If they don’t, look for what the scorecard is missing in your niche.</p>
</div>''', chapter=CH)

# ================================================================ 06 HOOK
CH = '06 — Mastering the Hook'
chapter_opener(6, 'Mastering <em>the Hook</em>',
               'You don’t get three seconds. You get one — and you have to earn the other two.',
               ['The anatomy of a hook', 'Seven hook types', 'Before &amp; after rewrites', 'The hook rules'],
               'ch6', 'Mastering the Hook', 1)

LAYERS = '''<svg viewBox="0 0 520 150" width="100%" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke-width="0.8">
<rect x="0" y="10" width="140" height="36" stroke="#55555b"/><rect x="0" y="57" width="140" height="36" stroke="#55555b"/><rect x="0" y="104" width="140" height="36" stroke="#55555b"/>
<path d="M140,28 C210,28 210,75 270,75 M140,75 L270,75 M140,122 C210,122 210,75 270,75" stroke="#8d8d94"/>
<circle cx="300" cy="75" r="30" stroke="#f3f2ef" stroke-width="1"/></g>
<g font-size="8" letter-spacing="2" fill="#f3f2ef"><text x="12" y="32">VISUAL</text><text x="12" y="79">TEXT</text><text x="12" y="126">VERBAL</text></g>
<g font-size="7" fill="#8d8d94"><text x="70" y="32">what they see</text><text x="70" y="79">what they read</text><text x="70" y="126">what they hear</text></g>
<text x="300" y="79" text-anchor="middle" font-size="9" letter-spacing="2.4" fill="#f3f2ef">STOP</text>
<g font-size="8.5" fill="#cfcfd3"><text x="350" y="62">When all three layers point</text><text x="350" y="76">at the same moment, the</text><text x="350" y="90">viewer understands instantly.</text></g>
</svg>'''

page(section_head('Anatomy', 'Three layers, <em>one moment</em>') + f'''
<div style="margin:1mm 0 4mm">{LAYERS}</div>
<div class="cols">
<p>A hook is not just the first sentence. It is everything the viewer experiences in the first moment, and it works on three layers at once.</p>
<p><b>The visual hook</b> is the first frame: a facial expression, a movement already in progress, an unusual angle, an object that hints at the situation. Many people decide on the image alone.</p>
<p><b>The text hook</b> is the line on screen. It names the moment, ideally in the viewer’s own words, short enough to read at a glance.</p>
<p><b>The verbal hook</b> is the first thing said — or the sound. It can repeat the text, add to it or contrast with it.</p>
<p>The strongest hooks align all three. A face frozen in panic + “when your mom says ‘we need to talk’” + silence is far stronger than any of those elements alone.</p>
<h3>What makes a hook work</h3>
<p><b>Instant recognition.</b> The viewer sees their own situation within a second. This is the relatable creator’s greatest advantage: you don’t need to explain a concept, only name a moment.</p>
<p><b>An open loop.</b> The hook raises a question the video answers — what happens next, how will they react, is this going to be as awkward as I think?</p>
<p><b>Tension.</b> Some friction: embarrassment, conflict, a small disaster. Comfort is pleasant; tension is watchable.</p>
</div>
''' + callout('XEIRA note', '<p>Write the hook <b>after</b> you know the payoff. A hook is a promise; you can only phrase it well once you know exactly what you are promising.</p>'),
     chapter=CH)

page(section_head('Formulas', 'Seven hook types <em>for relatable content</em>') +
     table(['Type', 'Formula', 'Example'], [
         ['The Specific Moment', '“When you…” + precise action', '“When you say ‘you too’ to the waiter who said ‘enjoy your meal’.”'],
         ['The POV', '“POV: you…” + situation in progress', '“POV: you’re the only one in the group chat who actually read the plan.”'],
         ['The Callout', '“If you… this is for you” / “Tell me you… without telling me”', '“If you’ve ever rehearsed ordering pizza on the phone, this is for you.”'],
         ['The Confession', '“I’m not proud of this, but…”', '“I’m not proud of this, but I’ve cancelled plans just to sit in the same room doing nothing.”'],
         ['The Contradiction', '“Nobody talks about how…” / “Why does nobody…”', '“Nobody talks about how exhausting it is to look busy at work.”'],
         ['The Question', 'A choice the viewer answers in their head', '“Are you a ‘leave at 7:58 for an 8:00 meeting’ person?”'],
         ['The Mid-Action Start', 'No text needed: open in the middle of the scene', 'You, frozen mid-sip, as your phone lights up with “can we talk?”'],
     ], widths=['21%', '32%', '47%']) + '''
<div class="cols" style="margin-top:3mm">
<p><b>Choosing the type.</b> The Specific Moment and POV are the workhorses of relatable content — they name the situation directly. Callouts work best for clearly defined audiences. Confessions invite comments because viewers want to confess too. Contradictions suit slightly more thoughtful content. Questions make viewers place themselves in a category. Mid-action starts are strongest when the image alone is unmistakable.</p>
<p><b>Mix types across your content.</b> Using the same hook every time makes an account feel predictable in the wrong way. Keep your format consistent, but rotate the hook type — and track which types your audience responds to most. The Bonus Vault holds 50 ready-to-adapt hooks across these types.</p>
</div>''', chapter=CH)

page(section_head('Practice', 'Before <em>&amp;</em> after',
                  'Most weak hooks have a good idea inside them. They just make the viewer wait for it.') +
     table(['Before', 'After', 'Why it’s stronger'], [
         ['“Let me tell you about my day at work.”', '“When the printer jams and you’re the only one who walked past it.”', 'Names a moment instead of announcing a story.'],
         ['“Things introverts do.”', '“Introverts when someone says ‘let’s go round and introduce ourselves’.”', 'A specific trigger everyone in the audience knows.'],
         ['“Is it just me or…”', '“Is it just me or do you also check your bank balance like it’s a horror film?”', 'Delivers the detail in the hook, not later.'],
         ['“My skincare routine lol.”', '“My skincare routine vs. my skincare routine after 11 p.m.”', 'Adds contrast and an open loop.'],
         ['“Wait for the end.”', '“The face I make when someone says ‘quick question’.”', 'Gives a reason to stay instead of asking for patience.'],
     ], widths=['28%', '40%', '32%']) + '''
<h4>The hook rules</h4>
<div class="g2" style="gap:3mm 9mm">''' + ol([
    '<b>Show, don’t announce.</b> Cut “hey guys”, “so today” and “wait for it”.',
    '<b>Front-load the key word.</b> Put the recognizable part — “mom”, “group chat”, “Monday” — at the start.',
    '<b>One line, one glance.</b> If the on-screen text needs more than a couple of seconds to read, shorten it.']) + \
    '<ol class="x" style="counter-reset:n 3">' + ''.join(f'<li>{x}</li>' for x in [
        '<b>Respect the safe zone.</b> Keep text away from the edges and the bottom, where captions and buttons cover it.',
        '<b>Honest promises only.</b> A misleading hook may stop the scroll, but viewers who feel tricked leave.',
        '<b>Write three, pick one.</b> For every idea, draft three hooks of different types. Choose the one you’d stop for.']) + '</ol></div>',
     chapter=CH)

# ================================================================ 07 SHARED
CH = '07 — Content That Gets Shared'
chapter_opener(7, 'Content That <em>Gets Shared</em>',
               'People don’t share videos. They share what the video says about them.',
               ['The emotional map', 'Humor, validation, nostalgia, frustration', 'Formats that carry relatability', 'The share test'],
               'ch7', 'Content That Gets Shared', 0)

MAP = '''<svg viewBox="0 0 520 250" width="100%" xmlns="http://www.w3.org/2000/svg">
<g stroke="#3a3a40" stroke-width="0.8"><line x1="260" y1="16" x2="260" y2="234"/><line x1="16" y1="125" x2="504" y2="125"/></g>
<g font-size="6.6" letter-spacing="2.2" fill="#76767d" text-anchor="middle"><text x="260" y="10">HIGH ENERGY</text><text x="260" y="246">CALM</text></g>
<g font-size="6.6" letter-spacing="2.2" fill="#76767d"><text x="16" y="119">LIGHT</text><text x="504" y="119" text-anchor="end">HEAVY</text></g>
<g font-family="Cormorant" font-size="21" fill="#f3f2ef">
<text x="40" y="50">Humor &amp; chaos</text><text x="284" y="50">Shared frustration</text>
<text x="40" y="168">Nostalgia &amp; comfort</text><text x="284" y="168">Quiet validation</text></g>
<g font-size="8.4" fill="#a9a9af">
<text x="40" y="68">Awkward moments, absurd habits, tiny disasters.</text><text x="40" y="88" fill="#f3f2ef">→ Tag a friend</text>
<text x="284" y="68">Everyday annoyances, unfair rules of adult life.</text><text x="284" y="88" fill="#f3f2ef">→ “Finally someone said it”</text>
<text x="40" y="186">Childhood details, small joys, seasonal rituals.</text><text x="40" y="206" fill="#f3f2ef">→ Share, save, reminisce</text>
<text x="284" y="186">Overthinking, loneliness, unspoken feelings.</text><text x="284" y="206" fill="#f3f2ef">→ Long comments, follows</text></g>
</svg>'''

page(section_head('Emotion', 'The emotional <em>map</em>',
                  'Every shareable video sits somewhere on this map. Knowing where helps you predict how people will react.') + f'''
<div style="border:.5pt solid #29292e;background:#0f0f11;padding:5mm 5mm 3mm;margin-bottom:5mm">{MAP}</div>
<div class="cols small">
<p><b>Humor &amp; chaos</b> is the most shareable corner. It thrives on exaggerated reactions and absurd specifics. Its weakness: it’s crowded, so detail matters more than ever.</p>
<p><b>Shared frustration</b> produces “finally someone said it” moments. Keep it light and observational; bitterness turns viewers away.</p>
<p><b>Nostalgia &amp; comfort</b> works through details people forgot they remembered. It earns saves and long comment threads.</p>
<p><b>Quiet validation</b> is the softest and often most loyal corner: content that says “you’re not the only one”. It builds deep connection — and needs real care.</p>
</div>
<div class="cols" style="margin-top:4mm">
<p><b>Use the map to plan, not to box yourself in.</b> Most accounts have a home quadrant that fits the creator’s personality, plus occasional visits to the others. A mostly funny account that sometimes posts a quiet, honest video often finds that those videos create the strongest bond.</p>
<p><b>Blend corners for depth.</b> Many of the best relatable videos combine humor on the surface with validation underneath: you laugh at the exaggerated overthinking, but you share it because it made you feel less alone.</p>
</div>''' + callout('Exercise', '<p>Place your last ten videos on the map. Which quadrant is empty? Plan one video for it this week — and compare the comments to your usual ones.</p>', 'ex'),
     chapter=CH)

page(section_head('Formats', 'Formats that <em>carry relatability</em>') + '''
<div class="g3" style="gap:3.5mm">
 <div class="card"><span class="tag">POV</span><h3>Point of view</h3><p class="small">Puts the viewer inside the situation. Best for moments seen through someone’s eyes: “POV: you’re the friend who…”</p></div>
 <div class="card"><span class="tag">List</span><h3>“Things that…”</h3><p class="small">A sequence of small moments around one theme. Easy to watch, highly saveable, ideal for testing which detail resonates most.</p></div>
 <div class="card"><span class="tag">Skit</span><h3>Two characters</h3><p class="small">You play both roles: you and your mom, you and your boss. Conflict and contrast are built in.</p></div>
 <div class="card"><span class="tag">Inner voice</span><h3>Text vs. reality</h3><p class="small">What you say vs. what you think, shown with on-screen text. Perfect for social awkwardness and overthinking.</p></div>
 <div class="card"><span class="tag">Contrast</span><h3>Expectation vs. reality</h3><p class="small">The plan and what actually happened. The gap is the punchline and the source of recognition.</p></div>
 <div class="card"><span class="tag">Story</span><h3>Storytime</h3><p class="small">A short personal story with a relatable core. Needs the strongest hook and the tightest edit of all formats.</p></div>
 <div class="card"><span class="tag">Reply</span><h3>Comment replies</h3><p class="small">Turn a comment into a video. It rewards your community and comes with a built-in audience.</p></div>
 <div class="card"><span class="tag">Stitch</span><h3>Stitch &amp; duet</h3><p class="small">React to or continue a relatable video in your niche — with your own angle, not just agreement.</p></div>
 <div class="card"><span class="tag">Silent</span><h3>Facial reaction</h3><p class="small">One line of text, one expression, no words. Fast to film and surprisingly powerful when the moment is precise.</p></div>
</div>
<h4>The share test — five questions before you post</h4>
<div class="g2" style="gap:0 9mm">''' + ol(['Can I name a specific person the viewer will think of?', 'Does it make the sharer look funny, honest or understood?', 'Is it clear without context — even for someone who doesn’t know me?']) + \
    '<ol class="x" style="counter-reset:n 3">' + ''.join(f'<li>{x}</li>' for x in ['Is there a detail someone would quote in the comments?', 'Would I send this to a friend if someone else had made it?']) + '</ol></div>',
     chapter=CH)

# ================================================================ 08 STRUCTURE
CH = '08 — Video Structure'
chapter_opener(8, 'Video <em>Structure</em>',
               'Retention isn’t luck. It is architecture.',
               ['The six-beat structure', 'A video, broken down', 'Retention techniques', 'Finding the right length'],
               'ch8', 'Video Structure', 1)

TL = '''<svg viewBox="0 0 520 120" width="100%" xmlns="http://www.w3.org/2000/svg">
<line x1="6" y1="60" x2="514" y2="60" stroke="#55555b" stroke-width="0.8"/>
<path d="M6,100 C60,96 90,40 150,44 C220,50 250,30 330,24 C380,20 410,60 440,58 C470,56 490,90 514,96" fill="none" stroke="#2f2f35" stroke-width="0.8" stroke-dasharray="3 3"/>
<g fill="#0c0c0d" stroke="#d9b2b7" stroke-width="0.9"><circle cx="20" cy="60" r="5"/><circle cx="110" cy="60" r="5"/><circle cx="210" cy="60" r="5"/><circle cx="320" cy="60" r="5"/><circle cx="410" cy="60" r="5"/><circle cx="500" cy="60" r="5"/></g>
<g font-size="7.6" letter-spacing="2" fill="#f3f2ef" text-anchor="middle"><text x="20" y="40">HOOK</text><text x="110" y="40">CONTEXT</text><text x="210" y="40">BUILD</text><text x="320" y="40">TURN</text><text x="410" y="40">PAYOFF</text><text x="500" y="40">LOOP</text></g>
<g font-size="7" fill="#8d8d94" text-anchor="middle"><text x="20" y="82">first moment</text><text x="110" y="82">a beat</text><text x="210" y="82">escalate</text><text x="320" y="82">the twist</text><text x="410" y="82">the punchline</text><text x="500" y="82">back to start</text></g>
</svg>'''

page(section_head('Architecture', 'The six-beat <em>structure</em>',
                  'Not a rigid template — a checklist of jobs that every short relatable video has to do.') + f'''
<div style="margin:2mm 0 5mm">{TL}</div>
<div class="cols">
<p><b>1 · Hook.</b> The situation appears immediately, visually and in text. The viewer knows what this is about before they decide to scroll.</p>
<p><b>2 · Context.</b> One quick beat that grounds the scene: who, where, what’s at stake. Often this is the same shot as the hook. Never longer than it needs to be.</p>
<p><b>3 · Build.</b> The situation escalates. Each beat should be slightly worse, funnier or more specific than the last. This is where most relatable details live.</p>
<p><b>4 · Turn.</b> Something shifts: an unexpected reaction, a reveal, a change of perspective. The turn is what makes the video feel like a story rather than a list.</p>
<p><b>5 · Payoff.</b> The punchline or emotional landing. It should resolve the hook’s promise — and it should come quickly after the turn.</p>
<p><b>6 · Loop.</b> End cleanly, ideally on a frame or line that connects back to the opening, so the replay feels seamless. Cut before the energy drops.</p>
</div>
''' + callout('A note on timing', '<p>For a typical short relatable video of roughly 10 to 30 seconds, the hook takes the first moment and the payoff usually lands in the last quarter. These are orientations, not rules: a seven-second facial reaction may only have hook, turn and payoff; a two-minute storytime has many builds. Let the idea decide the length — as long as it needs, as short as possible.</p>'),
     chapter=CH)

page(section_head('In practice', 'A video, <em>broken down</em>',
                  'Idea: “When your mom says ‘call me when you can’ — no other context.”') +
     table(['Beat', 'On screen', 'Text overlay', 'Job'], [
         ['Hook', 'Close-up: your face lit by your phone. You stop chewing.', '“Mom: call me when you can.”', 'Names the moment instantly'],
         ['Context', 'You slowly put the phone face-down on the table.', '“No emoji. No context.”', 'Raises the stakes'],
         ['Build 1', 'Quick cut: you pacing, mouthing possible reasons.', '“Did I forget a birthday?”', 'Escalation'],
         ['Build 2', 'You checking your bank app, then your calendar.', '“Did someone… die?”', 'Bigger escalation'],
         ['Turn', 'You finally call. Your face shifts from panic to disbelief.', '—', 'The reveal'],
         ['Payoff', 'Mom’s voice: “What’s the Wi-Fi password again?”', '“10 minutes of my life.”', 'Punchline'],
         ['Loop', 'Your phone buzzes again: “Mom: call me when you can.”', '—', 'Returns to the start'],
     ], widths=['12%', '38%', '28%', '22%']) + '''
<h4>Retention techniques</h4>
<div class="g2" style="gap:0 9mm">''' + ul([
    '<b>Cut the dead air.</b> Remove breaths, pauses and the half-second before you start speaking.',
    '<b>Change something every few seconds:</b> a cut, an angle, a text line, a zoom.',
    '<b>Use captions</b> for speech, so the video works on mute.']) + ul([
    '<b>Don’t explain the joke.</b> Trust the viewer to get it — they will.',
    '<b>Let the payoff breathe</b> for a beat, then end. Don’t add an outro.',
    '<b>Rewatch it cold</b> after an hour. Wherever you feel impatient, cut.']) + '</div>',
     chapter=CH)
