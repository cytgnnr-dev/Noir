from engine import *

# ================================================================ 09 POSTING STRATEGY
CH = '09 — Posting Strategy'
chapter_opener(9, 'Posting <em>Strategy</em>',
               'Consistency isn’t posting every day. It’s showing up in a way you can sustain.',
               ['A cadence you can keep', 'The 70 / 20 / 10 content mix', 'Experimenting properly', 'Timing, batching &amp; planning'],
               'ch9', 'Posting Strategy', 0)

MIX = '''<svg viewBox="0 0 520 70" width="100%" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="8" width="362" height="26" fill="#2a2a2f"/><rect x="366" y="8" width="102" height="26" fill="#1c1c20" stroke="#55555b" stroke-width="0.6"/><rect x="472" y="8" width="48" height="26" fill="none" stroke="#8d8d94" stroke-width="0.6" stroke-dasharray="3 2"/>
<g font-size="8" letter-spacing="1.8" fill="#f3f2ef"><text x="10" y="25">70% · PROVEN FORMATS</text><text x="374" y="25">20%</text><text x="478" y="25">10%</text></g>
<g font-size="7.4" fill="#a8888c"><text x="0" y="52">What your audience already responds to</text><text x="366" y="52">Variations</text><text x="520" y="52" text-anchor="end">Tests</text></g>
</svg>'''

page(section_head('Rhythm', 'A cadence <em>you can keep</em>') + '''
<div class="cols">
<p>The internet is full of advice to post several times a day. For some creators, that works. For most people with a job, studies or a life, it leads to the same pattern: an energetic first week, a tired second week and silence by the third.</p>
<p>Consistency matters because every post is a learning opportunity — for you and for the platform. But the most useful kind of consistency is the kind you can keep for months. A sustainable rhythm of three or four thoughtful videos a week beats a burst of daily posts followed by a disappearance.</p>
<p><b>Choose your minimum, not your maximum.</b> Ask yourself: what is the number of videos I could post every week for the next eight weeks, even in a bad week? That is your baseline. Anything beyond it is a bonus.</p>
</div>
<h4>The 70 / 20 / 10 content mix</h4>
<div style="margin:2mm 0 3mm">''' + MIX + '''</div>
<div class="cols">
<p>Once you have a few weeks of posts, divide your content deliberately. Around <b>70%</b> uses formats that have already worked for you. Around <b>20%</b> are variations — a proven format with one element changed. Around <b>10%</b> are genuine experiments: a new format, a different emotion, a style you have never tried.</p>
<p>These numbers are a starting point, not a law. The principle behind them is what matters: protect what works, evolve it steadily and keep a small space for surprises. Many accounts discover their best format in that 10%.</p>
<h3>Experiment like a scientist</h3>
<p>When you test something, <b>change one variable at a time</b>: the hook type, the length, the format, the time of posting. If you change everything at once and the video performs better, you won’t know why. Note each experiment in your tracking template, along with what you changed and what you expected to happen.</p>
</div>''' + callout('XEIRA note', '<p>A single video’s result is a weak signal. Draw conclusions from patterns across several videos — three similar experiments tell you far more than one lucky (or unlucky) post.</p>'),
     chapter=CH)

