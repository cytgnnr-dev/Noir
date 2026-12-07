from engine import *

# ================================================================ 03 NICHE & AESTHETIC
CH = '03 · Niche & Aesthetic'
chapter_cover(3, 'Finding Your Niche<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">&amp; Aesthetic</em>', 'The Identity Issue',
              [('THE NICHE FORMULA', 'One sentence that tells people why to follow'), ('NICHES THAT WORK', 'Real examples for slideshow creators'),
               ('YOUR AESTHETIC KIT', 'Colours, edits, fonts &amp; mood — locked in')], 'ch3', 'Finding Your Niche and Aesthetic', deco='star', badge='FIND YOUR|VIBE')

page(head('Your niche', 'Be someone’s <em>favourite,</em> not everyone’s okay.',
          'A niche isn’t a cage. It’s a promise: “follow me and you’ll get more of this feeling.”') + '''
<div class="cols">
<p>When someone lands on your profile, they decide in seconds whether to follow. The question in their head is simple: <i>will I get more of what I just enjoyed?</i> If your last six posts are a recipe, a rant, a sunset, a dance, a book review and a random selfie, the honest answer is “who knows?” — and they leave.</p>
<p>A niche solves that. Not by limiting you to one topic forever, but by giving your account a recognisable centre. The strongest niches combine three things: <b>who</b> it’s for, <b>what</b> you post and <b>how it makes people feel</b>.</p>
<p>And please don’t choose something huge and vague like “lifestyle” or “fashion”. Big topics are crowded. Specific angles stand out: not “fashion”, but “outfits for girls who are always cold”. Not “study content”, but “studying when your attention span is a goldfish”.</p>
</div>
<div class="box dark" style="text-align:center;padding:6mm"><div class="lab">The niche formula</div>
<p style="font-family:Bodoni;font-style:italic;font-size:17pt;line-height:1.3;color:#fff;margin:0">“I post <span style="color:#ff2e8f">[what]</span> for <span style="color:#ff2e8f">[who]</span><br>who want to feel <span style="color:#ff2e8f">[feeling]</span>.”</p></div>
<h4>Slideshow niches <b>that make sense</b></h4>''' + table(['Niche', 'Who it’s for', 'The feeling'], [
    ['Outfit ideas for petite girls', 'Shorter girls tired of clothes that drown them', 'Finally, someone gets it'],
    ['Relatable uni life', 'Students surviving deadlines and group projects', '“This is literally me”'],
    ['That-girl on a budget', 'People who want the vibe without the price tag', 'Inspired, not broke'],
    ['Small-room aesthetic', 'Renters and students with tiny spaces', 'My room could look like that'],
    ['Beginner gym girl diaries', 'Women who feel lost in the weights section', 'Less alone, more brave'],
], ['32%', '40%', '28%']) + box('Exercise · Write your formula', '<p>Write your niche formula three different ways. Read them out loud. Keep the one that makes you think “I could post about this for a year”.</p>' + lines(1)),
     chapter=CH)

