from engine import *

# ================================================================ 07 SOUNDS
CH = '07 · Sounds'
chapter_cover(7, 'Choosing the<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">Right Sounds</em>', 'The Sound Issue',
              [('TRENDING OR TIMELESS?', 'When to ride a trend and when to skip it'), ('MOOD MATCHING', 'The sound is half the meaning'),
               ('THE SMALL PRINT', 'Business accounts &amp; music rights')], 'ch7', 'Choosing the Right Sounds', deco='star', badge='TURN IT|UP!')

page(head('Sound on', 'The sound is <em>half the vibe.</em>',
          'Same slides, different sound, completely different post. Your audio tells people how to feel before they’ve read a word.') + '''
<div class="cols">
<p>On a slideshow, the sound plays while people swipe. That means it sets the emotional tone for everything they see: a dramatic orchestral track turns a list of minor inconveniences into comedy; a soft acoustic song turns the same photos into nostalgia. Choose the sound <b>after</b> you know what feeling your slides should create, not before.</p>
<h3>Trending sounds</h3>
<p>Sounds that many people are using can help your post feel current and familiar, and some viewers actively enjoy seeing a trend in different niches. You can spot them in your own For You feed (the same sound appearing again and again), in the sound’s page inside the app and in TikTok’s own trend tools such as the Creative Center. A trend works best when it genuinely <b>fits your idea</b> — forcing a sound that doesn’t match your slides just feels random.</p>
<h3>Evergreen sounds</h3>
<p>Some sounds never really leave: cinematic swells, soft piano, a well-known “dramatic” cue. They’re great for content you want to feel timeless. Build a small library of sounds that match your aesthetic kit and reuse them — that consistency becomes part of your signature.</p>
<h3>The small print</h3>
<p>If you use a <b>business account</b>, you’ll typically only have access to music licensed for commercial use (TikTok’s Commercial Music Library), not every popular song. Personal accounts have wider access, but platform rules still apply. If a sound is muted or removed later, that’s usually a rights issue, not a punishment.</p>
</div>
''' + box('Mood matching cheat sheet', '<div class="g2" style="gap:1mm 8mm">' + table(['Your post feels…', 'Try a sound that is…'], [
    ['Funny / chaotic', 'Dramatic, over-the-top, sudden drops'], ['Nostalgic', 'Soft, acoustic, slightly sad'], ['Confident / glow-up', 'Bold beats, “main character” energy']], ['45%', '55%']) +
    table(['Your post feels…', 'Try a sound that is…'], [
        ['Cosy / calm', 'Lo-fi, piano, rainy-day vibes'], ['Relatable rant', 'Sarcastic or ironic audio'], ['Romantic / dreamy', 'Airy vocals, slow tempo']], ['45%', '55%']) + '</div>'),
     chapter=CH)

page(head('Step by step', 'How to choose a sound <em>in five minutes</em>') + ol([
    '<b>Name the feeling.</b> Write one word: funny, soft, savage, nostalgic, confident. This is your filter.',
    '<b>Collect while you scroll.</b> When a sound stops you in your feed, save it to your favourites. Do this daily and you’ll never start from zero.',
    '<b>Shortlist three.</b> From your saved sounds and the trending ones, pick three that match the feeling.',
    '<b>Test with your slides.</b> Preview the slideshow with each sound. The right one makes the slides feel <i>more</i> like themselves.',
    '<b>Check the length and timing.</b> Make sure the best moment of the sound doesn’t fight with your text. Adjust which part of the sound plays if the app allows.',
    '<b>Set the volume.</b> If you add a voiceover or original audio, balance it so the words are easy to understand.']) + '''
<div class="g2" style="gap:4mm;margin-top:2mm">
<div class="card"><span class="tag">Do</span>''' + ul(['Match the sound to the emotion of your last slide', 'Reuse signature sounds that fit your brand', 'Use trends early, while they still feel fresh', 'Keep a running list of saved sounds']) + '''</div>
<div class="card"><span class="tag">Don’t</span>''' + ul(['Pick a sound just because it’s trending', 'Use audio with lyrics that contradict your text', 'Use sounds you don’t have the rights to on a business account', 'Change sounds every post if your brand needs a signature']) + '''</div>
</div>
''' + box('Exercise · Sound library', '<p>This week, save ten sounds to your favourites and label them in your notes by feeling (funny, soft, confident…). Next time you post, you’ll choose in minutes instead of scrolling for an hour.</p>'),
     chapter=CH)