page(section_head('Planning', 'Timing, batching <em>&amp; planning</em>') + '''
<div class="cols">
<h3>When to post</h3>
<p>There is no universal best time. Your analytics show when your followers are most active — use that as your starting point and test around it. Remember that much of your reach comes from people who don’t follow you yet, and that a strong video can keep finding viewers for days. Good timing helps a video start; it cannot rescue a weak one.</p>
<h3>Batching</h3>
<p>Creating every video from scratch on the day you post is the fastest way to burn out. Batching separates the work into focused sessions: you think in one session, film in another, edit in a third. Each mode needs a different kind of energy — and switching between them is tiring.</p>
<h3>Captions and hashtags</h3>
<p>Write captions that add context or a second joke, and include words people might search for — TikTok is increasingly used as a search engine. Use a few relevant hashtags that describe the content and audience rather than long lists of generic ones.</p>
</div>
<h4>A sample weekly workflow</h4>''' + table(['Session', 'Focus', 'Output'], [
    ['Session 1 · Ideas', 'Moment mining, Recognition Bank, 5R scoring', '6–10 scored ideas, 3 hooks each for the best'],
    ['Session 2 · Filming', 'Film several videos in one go, change outfit/setting between them', '3–5 raw videos'],
    ['Session 3 · Editing', 'Cut dead air, add text, check hook and safe zone', 'Ready-to-post videos with captions'],
    ['Daily · 15 min', 'Post, reply to comments, note observations', 'Posted video, notes, ideas from comments'],
    ['Weekly · 30 min', 'Review analytics, update tracking template', 'Next week’s 70 / 20 / 10 plan'],
], widths=['24%', '44%', '32%']) + '''
<h4>Your content pipeline</h4>
<div style="display:flex;gap:2mm;margin-top:2mm">''' + ''.join(
    f'<div style="flex:1;border:.5pt solid #34343a;padding:2.5mm 2mm;text-align:center;font-size:6.6pt;letter-spacing:.2em;text-transform:uppercase;color:{c}">{t}</div>'
    for t, c in [('Idea', '#8d8d94'), ('Hook', '#a9a9af'), ('Filmed', '#b9b9bf'), ('Edited', '#cfcfd3'), ('Posted', '#e3e3e6'), ('Reviewed', '#f3f2ef')]) + '</div>',
     chapter=CH)

# ================================================================ 10 ANALYTICS
CH = '10 — Analyzing Your Performance'
chapter_opener(10, 'Analyzing Your <em>Performance</em>',
               'Your analytics aren’t a report card. They are a conversation with your audience.',
               ['The metrics that matter', 'Diagnosing a video', 'Reading the retention graph', 'Finding patterns'],
               'ch10', 'Analyzing Your Performance', 1)

page(section_head('Diagnosis', 'Symptoms, causes <em>&amp; fixes</em>',
                  'Numbers only become useful when they lead to a decision about your next video.') + '''
<div class="cols">
<p>TikTok’s analytics (found in your profile tools — menu names change over time, so look for “Analytics” or “TikTok Studio”) show far more than views. For each video you can usually see <b>total play time, average watch time, the share of viewers who watched the full video, traffic sources</b> such as the For You feed, your profile or search, as well as likes, comments, shares, saves and new followers.</p>
<p>The goal is not to stare at these numbers, but to use them as clues. The table below links common patterns to likely causes and concrete next steps.</p>
</div>''' + table(['Symptom', 'Likely cause', 'What to try next'], [
    ['Low views, viewers leave in the first seconds', 'The hook didn’t stop or didn’t match the audience', 'Rewrite the hook (Ch. 06), start mid-action, test a different hook type'],
    ['Good start, sharp drop in the middle', 'The build is slow or repetitive', 'Cut harder, escalate each beat, move the payoff earlier'],
    ['Good watch time, few shares', 'Enjoyable but not “sendable”', 'Build the video around a person viewers can tag (R4)'],
    ['Lots of comments, modest reach', 'Strong for a small group, unclear to everyone else', 'Make the context clear without prior knowledge'],
    ['Many views, few new followers', 'Viewers liked the video but not the account', 'Clarify your identity, start a series, pin your best videos'],
    ['Mostly “Following” traffic', 'The video is reaching existing fans, not new people', 'Lean on broader situations and clearer hooks'],
    ['Steady results, no breakout', 'Safe, predictable content', 'Use your 10% experiment slot more boldly'],
], widths=['29%', '33%', '38%']) + callout('Remember', '<p>Compare every video with <b>your own</b> typical results, not with other creators. Your median is the baseline that tells you whether something actually changed.</p>'),
     chapter=CH)