SW = lambda c, n: f'<div style="text-align:center"><div style="width:100%;height:13mm;border-radius:3mm;background:{c};border:.6pt solid #e0c8cf"></div><div class="tiny" style="margin-top:1mm">{n}</div></div>'
page(head('Your aesthetic', 'Make them recognise you <em>before</em> they read your name.') + '''
<div class="cols">
<p>Your aesthetic is the visual signature of your account: the colours, the type of pictures, the editing style, the fonts and the overall mood. When it’s consistent, people start recognising your posts in the feed before they see your username. That recognition is gold — it builds familiarity, and familiarity builds follows.</p>
<p>Consistent doesn’t mean identical. Think of it like a personal style: you don’t wear the same outfit every day, but people still know it’s you. Pick a few <b>rules</b> and repeat them. Everything else can change.</p>
</div>
<h4>Build your <b>aesthetic kit</b></h4>
<div class="g2" style="grid-template-columns:1.1fr 1fr;gap:6mm;align-items:start">
<div>''' + ol([
    '<b>Palette.</b> Choose three to five colours that keep showing up — in your pictures, backgrounds and text.',
    '<b>Picture style.</b> Close-ups or wide shots? Flash photography or soft daylight? Mirror selfies or Pinterest-style flat lays?',
    '<b>Editing.</b> One preset or filter recipe you always use, so the brightness and warmth stay consistent.',
    '<b>Text style.</b> One or two fonts and one way of placing text — e.g. white text with a black outline, always centred.',
    '<b>Mood words.</b> Three words your posts should feel like: “soft, funny, chaotic” or “clean, calm, expensive”.']) + '''</div>
<div class="card"><span class="tag">Example kit</span><h3 style="font-size:13pt">“Soft chaos”</h3>
<div class="g3" style="grid-template-columns:repeat(4,1fr);gap:2mm;margin:2mm 0 3mm">''' + SW('#f9d3e3', 'blush') + SW('#fbf4ec', 'cream') + SW('#c5c9d0', 'silver') + SW('#0e0b0c', 'black') + '''</div>
<p class="small" style="margin-bottom:1.5mm"><b>Pictures:</b> flash selfies, messy desk shots, coffee cups.</p>
<p class="small" style="margin-bottom:1.5mm"><b>Edit:</b> slightly warm, soft contrast.</p>
<p class="small" style="margin-bottom:1.5mm"><b>Text:</b> lowercase, white box behind text.</p>
<p class="small" style="margin:0"><b>Mood:</b> cosy, funny, honest.</p></div>
</div>
''' + box('Exercise · Profile grid test', '<p>Open your profile and squint at your last nine posts. Do they look like they belong to the same person? Write down which kit rule would make the biggest difference — and apply it to your next three posts.</p>', 'cream'),
     chapter=CH)

# ================================================================ 04 THE PERFECT SLIDESHOW
CH = '04 · The Slideshow'
chapter_cover(4, 'Creating the<br><em style="font-style:italic;font-weight:500">Perfect Slideshow</em>', 'The Slideshow Issue',
              [('THE ANATOMY', 'First slide, middle slides, last slide'), ('THE FORMULA', 'A slide-by-slide blueprint you can copy'),
               ('FORMATS THAT SLAY', 'Eight slideshow styles to rotate')], 'ch4', 'Creating the Perfect Slideshow', hot=True, deco='bow', badge='MUST|READ!')

page(head('Anatomy of a slideshow', 'Three jobs, <em>one swipe</em> at a time.',
          'A great slideshow isn’t a pile of pretty pictures. It’s a tiny story where every slide earns the next swipe.') + f'''
<div style="display:flex;justify-content:space-around;margin:2mm 0 5mm">
{phone('things that make<br>you look expensive<br>(on a budget) ✨', 'cream', emo='💎', dots=6, on=0, label='<b>Slide 1</b> · The hook')}
{phone('2. matching<br>your jewellery<br>metals', 'baby', emo='💍', dots=6, on=2, label='<b>Slides 2–5</b> · The value')}
{phone('6. and confidence.<br>that one’s free 💅', 'pink', emo='👑', dots=6, on=5, label='<b>Last slide</b> · The payoff')}
</div>
<div class="g3">
 <div class="card"><span class="n">01</span><h3>The hook slide</h3><p class="small">Stops the scroll and makes a promise. Clear text, a strong picture, an idea people want to see completed.</p></div>
 <div class="card"><span class="n">02</span><h3>The value slides</h3><p class="small">Deliver on the promise, one idea per slide. Each one should make the viewer curious about the next.</p></div>
 <div class="card"><span class="n">03</span><h3>The payoff slide</h3><p class="small">Ends with a twist, a punchline, a takeaway or a question that gets people commenting.</p></div>
</div>
<div class="cols" style="margin-top:4mm">
<p><b>How many slides?</b> TikTok’s photo mode lets you add a lot of pictures (up to 35 at the time of writing — check the app, it changes). More isn’t better. Most strong slideshows tell their story in roughly five to ten slides. Every extra slide is another chance for someone to lose interest, so cut anything that doesn’t add something new.</p>
<p><b>The secret sauce is momentum.</b> Numbered lists (“1/7”), unfinished sentences and a promise on slide one (“the last one is the most important”) give people a reason to keep swiping — but only if you actually deliver. Fake promises make people leave and never come back.</p>
</div>''', chapter=CH)