# ================================================================ 08 FIRST SECONDS
CH = '08 · First Seconds'
chapter_cover(8, 'The First Seconds:<br><em style="font-style:italic;font-weight:500">Capturing Attention</em>', 'The Hook Issue',
              [('THE SCROLL TEST', 'What people decide in a heartbeat'), ('SEVEN HOOK TYPES', 'With slideshow examples'),
               ('BEFORE &amp; AFTER', 'Turning weak openers into scroll-stoppers')], 'ch8', 'The First Seconds: Capturing Attention', hot=True, deco='diamond', badge='STOP THE|SCROLL')

page(head('The scroll test', 'You have one moment. <em>Use it.</em>',
          'People don’t decide to watch your post. They decide not to scroll past it. Those are very different jobs.') + f'''
<div class="g2" style="grid-template-columns:1fr 1.25fr;gap:7mm;align-items:start">
<div style="display:flex;gap:4mm;justify-content:center">
{phone('cute outfit ideas', 'cream', emo='👗', dots=5, on=0, label='<b>Weak</b> · vague')}
{phone('outfits for when<br>you want to look<br>rich but you have<br>£12 💅', 'baby', emo='🛍️', dots=5, on=0, label='<b>Strong</b> · specific')}
</div>
<div>
<p>On the For You feed, people are relaxed, half-distracted and one thumb movement away from leaving. In the first moment they ask one question: <i>is this for me?</i> Your first slide — or the first second of a video — has to answer “yes” immediately.</p>
<h3>A strong opener does three things</h3>
{ol(['<b>Names a person or situation</b> the viewer recognises (“girls who are always cold”, “when your mum says ‘we need to talk’”).',
     '<b>Creates curiosity</b> — a list to finish, a story to see end, a ranking to disagree with.',
     '<b>Looks good instantly:</b> a clear picture, readable text, nothing confusing.'])}
</div></div>
<div class="cols" style="margin-top:3mm">
<h3>Visual hooks matter too</h3>
<p>Before anyone reads, they see. Faces with real expressions, bold colours, a surprising object or a “wait, what?” image help the first slide stand out. For videos, start in the middle of the action — no slow intro, no “hey guys”.</p>
<h3>Write the hook last</h3>
<p>It sounds backwards, but once you know your best slide and your payoff, it’s much easier to write a first line that promises exactly that. A hook is a promise; you can only phrase it well when you know what you’re promising.</p>
</div>''', chapter=CH)

page(head('Hook types', 'Seven hooks <em>that stop thumbs</em>') + table(
    ['Hook type', 'Formula', 'Slideshow example'], [
        ['The callout', '“[people] who…”', '“for the girls who romanticise their 9–5”'],
        ['The POV', '“POV: you…”', '“POV: you said ‘one episode’ at 10pm”'],
        ['The list', '“[number] things/signs…”', '“7 signs you’re the group’s unpaid therapist”'],
        ['The confession', '“I’m not proud of this but…”', '“things I do that I swear are normal”'],
        ['The ranking', '“Ranking… from … to …”', '“ranking my exes’ texts from red flag to crime scene”'],
        ['The contrast', '“Expectation vs. reality”', '“my pinterest board vs. my actual room”'],
        ['The opinion', '“Unpopular opinion:”', '“unpopular opinion: sweatpants are formal wear”'],
    ], ['20%', '32%', '48%']) + '''
<h4>Before <b>&amp;</b> after</h4>''' + table(['Before', 'After'], [
    ['“My skincare routine”', '“my skincare routine vs. my skincare routine after 11pm”'],
    ['“Some study tips”', '“study tips for people whose attention span is a goldfish”'],
    ['“My room makeover”', '“turning my ‘storage room’ bedroom into a pinterest board for under £50”'],
    ['“Funny moments at work”', '“things you only understand if you’ve worked in retail at christmas”'],
], ['32%', '68%']) + box('Rules for every hook', '<div class="g2" style="gap:0 8mm">' + checklist(['Specific, not generic', 'Readable in about two seconds', 'Promises only what the post delivers']) + checklist(['Text away from edges and bottom', 'Picture supports the words', 'Written three ways, best one chosen']) + '</div>'),
     chapter=CH)