RET = '''<svg viewBox="0 0 520 170" width="100%" xmlns="http://www.w3.org/2000/svg">
<g stroke="#2f2f35" stroke-width="0.6"><line x1="30" y1="20" x2="30" y2="140"/><line x1="30" y1="140" x2="510" y2="140"/></g>
<path d="M30,22 C40,60 52,66 80,70 C160,80 200,84 240,88 C250,89 255,72 262,72 C270,72 274,90 290,92 C360,98 400,104 430,110 C450,114 456,128 470,132 L510,134" fill="none" stroke="#d9b2b7" stroke-width="1.3"/>
<g fill="none" stroke="#8d8d94" stroke-width="0.6" stroke-dasharray="2 2"><line x1="56" y1="20" x2="56" y2="140"/><line x1="262" y1="20" x2="262" y2="140"/><line x1="458" y1="20" x2="458" y2="140"/></g>
<g font-size="7.2" fill="#cfcfd3"><text x="62" y="32">A · Early drop</text><text x="268" y="32">B · Spike</text><text x="380" y="32">C · Late drop</text></g>
<g font-size="6.4" letter-spacing="1.6" fill="#76767d"><text x="30" y="156">START</text><text x="484" y="156">END</text><text x="0" y="24" transform="rotate(-90 8 80)" x="-40">VIEWERS</text></g>
</svg>'''

page(section_head('Patterns', 'Reading the <em>retention graph</em>') + f'''
<div style="border:.5pt solid #29292e;background:#0f0f11;padding:5mm 5mm 2mm;margin:1mm 0 4mm">{RET}
<div class="tiny" style="margin-top:1mm">Illustration of a typical curve shape — not real data.</div></div>
<div class="g3" style="margin-bottom:4mm">
 <div class="card"><span class="n">A</span><h3>Early drop</h3><p class="small">Every video loses viewers at the start; a very steep cliff means the first moment didn’t deliver what the viewer expected. Work on the hook.</p></div>
 <div class="card"><span class="n">B</span><h3>Spike</h3><p class="small">Viewers rewatched or skipped back to this moment. It is often your strongest detail — consider building a whole video around it.</p></div>
 <div class="card"><span class="n">C</span><h3>Late drop</h3><p class="small">People left before the end. The payoff came too late, or the video kept going after it. Tighten the ending.</p></div>
</div>
<div class="cols">
<h3>Finding patterns in four steps</h3>
{ol(['<b>Wait before judging.</b> Give a video a couple of days before drawing conclusions; some keep finding viewers well after posting.',
     '<b>Compare extremes.</b> Every two weeks, put your three strongest and three weakest videos side by side.',
     '<b>Score them with the 5R scorecard.</b> Which R is consistently stronger in your best videos? Which one is missing in the weakest?',
     '<b>Write one rule.</b> Turn the pattern into one sentence (“my inner-voice videos hold attention better than storytimes”) and test it in the next two weeks.'])}
<p>Be careful with small numbers. With only a handful of videos, differences can be coincidence. The tracking template in the Bonus Vault helps you collect enough data to see real patterns rather than noise.</p>
</div>''', chapter=CH)

# ================================================================ 11 MISTAKES
CH = '11 — Common Mistakes'
chapter_opener(11, 'Common <em>Mistakes</em>',
               'Most growth problems aren’t talent problems. They are habit problems — and habits can be changed.',
               ['Mistakes in the content', 'Mistakes in the process', 'Mistakes in mindset', 'The fix for each one'],
               'ch11', 'Common Mistakes', 0)

MIST = [
    ('Being generic', 'Videos about topics (“being tired”) instead of moments. Nothing to recognize, nothing to share.', 'Climb the Specificity Ladder to level 3 before filming.'),
    ('Slow openings', '“Hey guys, so today…” Viewers are gone before the idea arrives.', 'Open inside the situation. Cut everything before it.'),
    ('Chasing every trend', 'Trends without a connection to your identity bring views that don’t turn into an audience.', 'Only use a trend when you can give it your niche’s angle.'),
    ('Changing niche weekly', 'Viewers — and you — never learn what the account is about.', 'Commit to one identity statement for at least a month.'),
    ('Judging too early', 'Deleting or giving up on a format after one quiet video.', 'Evaluate formats after several attempts, not single posts.'),
    ('Copying instead of adapting', 'Re-filming someone else’s idea word for word. It feels hollow and rarely works as well.', 'Keep the format, replace the moment with one from your audience’s life.'),
    ('Ignoring comments', 'Comments are free research, and replies build community.', 'Reply to early comments and save the best ones as ideas.'),
    ('Too much text', 'Paragraphs on screen that nobody can read in time.', 'One short line per beat. Put extra context in the caption.'),
    ('No hook test', 'Posting the first hook you thought of.', 'Write three hooks of different types and pick one.'),
    ('Burning out', 'Posting too much, too fast, then disappearing for weeks.', 'Set a minimum cadence and batch your work.'),
    ('Comparing with big accounts', 'Measuring your week three against someone else’s year three.', 'Compare only with your own median results.'),
    ('Bait and misleading hooks', 'Promising a twist that never comes or begging for likes.', 'Make honest promises and deliver them quickly.'),
]