page(head('The formula', 'Your slide-by-slide <em>blueprint</em>') +
     '<p class="lead" style="margin-bottom:3mm">Example slideshow: <i>“Signs you’re the mum friend of the group”</i></p>' + table(
    ['Slide', 'Its job', 'Text on the slide', 'Picture idea'], [
        ['1', 'Hook — name the person', '“signs you’re the mum friend (be honest)”', 'You looking stern holding a water bottle'],
        ['2', 'Easy recognition', '“your bag contains plasters, snacks and a phone charger”', 'Open bag, flat lay'],
        ['3', 'Escalation', '“you text ‘home safe?’ to everyone after a night out”', 'Phone screen or night selfie'],
        ['4', 'Specific detail', '“you’ve said ‘drink some water’ at least 6 times tonight”', 'Glass of water in club lighting'],
        ['5', 'Bigger detail', '“you have everyone’s allergies memorised”', 'Restaurant menu close-up'],
        ['6', 'Twist / payoff', '“and nobody ever asks if YOU got home safe 🥲”', 'You alone in a taxi, soft light'],
    ], ['9%', '24%', '37%', '30%']) + '''
<div class="cols">
<h3>Why this works</h3>
<p>Slide 1 names a <b>role people instantly assign to someone</b> — which makes them want to tag that friend. The middle slides get more specific, so recognition grows with every swipe. The last slide flips from funny to slightly emotional, which gives people a reason to comment (“this is so real 😭”) and to share.</p>
<h3>Text rules for slides</h3>
''' + ul(['One idea per slide. If you need a full stop, you probably need a new slide.',
          'Keep text short enough to read in about two seconds.',
          'High contrast: white text with a dark outline or a white box with black text.',
          'Keep text away from the edges and the bottom, where buttons and captions cover it.',
          'Write like you talk to your best friend, not like a brochure.']) + '''</div>
''' + box('Exercise · Copy the formula', '<p>Choose a role in your niche (“the overthinker”, “the gym beginner”, “the girl who always overpacks”). Write six slides using the table above as your template. Then cut one slide — it will be better.</p>'),
     chapter=CH)

FORMATS = [
    ('The POV story', 'Put the viewer inside a situation: “POV: you said you’d only have one drink”. Each slide moves the story forward.'),
    ('The list', '“Things that…”, “Signs you…”, “Habits of…”. Easy to follow, very saveable, perfect for testing ideas.'),
    ('The ranking', '“Ranking my outfits from ‘it’s giving’ to ‘it’s not giving’”. Built-in curiosity and comment fuel.'),
    ('Before &amp; after', 'Room glow-ups, outfit transformations, “my plan vs. what happened”. Contrast is irresistible.'),
    ('The photo dump with a story', 'A week, a trip, a mood — tied together by text that gives it meaning: “a week of pretending I’m a morning person”.'),
    ('Things nobody tells you', 'Insider truths about a topic you know: first jobs, uni, moving out, beginner gym life.'),
    ('The breakdown', 'Explain something visual: an outfit piece by piece, a makeup look step by step, a room corner by corner.'),
    ('The series', '“Part 2”, “Day 4 of…”, a recurring title. Gives people a reason to follow so they don’t miss the next one.'),
]
page(head('Formats', 'Eight slideshow formats <em>to rotate</em>',
          'Same niche, different shapes. Rotating formats keeps your feed fresh while your aesthetic keeps it recognisable.') +
     '<div class="g2" style="gap:3.5mm">' + ''.join(
         f'<div class="card"><div style="display:flex;gap:3mm;align-items:baseline"><span class="n" style="font-size:16pt;margin:0">{k:02d}</span><h3 style="margin:0">{t}</h3></div><p class="small" style="margin:1.5mm 0 0">{d}</p></div>'
         for k, (t, d) in enumerate(FORMATS, start=1)) + '</div>' +
     box('Pre-post slideshow check', '<div class="g2" style="gap:0 6mm">' + checklist(['Slide 1 makes a clear promise', 'One idea per slide', 'Text readable in ~2 seconds', 'No text in the edges or bottom area']) +
         checklist(['Every slide adds something new', 'The last slide pays off', 'Pictures match my aesthetic kit', 'Sound fits the mood (Ch. 07)']) + '</div>'),
     chapter=CH)