# ================================================================ 09 ANALYTICS
CH = '09 · Analytics'
chapter_cover(9, 'Understanding<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">TikTok Analytics</em>', 'The Numbers Issue',
              [('WHERE TO LOOK', 'The metrics that actually matter'), ('DIAGNOSE A POST', 'What the numbers are trying to tell you'),
               ('THE WEEKLY REVIEW', 'A 20-minute routine that makes you smarter')], 'ch9', 'Understanding TikTok Analytics', deco='heart', badge='NERD|ALERT')

page(head('Your numbers', 'Analytics are gossip <em>about your audience.</em>',
          'Not a report card. Not a judgement on your worth. Just very useful information — if you know how to read it.') + '''
<div class="cols">
<p>TikTok’s analytics live in your profile tools — look for “Analytics” or “TikTok Studio”; menu names change, so poke around. For each post you can usually see views, likes, comments, shares and saves, plus deeper information such as <b>traffic sources</b> (For You, your profile, following, search, sounds), <b>new followers from that post</b> and, depending on the post type, how long people watched. For your whole account you’ll find follower growth, audience details and the times your followers are most active.</p>
<p>Don’t try to track everything. Pick a few numbers that answer clear questions.</p>
</div>''' + table(['Metric', 'The question it answers'], [
    ['Views', 'How far did the post travel?'],
    ['Watch time / completion (where shown)', 'Did people stay until the end?'],
    ['Shares', 'Was it “send this to someone” content?'],
    ['Saves', 'Was it worth keeping?'],
    ['Comments', 'Did it start a conversation?'],
    ['New followers from the post', 'Did it make people want more of you?'],
    ['Traffic source', 'Is it reaching new people (For You, search) or mainly existing followers?'],
], ['38%', '62%']) + box('Compare yourself to yourself', '<p>Never measure your week three against someone else’s year three. Compare each post to <b>your own</b> typical results. That’s the only baseline that tells you whether something actually improved.</p>', 'dark'),
     chapter=CH)

page(head('Diagnosis', 'What your numbers <em>are trying to tell you</em>') + table(
    ['If you see…', 'It might mean…', 'Try this next'], [
        ['Low views overall', 'The first slide didn’t stop people, or the topic didn’t connect', 'Sharper, more specific hook; stronger first image (Ch. 08)'],
        ['Views but few swipes / short watch time', 'The opening promised something the post didn’t deliver fast enough', 'Cut slides; put the best one earlier; tighter story (Ch. 04)'],
        ['Lots of likes, few shares', 'Nice to look at, not “sendable”', 'Build around a role people can tag a friend for'],
        ['Many comments, modest reach', 'Strong for a small group, unclear for everyone else', 'Make the context obvious without prior knowledge'],
        ['Good views, few new followers', 'People liked the post, not the account', 'Clear niche, series, optimised profile (Ch. 10)'],
        ['Mostly “Following” traffic', 'The post is reaching fans, not new people', 'Broader situations, clearer hooks, searchable captions'],
    ], ['24%', '38%', '38%']) + '''
<h4>The 20-minute <b>weekly review</b></h4>
<div class="g2" style="gap:0 8mm">''' + ol(['Open analytics and list the week’s posts with views, shares, saves and new followers.',
                                          'Mark your best and your weakest post.',
                                          'For both, write <b>one reason</b> you think it happened.']) + ol(['Check traffic sources: For You, search or followers?',
                                                                                                    'Write <b>one rule</b> to test next week (“lists outperform POVs for me”).',
                                                                                                    'Plan one experiment for next week based on that rule.'], 3) + '</div>' +
     box('Patience, please', '<p>Give a post a couple of days before you judge it — some keep finding viewers after the first day. And look for patterns over several posts; one post on its own proves very little.</p>', 'cream'),
     chapter=CH)

# ================================================================ 10 VIEWS -> FOLLOWERS
CH = '10 · Views to Followers'
chapter_cover(10, 'Turning Views<br><em style="font-style:italic;font-weight:500">into Followers</em>', 'The Fan Club Issue',
              [('WHY VIEWS DON’T FOLLOW', 'The missing reason to stay'), ('PROFILE GLOW-UP', 'Name, bio, picture, pinned posts'),
               ('THE COMEBACK FACTOR', 'Series, replies &amp; community')], 'ch10', 'Turning Views into Followers', hot=True, deco='bow', badge='FAN|CLUB')