def mistake_cards(items, start):
    out = '<div class="g2" style="gap:4mm">'
    for k, (t, prob, fix) in enumerate(items, start=start):
        out += (f'<div class="card"><div style="display:flex;gap:4mm;align-items:baseline"><span class="serif" style="font-size:20pt;color:#8d8d94;line-height:1">{k:02d}</span>'
                f'<h3 style="margin:0">{t}</h3></div><p class="small" style="margin:2mm 0 2mm">{prob}</p>'
                f'<p class="small" style="margin:0;color:#f3f2ef"><span style="font-size:6pt;letter-spacing:.3em;color:#b9b9bf">FIX&nbsp;&nbsp;</span>{fix}</p></div>')
    return out + '</div>'


page(section_head('Content &amp; process', 'Twelve mistakes <em>that slow growth</em>',
                  'None of them are fatal. All of them are common. Recognize yours, fix one at a time.') + mistake_cards(MIST[:6], 1),
     chapter=CH)
page(section_head('Process &amp; mindset', 'Twelve mistakes <em>(continued)</em>') + mistake_cards(MIST[6:], 7) + '''
<div class="pull" style="margin-top:7mm">The goal isn’t to never make mistakes. It’s to stop making the same one for months without noticing.<small>XEIRA</small></div>''',
     chapter=CH)

# ================================================================ 12 30-DAY CHALLENGE
CH = '12 — The 30-Day XEIRA Challenge'
chapter_opener(12, 'The 30-Day <em>XEIRA Challenge</em>',
               'Thirty days. One task at a time. A system by the end.',
               ['How the challenge works', 'Week 1 · Foundation', 'Week 2 · Hooks &amp; retention', 'Week 3 · Reaction &amp; community', 'Week 4 · Repetition &amp; scale', 'Day 29–30 · Review &amp; plan'],
               'ch12', 'The 30-Day XEIRA Challenge', 1)

page(section_head('The rules', 'How the <em>challenge</em> works',
                  'Each day has one focused task. Most days include posting a video; some are for preparation and review.') + '''
<div class="g2" style="gap:4mm;margin-bottom:4mm">
 <div class="card"><span class="n">i.</span><h3>Do the task, not more</h3><p class="small">Each day builds one skill. Doing the task well matters more than doing extra.</p></div>
 <div class="card"><span class="n">ii.</span><h3>Post on the marked days</h3><p class="small">Days marked <b>Post</b> include a video. If life gets in the way, move a post — don’t skip the learning task.</p></div>
 <div class="card"><span class="n">iii.</span><h3>Track everything</h3><p class="small">Log every video in the tracking template. Day 29 only works if you have data.</p></div>
 <div class="card"><span class="n">iv.</span><h3>Judge the month, not the day</h3><p class="small">Single videos will disappoint you. The point is the skills and the system you have at the end.</p></div>
</div>
<div class="cols">
<p>The challenge follows the 5R Method. <b>Week 1</b> builds your foundation: identity, moments and your Recognition Bank. <b>Week 2</b> sharpens hooks and structure. <b>Week 3</b> focuses on reactions and community. <b>Week 4</b> turns what you’ve learned into repeatable formats and a plan for the next month.</p>
<p>Use the 30-day posting calendar in the Bonus Vault alongside this plan: write the idea and hook for each day in advance, then tick off each post as it goes live.</p>
<p>If you already have an established account, don’t restart anything. Run the challenge on top of what you do, and treat each task as a lens for looking at your content differently.</p>
</div>''' + callout('Before day 1', '<p>Prepare three things: a notes document for your Recognition Bank, a copy of the tracking template and an hour in your calendar for each weekly review (days 7, 14, 21 and 29).</p>'),
     chapter=CH)