# ================================================================ 05 PICTURES & VISUAL STORIES
CH = '05 · Visual Stories'
chapter_cover(5, 'Choosing Pictures<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">&amp; Visual Stories</em>', 'The Picture Issue',
              [('THE PICTURE TEST', 'Six questions before a photo makes the cut'), ('VISUAL STORYTELLING', 'Setup, tension, twist, payoff'),
               ('PLAY IT SAFE', 'Whose photos can you actually use?')], 'ch5', 'Choosing Pictures and Building Visual Stories', deco='diamond', badge='SAY|CHEESE')

page(head('Picture perfect', 'Not every pretty picture <em>deserves a slide.</em>') + '''
<div class="cols">
<p>In a slideshow, pictures do two jobs at once: they make people stop, and they carry the meaning of your text. A beautiful photo that doesn’t support the text is decoration. A slightly imperfect photo that makes the text funnier or more emotional is content.</p>
<p>The best slideshow pictures usually have <b>a clear subject</b> (you can tell what you’re looking at instantly), <b>emotion or atmosphere</b> (a mood, a facial expression, a vibe) and <b>space for text</b> (a calm area where your words can sit without fighting the picture).</p>
<h3>Use pictures you’re allowed to use</h3>
<p>The safest option is always your own photos. Pictures you find on Pinterest or Google are usually owned by someone else, and reposting them without permission can lead to removed posts or copyright problems. If you use other images, use sources that clearly allow it and follow their terms. Your own camera roll is also more authentic — and authenticity performs.</p>
</div>
<h4>The six-question <b>picture test</b></h4>
<div class="g3" style="gap:3mm">
 <div class="card"><span class="n">01</span><p class="small"><b>Is it sharp and well lit?</b> Blurry by accident looks careless; blurry on purpose looks like a choice.</p></div>
 <div class="card"><span class="n">02</span><p class="small"><b>Does it support the text?</b> If you swapped it for a random picture, would the slide lose meaning?</p></div>
 <div class="card"><span class="n">03</span><p class="small"><b>Is there room for text?</b> Busy backgrounds kill readability.</p></div>
 <div class="card"><span class="n">04</span><p class="small"><b>Does it fit my aesthetic kit?</b> Colours, edit and mood.</p></div>
 <div class="card"><span class="n">05</span><p class="small"><b>Is it different from the slide before?</b> Vary angles, distances and subjects.</p></div>
 <div class="card"><span class="n">06</span><p class="small"><b>Do I own it or have permission?</b> If not, it doesn’t make the cut.</p></div>
</div>
''' + box('Diva tip', '<p>Start a “content” album on your phone and save every photo that could become a slide: outfits, coffee, messy desks, sunsets, your face mid-reaction. Future you will be very grateful at 11 p.m. on a posting day.</p>', 'dark'),
     chapter=CH)

page(head('Visual storytelling', 'Turn your camera roll <em>into a story.</em>') + f'''
<div style="display:flex;justify-content:space-between;margin:1mm 0 4mm">
{phone('me: this week<br>i’m becoming<br>a morning person', 'cream', emo='☀️', dots=4, on=0, label='<b>Setup</b>')}
{phone('monday 6am:<br>thriving ☀️', 'baby', emo='🧘‍♀️', dots=4, on=1, label='<b>Build</b>')}
{phone('wednesday:<br>negotiating with<br>my alarm', 'pink', emo='⏰', dots=4, on=2, label='<b>Tension</b>')}
{phone('friday:<br>who was she?', 'dark', 'ovw', emo='🫠', dots=4, on=3, label='<b>Payoff</b>')}
</div>
<div class="cols">
<p>Your slides should feel like a sequence, not a random dump. The simplest structure borrows from every good story: <b>setup</b> (here’s the situation), <b>build</b> (it develops), <b>tension</b> (something goes wrong or gets more extreme) and <b>payoff</b> (the twist, the punchline or the lesson).</p>
<h3>Sequencing tips</h3>
''' + ul(['<b>Open with your strongest image</b> — or your most intriguing one. Save the second strongest for the end.',
          '<b>Alternate distances:</b> close-up, wide shot, detail, face. Variety keeps the eye awake.',
          '<b>Let colours flow.</b> Similar tones from slide to slide feel calm and premium; a sudden contrast can mark the twist.',
          '<b>Faces create connection.</b> A real expression on the payoff slide often lands harder than an object.',
          '<b>Use the last slide as a full stop:</b> a reaction, a punchline or a question that invites comments.']) + '''
</div>
''' + box('Exercise · Storyboard it', '<p>Pick a small story from your week. Sketch four boxes in your notes: setup, build, tension, payoff. Write one line of text for each and choose a photo from your camera roll for every box.</p>', 'cream'),
     chapter=CH)