page(head('Why views don’t follow', 'A view is a date. <em>A follow is a relationship.</em>',
          'People follow when they expect more of something they enjoyed. Your job is to make that expectation obvious.') + '''
<div class="cols">
<p>It’s one of the most frustrating moments on TikTok: a post does well, the views roll in — and your follower count barely moves. That usually isn’t bad luck. It means viewers enjoyed <i>the post</i> but didn’t see a reason to commit to <i>the account</i>.</p>
<p>When someone likes a post, many tap through to your profile to decide. In a few seconds they look at your name, picture, bio, pinned posts and the grid. If it all says “more of this”, they follow. If it looks random, they leave — no matter how good that one post was.</p>
<h3>Five reasons people follow</h3>
''' + ol(['<b>They want more of the same feeling</b> — your niche is clear.',
          '<b>They don’t want to miss the next part</b> — you post series.',
          '<b>They feel part of something</b> — you reply, joke and build inside references.',
          '<b>They trust you</b> — your content is consistent and honest.',
          '<b>They like you as a person</b> — your personality shows, even in slideshows.']) + '''
</div>
''' + '<div class="g2" style="gap:4mm;margin-top:2mm"><div class="card"><span class="tag">Profile A · no follow</span><p class="small">Bio: “just vibes ✨”. Grid: a recipe, a dance, a sunset, one great slideshow about uni life, a selfie.</p><p class="small" style="margin:0"><b>Viewer thinks:</b> “cute post, but what is this account?”</p></div>'
'<div class="card"><span class="tag">Profile B · follow</span><p class="small">Bio: “relatable slideshows for overthinking uni girls 🎀 new part every sunday”. Grid: six slideshows, same vibe, a pinned series.</p><p class="small" style="margin:0"><b>Viewer thinks:</b> “oh, there’s more of this. following.”</p></div></div>' + box('The 3-post rule', '<p>Look at your profile as a stranger would. Do your three most recent posts (plus pinned ones) clearly show what your account is about? If not, the next three posts should do exactly that — before any experiments.</p>'),
     chapter=CH)

page(head('Profile glow-up', 'Make your profile <em>a landing page.</em>') + '''
<div class="g2" style="gap:4mm">
 <div class="card"><span class="n">01</span><h3>Name &amp; username</h3><p class="small">Easy to read, easy to remember, ideally hinting at your niche. Avoid long strings of numbers and underscores.</p></div>
 <div class="card"><span class="n">02</span><h3>Profile picture</h3><p class="small">Clear, bright, recognisable at a tiny size. Your face or a strong logo that matches your aesthetic kit.</p></div>
 <div class="card"><span class="n">03</span><h3>Bio</h3><p class="small">One line on what you post and for whom: “relatable slideshows for overthinking uni girls 🎀”. Add a reason to follow if it fits: “new series every sunday”.</p></div>
 <div class="card"><span class="n">04</span><h3>Pinned posts</h3><p class="small">Pin up to three posts that best represent your account — your strongest performers or the start of a series.</p></div>
</div>
<div class="cols" style="margin-top:4mm">
<h3>Build the comeback factor</h3>
<p><b>Series.</b> “Part 1, 2, 3”, “day 5 of…”, recurring titles. A series gives people a concrete reason to follow so they don’t miss what comes next. Mention it on the last slide: “part 2 tomorrow?”.</p>
<p><b>Replies.</b> Reply to comments — especially early ones. Turn great comments into new posts — TikTok lets you reply to a comment with a video. People love being seen, and it shows new viewers that this account has a real community.</p>
<p><b>Inside references.</b> Recurring jokes, a nickname for your audience, a catchphrase. Small rituals turn viewers into a club.</p>
<p><b>Consistency.</b> If the next post after your best one is completely different, the new followers you did get may quietly leave. Follow a hit with something related.</p>
</div>
''' + box('Profile checklist', '<div class="g2" style="gap:0 8mm">' + checklist(['Bio says what I post and for whom', 'Profile picture readable at tiny size', 'Three best posts pinned']) + checklist(['Last posts clearly match my niche', 'At least one ongoing series', 'Replying to comments within a day']) + '</div>', 'cream'),
     chapter=CH)

# ================================================================ 11 STRATEGY
CH = '11 · Content Strategy'
chapter_cover(11, 'Building a Consistent<br><em style="font-style:italic;font-weight:500;color:#ff2e8f">Content Strategy</em>', 'The Strategy Issue',
              [('CONTENT PILLARS', 'Three to four themes you can rotate forever'), ('THE 70/20/10 MIX', 'Protect what works, keep experimenting'),
               ('YOUR WEEKLY PLAN', 'A batching routine that saves your sanity')], 'ch11', 'Building a Consistent Content Strategy', deco='star', badge='PLAN|IT!')