def week_table(weeks):
    out = ''
    for title, days in weeks:
        out += f'<h4 style="margin-top:3mm">{title}</h4>'
        rows = ''.join(
            f'<tr><td class="serif" style="width:11mm">{d:02d}</td><td>{task}</td>'
            f'<td style="width:14mm;text-align:right;font-size:6pt;letter-spacing:.25em;color:{"#f3f2ef" if post else "#a8888c"}">{"POST" if post else "PREP"}</td></tr>'
            for d, task, post in days)
        out += f'<table class="t" style="margin:0 0 1mm"><tbody>{rows}</tbody></table>'
    return out


W1 = ('Week 1 · Foundation', [
    (1, '<b>Identity.</b> Write your identity statement (Ch. 03). Score your last ten videos — or ten ideas — with the 5R scorecard.', False),
    (2, '<b>Moment mining.</b> Collect 15 moments from your week. Post a “When you…” video using the most specific one.', True),
    (3, '<b>Recognition Bank.</b> Read 100 comments in your niche and save 20 exact phrases. Use one as the hook for today’s video.', True),
    (4, '<b>Style signature.</b> Choose one visual and one verbal constant. Post a video that uses both.', True),
    (5, '<b>POV.</b> Post a POV video. Before filming, write down what the first frame shows.', True),
    (6, '<b>Batch day.</b> Script five ideas, film three of them in one session.', False),
    (7, '<b>Review.</b> Log the week. Which video had the best average watch time? Write three observations. Post one batched video.', True),
])
W2 = ('Week 2 · Hooks &amp; retention', [
    (8, '<b>Three hooks.</b> Write three hooks of different types for one idea. Post the strongest.', True),
    (9, '<b>Dead air.</b> Edit today’s video twice: once normally, then cut it again by a quarter. Post the tighter version.', True),
    (10, '<b>Mid-action start.</b> Post a video whose first frame is already the middle of the situation.', True),
    (11, '<b>On-screen text.</b> Post a video that works completely on mute. Watch it muted before posting.', True),
    (12, '<b>The turn.</b> Post a video with a clear twist or change of perspective near the end.', True),
    (13, '<b>The loop.</b> Post a video whose last frame flows back into the first.', True),
    (14, '<b>Review.</b> Study the retention graphs of week 2. Where do viewers leave? Write one rule for your hooks.', False),
])
W3 = ('Week 3 · Reaction &amp; community', [
    (15, '<b>Comment trigger.</b> Post a “which one are you?” video with two or three clear types.', True),
    (16, '<b>Video reply.</b> Answer one real comment with a new video.', True),
    (17, '<b>Send-to video.</b> Build a video around a role people can tag: the planner, the late one, the overthinker.', True),
    (18, '<b>Save-worthy.</b> Post a “things that…” list video your audience would want to keep.', True),
    (19, '<b>Stitch or duet.</b> Respond to a relatable video in your niche with your own angle.', True),
    (20, '<b>Batch day.</b> Turn five comments into five ideas. Film three.', False),
    (21, '<b>Review.</b> Which video got the most shares relative to its views? What made it sendable? Post one batched video.', True),
])
W4 = ('Week 4 · Repetition &amp; scale', [
    (22, '<b>Your formula.</b> Identify the best format of the month and write it as a sentence with blanks. Post a new version of it.', True),
    (23, '<b>Variation · situation.</b> Same format, completely new moment.', True),
    (24, '<b>Variation · perspective.</b> Same moment, told from the other person’s side.', True),
    (25, '<b>Series, part 1.</b> Start a named series based on your formula.', True),
    (26, '<b>Series, part 2.</b> Continue it — reference part 1 in the hook or caption.', True),
    (27, '<b>Escalation.</b> Take a previous idea and push it one level further.', True),
    (28, '<b>Experiment.</b> Use your 10% slot: a format or emotion you have never tried.', True),
    (29, '<b>The big review.</b> Complete your tracking template. Compare top three and bottom three videos with the 5R scorecard. Write your three rules.', False),
    (30, '<b>Plan the next 30 days.</b> Fill a new calendar with the 70 / 20 / 10 mix — then post the first video of your next month.', True),
])

page(section_head('Days 01–14', 'Foundation, <em>hooks &amp; retention</em>') + week_table([W1, W2]), chapter=CH)
page(section_head('Days 15–30', 'Reaction, <em>repetition &amp; scale</em>') + week_table([W3, W4]), chapter=CH)