# ================================================================ SPECIAL: CREATOR INSIGHTS
CH = 'Special · Creator Insights'
page(f'''<div style="display:flex;justify-content:space-between;align-items:flex-start">
<div><div class="kicker">{sparkle('2.6mm')}Special section</div>
<h2 style="font-size:36pt">Real-World<br><em>Creator Insights</em></h2>
<p class="lead" style="max-width:120mm">Growing with slideshows — what I learned building an account around relatable content.</p></div>
<div style="margin-top:2mm;transform:rotate(10deg)">{bow('30mm')}</div></div>
<div class="cols">
<p>This guide isn’t written from a theory book. The account behind it was built around <b>relatable slideshow content</b> — the kind of posts that make someone stop, think “wait, that’s me” and send it to a friend. Once I committed to that direction properly, reach picked up noticeably within roughly the first week.</p>
<p>Before you get excited: I’m not going to throw follower counts, screenshots or income claims at you. A good start is encouraging, but it isn’t proof that a method works for everyone, and it would be dishonest to sell it that way. What I <i>can</i> share are the principles I work with and the lessons that shaped this guide.</p>
<h3>What changed when I changed direction</h3>
<p>The biggest shift wasn’t a new app, a trending sound or a posting hack. It was deciding what the account was for: showing everyday moments people recognise themselves in, in a format that’s quick to consume. Slideshows made that easy — no filming, no talking to a camera, just pictures, words and timing.</p>
<p>The response felt different too. People weren’t just scrolling past; they were reacting to the posts as if they were about <i>them</i>. That’s the whole point of relatable content — and it’s why this guide keeps coming back to it.</p>
</div>
''' + box('The honest note', '<p>Everything in this section is personal experience, not data. Your niche, timing and audience are different — use these insights as inspiration and test them on your own account.</p>', 'dark'),
     cls='pink', chapter=CH, toc=('S', 'Real-World Creator Insights'), anchor='insights')

LESSONS = [
    ('The first slide is a mirror.', 'The slideshows that feel strongest name a situation people know instantly. I write the first slide as if I’m describing someone in my group chat.'),
    ('Text sounds like a text message.', 'Lowercase, honest, a little dramatic. Slides that sound like a brochure feel like an ad. Slides that sound like a friend feel like content.'),
    ('Pictures support, text leads.', 'In relatable slideshows the words carry the joke or the feeling. The picture sets the mood — it doesn’t need to be perfect, it needs to fit.'),
    ('Posting regularly teaches you faster.', 'Every post is a small experiment. Showing up consistently gave me more chances to learn what my audience actually responds to.'),
    ('Comments are the idea notebook.', 'When people write “do one about…” or share their own version, that’s the next slideshow, handed to you for free.'),
    ('One quiet post means nothing.', 'Some posts take off, some don’t, and the reasons aren’t always obvious. I judge formats over several posts, never a single one.'),
]
page(head('Lessons I live by', 'Six slideshow lessons <em>from the inside</em>') +
     '<div class="g2" style="gap:4mm">' + ''.join(
         f'<div class="card"><span class="n">{k:02d}</span><h3>{t}</h3><p class="small">{d}</p></div>' for k, (t, d) in enumerate(LESSONS, start=1)) + '</div>' +
     '<div class="pull" style="margin-top:6mm">Relatable doesn’t mean boring. It means specific enough that someone feels personally called out — in the best way.</div>',
     cls='pink', chapter=CH)