page(head('Strategy', 'Consistency is <em>a system,</em> not a personality trait.') + '''
<div class="cols">
<p>The creators who grow are rarely the ones with the most talent or the best camera. They’re the ones who keep showing up long enough to learn what works. Consistency isn’t about posting every single day — it’s about a rhythm you can keep for months.</p>
<p><b>Choose your minimum, not your maximum.</b> Ask yourself: how many posts could I publish every week for the next three months, even in a busy or low-energy week? That’s your baseline. Anything more is a bonus.</p>
<h3>Content pillars</h3>
<p>Pillars are three or four recurring themes inside your niche. They make planning easy and keep your feed varied but recognisable.</p>
</div>''' + table(['Pillar', 'Example for a “relatable uni girl” account'], [
    ['Relatable', '“signs you’re in your final year”, POVs about deadlines'],
    ['Aesthetic / inspo', 'study desk set-ups, cosy library outfits'],
    ['Useful', 'study tips, budget meal ideas, apps that help'],
    ['Personal', 'photo dumps of your week, honest storytimes'],
], ['26%', '74%']) + '''
<h4>The <b>70 / 20 / 10</b> mix</h4>
<div style="display:flex;height:11mm;border-radius:3mm;overflow:hidden;font-family:Anton;font-size:9pt;letter-spacing:.08em;color:#fff;margin-bottom:2mm">
<div style="flex:70;background:#0e0b0c;display:flex;align-items:center;padding-left:4mm">70% · PROVEN FORMATS</div>
<div style="flex:20;background:#ff2e8f;display:flex;align-items:center;justify-content:center">20% · TWISTS</div>
<div style="flex:10;background:#f9d3e3;color:#0e0b0c;display:flex;align-items:center;justify-content:center">10%</div></div>
<p class="small">About 70% of your posts use formats that already work for you. About 20% are variations — a proven format with one thing changed. About 10% are real experiments. These numbers are a starting point, not a law: protect what works, evolve it, and leave room for surprises.</p>''' + box('Exercise · Your pillars', '<p>Write your three or four pillars and one post idea for each.</p><div class="g2" style="gap:0 8mm">' + lines(2) + lines(2) + '</div>', 'cream'),
     chapter=CH)

DAYS = [('Mon', 'Ideas', 'Write 8–10 ideas, score them, pick the best'), ('Tue', 'Shoot', 'Take photos for several posts in one go'),
        ('Wed', 'Create', 'Build slideshows, write text and captions'), ('Thu', 'Post', 'Post + reply to comments'),
        ('Fri', 'Post', 'Post + save new ideas from comments'), ('Sat', 'Post', 'Post or rest'), ('Sun', 'Review', '20-minute analytics review')]
page(head('Your week', 'A weekly plan <em>that won’t burn you out</em>') +
     '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:2.4mm;margin-bottom:5mm">' + ''.join(
         f'<div style="border-radius:3mm;background:{"#0e0b0c" if t == "Post" else "#fff"};color:{"#fff" if t == "Post" else "#2a1f23"};border:.7pt solid #e8d3cb;padding:3mm 2.5mm;height:44mm">'
         f'<div style="font-family:Anton;font-size:14pt;color:#ff2e8f">{d}</div><div style="font-family:Bodoni;font-weight:700;font-size:12pt;margin:1mm 0">{t}</div><div style="font-size:7.2pt;line-height:1.4">{x}</div></div>'
         for d, t, x in DAYS) + '</div>' + '''
<div class="cols">
<h3>Why batching works</h3>
<p>Thinking of ideas, shooting photos and editing slideshows need different kinds of energy. Doing a little of everything every day is exhausting. Batching groups the same kind of work together, so posting days are quick and calm — and a busy week doesn’t break your rhythm.</p>
<h3>Experiment like a scientist</h3>
<p>When you test something new — a format, a posting time, a hook type — <b>change one thing at a time</b>. If you change everything at once and the post does better, you won’t know why. Note each experiment and what you expected.</p>
<h3>Timing</h3>
<p>There’s no universal best time to post. Check when your followers are most active in your analytics and test around those times. Good timing can help a post start; it can’t save a weak one.</p>
</div>''' + box('Exercise · Plan next week', '<p>Fill in your own seven boxes: which days are for ideas, shooting, creating, posting and review? Choose a posting rhythm you could keep even in your busiest week.</p>' + lines(2)),
     chapter=CH)
