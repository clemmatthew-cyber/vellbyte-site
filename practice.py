"""No-script practice pages for the public Android listing."""
from html import escape
from urllib.parse import quote, urlencode

BASE = '/apps/the-advantage/'
STRATEGY = BASE + 'basic-strategy-quiz/'
COUNT = BASE + 'hi-lo-practice/'
RULES = 'Six decks. Dealer stands on soft 17. Double after splitting and late surrender are allowed. Use basic strategy without count adjustments.'
HANDS = [
    ('10 2', '3', 'Hard 12', 'Hit', 'Only a ten-value card busts this hand. Against a 3, taking another card is the basic strategy choice.'),
    ('10 2', '4', 'Hard 12', 'Stand', 'One change flips the answer. The dealer is more likely to bust starting with a 4 than with a 3. Stand on hard 12 against 4, 5 or 6.'),
    ('A 7', '9', 'Soft 18', 'Hit', 'The ace can count as 1 or 11, so one more card cannot bust this hand. A dealer 9 is strong enough to make improving worth a try.'),
    ('9 9', '7', 'A pair of nines', 'Stand', 'Keeping 18 beats a dealer 17. Split nines against 2 through 6, 8 or 9, but keep them together against 7, 10 or ace.'),
    ('8 8', '10', 'A pair of eights', 'Split', 'Check the pair before treating this as hard 16. With these rules, starting two hands with an 8 is the better of the available choices.'),
    ('10 6', '10', 'Hard 16', 'Surrender', 'This time the cards do not form a pair. With late surrender available on your first decision, give up half the stake. If surrender is unavailable, hit.'),
]
ROWS = [
    ('2 5 9 K 4', 'Start at zero', '+2', 'Add one for each of the 2, 5 and 4. The 9 adds nothing. Subtract one for the king.'),
    ('A 6 Q 8 10', 'Start at zero', '−2', 'The ace, queen and 10 each subtract one. The 6 adds one and the 8 is neutral.'),
    ('3 J 5 A 7', 'Start at +3', '+3', 'The 3 and 5 cancel the jack and ace. The 7 has no value in Hi-Lo, so the original count stays in place.'),
    ('4 2 10 6 8 3', 'Start at −1', '+2', 'The four low cards add four. The 10 subtracts one. The 8 is neutral. Add the net change of three to your starting count.'),
]

def store_link(play, placement):
    ref = urlencode(dict(utm_source='vellbyte', utm_medium='referral', utm_campaign='practice', utm_content=placement))
    return play + '&referrer=' + quote(ref, safe='')

def cards(ranks):
    return '<span class="vb-cards">' + ''.join(f'<b>{rank}</b>' for rank in ranks.split()) + '</span>'

def drill(number, prompt, shown, answer, why):
    return f'''<article class="vb-drill"><h2><span>{number:02}</span>{prompt}</h2>{shown}
    <details><summary>Check your answer</summary><p><strong>{answer}.</strong> {why}</p></details></article>'''

def library():
    return f'''<section class="shell vb-library"><div class="eyebrow">FREE WEB PRACTICE · 21+</div>
    <h2>Try a quick drill.</h2><div class="vb-links">
    <a href="{STRATEGY}"><strong>Blackjack basic strategy quiz ↗</strong>Six hands, from hard 12 to a pair of eights. Reveal the reason behind each play.</a>
    <a href="{COUNT}"><strong>Hi-Lo card counting practice ↗</strong>Try four short runs of cards and a true count exercise. Start at your own pace.</a>
    </div></section>'''

def lessons(play, button):
    for path, title, description, intro, exercise, next_path, next_title, tag in [
        (STRATEGY, 'Blackjack basic strategy quiz', 'Test six blackjack hands. Try hard 12, soft 18 and pairs, then reveal each answer and its explanation. Free practice for adults 21+.',
         'Would you play 12 the same way against a 3 and a 4? Choose hit, stand, double, split or surrender before opening each answer.',
         '<p class="vb-note">' + RULES + '</p>' + ''.join(
            drill(i, f'{kind} against {up}', f'<div class="vb-hand"><div>Your cards{cards(hand)}</div><div>Dealer shows{cards(up)}</div></div>', answer, why)
            for i, (hand, up, kind, answer, why) in enumerate(HANDS, 1)),
         COUNT, 'Try the Hi-Lo drills', 'strategy'),
        (COUNT, 'Hi-Lo card counting practice', 'Learn the Hi-Lo card values, check four running counts and convert a running count into a true count. Free blackjack practice for adults 21+.',
         'Start with the number above each row. Read the cards from left to right, keeping one running total. Say your answer before revealing it.',
         '<p class="vb-note"><strong>Hi-Lo values</strong><br>2 through 6 add one. 7, 8 and 9 count as zero. A 10, jack, queen, king or ace subtracts one. A full deck balances to zero.</p>' +
         ''.join(drill(i, prompt, cards(row), answer, why) for i, (row, prompt, answer, why) in enumerate(ROWS, 1)) +
         drill(5, 'From running count to true count', '<p>The running count is +6. Three decks remain. What is the true count?</p>', '+2', 'Divide the running count by the estimated decks remaining. Here, +6 divided by 3 gives +2 per deck.'),
         STRATEGY, 'Try six strategy hands', 'count')
    ]:
        body = f'''<article class="shell vb-lesson"><a class="text-link" href="{BASE}">← Advantage: Blackjack Trainer</a>
        <div class="eyebrow">PRACTICE ONLY · 21+ · NO CASH OR PRIZES</div>
        <h1>{escape(title)}</h1><p class="lead">{intro}</p>{exercise}
        <aside class="vb-next"><h2>Try a fresh hand every day.</h2>
        <p>In Advantage: Blackjack Trainer, the coach explains each decision. Try the Daily Shoe with a friend and compare your spoiler-free results. You can also practice offline in free Pro mode.</p>
        <div class="actions">{button(store_link(play,tag),'Get the free Android app')}{button(next_path,next_title,True)}</div>
        <p class="vb-note">For adults 21+ of legal gambling age. Optional practice-chip purchases. No real-money play or prizes. Practice does not predict real-world results.</p></aside></article>'''
        yield path.lstrip('/')+'index.html', (title,description,body,path)