# ================================================================ 06 CAPTIONS
CH = '06 · Captions'
chapter_cover(6, 'Captions That Make<br><em style="font-style:italic;font-weight:500">People Engage</em>', 'The Caption Issue',
              [('TWO KINDS OF CAPTIONS', 'Text on the slide vs. the description'), ('CAPTION FORMULAS', 'Copy, paste, personalise'),
               ('COMMENTS WITHOUT BEGGING', 'Engagement that isn’t bait')], 'ch6', 'Captions That Make People Engage', hot=True, deco='heart', badge='COPY &amp;|PASTE')

page(head('Caption basics', 'Words that make people <em>stay, type and send.</em>') + '''
<div class="g2" style="gap:5mm;margin-bottom:3mm">
<div class="card"><span class="tag">On the slide</span><h3>The text overlay</h3><p class="small">The words on your pictures. They hook, tell the story and deliver the punchline. Most people read these first — and many read nothing else.</p></div>
<div class="card"><span class="tag">Under the post</span><h3>The description</h3><p class="small">The caption below your post. It adds context, a second joke or a question, and helps TikTok and search understand what your post is about.</p></div>
</div>
<div class="cols">
<h3>The four jobs of a description</h3>
''' + ol(['<b>Add something.</b> Don’t repeat slide one. Add a second layer: a confession, a joke, the backstory.',
          '<b>Start a conversation.</b> Give people something easy to answer: a choice, an opinion, their own version.',
          '<b>Help people find you.</b> Use words people would search for: “small bedroom ideas”, “uni outfit ideas”, “first gym session”. TikTok is used like a search engine more and more.',
          '<b>Sound like you.</b> Same voice as your slides. Consistency is part of your brand.']) + '''
<h3>Long or short?</h3>
<p>TikTok allows long descriptions, which is great for searchable keywords and storytelling. But the first line matters most, because it’s what people see before tapping “more”. Put the hook up front and the details after.</p>
<h3>Hashtags</h3>
<p>Use a few relevant hashtags that describe your topic and audience (#outfitideas, #unilife, #smallroom). Skip long lists of generic tags — they don’t describe anything.</p>
</div>
''' + box('Comments without begging', '<p>“Comment ❤️ if you agree” feels like bait and viewers know it. Instead, make commenting <b>natural</b>: ask a real choice (“team flash photos or natural light?”), leave a debatable opinion, or end with a confession people want to match (“the last one is my entire personality”).</p>'),
     chapter=CH)

page(head('Formulas', 'Caption formulas <em>that work</em>') + table(
    ['Formula', 'Example'], [
        ['The confession', '“not me doing all of these in one day 💀”'],
        ['The choice', '“be honest: which one are you, 3 or 5?”'],
        ['The second punchline', '“number 6 is free therapy and I will not be taking questions”'],
        ['The callout', '“send this to the friend who said ‘i’m 5 minutes away’ from their bed”'],
        ['The context', '“made this after my third ‘quick’ trip to the shops today”'],
        ['The searchable', '“small bedroom ideas that actually work for renters (no drilling)”'],
        ['The series hook', '“part 3 because you lot keep asking 🫶 which one should part 4 be?”'],
        ['The soft opinion', '“unpopular opinion but slide 4 is the only correct answer”'],
    ], ['30%', '70%']) + '''
<h4>Before <b>&amp;</b> after</h4>
<div class="g2" style="gap:3.5mm">
 <div class="card"><span class="tag">Before</span><p class="small">“My outfits this week! Hope you like them 💕 #fashion #outfit #fyp #viral”</p>
 <span class="tag" style="margin-top:2mm">After</span><p class="small"><b>“rating my outfits by how many compliments vs. how many ‘are you cold?’ i got. #outfitideas #autumnoutfits”</b></p></div>
 <div class="card"><span class="tag">Before</span><p class="small">“Study tips! Let me know what you think!”</p>
 <span class="tag" style="margin-top:2mm">After</span><p class="small"><b>“tip 4 saved my whole semester. which one are you trying first? #studytips #unilife”</b></p></div>
</div>
''' + box('Exercise · Rewrite three', '<p>Take the descriptions of your last three posts. Rewrite each using a different formula from the table. Use the new versions as models for your next posts — and check which formula gets the most comments.</p>', 'cream'),
     chapter=CH)
