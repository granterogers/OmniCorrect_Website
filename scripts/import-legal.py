"""Import the legal drafts from the commercialisation repo into src/content/legal/en/.

    python3 scripts/import-legal.py [path to the OmniCorrect_Commercialisation checkout] [--publish 2026-12-20]

--publish DATE: make the pages final for production: "Last updated" becomes DATE (written out, e.g. 20 December
2026), the "Draft, not legal advice" box goes, and `draft: true` becomes false. It applies to the four imported pages
and to cookies.md and third-party.md. The production deploy refuses to run until every legal page is final.

Default path: ../omnicorrect_commercialisation. Rewrites privacy.md, eula.md, terms.md and refunds.md (cookies.md
and third-party.md are written by hand). Run it again whenever research/legal/ changes (tracker B6), then read the
diff: the corrections below were written against the 13 Dec drafts, and any that no longer apply are listed so they
can be checked by hand.

- [FILL IN] and [CONFIRM WITH APP] markers stay, highlighted on the page.
- [SOLICITOR CHECK] markers are dropped: there is no paid solicitor (DECISIONS 14 Dec 2026, B6).
- Corrections made here, to match the app as built or the live web, are listed below; anything that no longer
  applies is reported when the script runs.
"""
import os
import re
import sys

import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_args = sys.argv[1:]
PUBLISH = None
if '--publish' in _args:
    _i = _args.index('--publish')
    _d = datetime.date.fromisoformat(_args[_i + 1])
    PUBLISH = f'{_d.day} {_d.strftime("%B %Y")}'
    del _args[_i:_i + 2]
REPO = _args[0] if _args else os.path.join(os.path.dirname(ROOT), 'omnicorrect_commercialisation')
SRC = os.path.join(REPO, 'research', 'legal')
DST = os.path.join(ROOT, 'src', 'content', 'legal', 'en')

MARK = re.compile(r'\[(FILL IN|CONFIRM WITH APP|UPDATED TO MATCH APP)((?::[^\]]*)?)\]')
SOLICITOR = re.compile(r' ?\[SOLICITOR CHECK(?::[^\]]*)?\]')
# The public address (tracker B11) lives in src/config/site.ts, publisher.address; it fills the drafts' address marker.
_site = open(os.path.join(ROOT, 'src', 'config', 'site.ts'), encoding='utf-8').read()
ADDRESS = re.search(r"^\s*address: '([^']*)'", _site, re.M).group(1)
LEGAL_NAME = re.search(r"^\s*legalName: '([^']*)'", _site, re.M).group(1)
ADDRESS_MARK = re.compile(r'\[FILL IN: [^\]]*address[^\]]*\]')
skipped = []


def marks(s):
    return MARK.sub(lambda m: f'<mark class="legal-mark" data-kind="{m.group(1).lower().replace(" ", "-")}">'
                              f'[{m.group(1)}{m.group(2)}]</mark>', s)


def convert(src, dst, title, desc, order, fixes=()):
    s = open(os.path.join(SRC, src), encoding='utf-8').read()
    for a, b in fixes:
        if a in s:
            s = s.replace(a, b)
        else:
            skipped.append((src, a))
    s = s.replace(*paddle_cookies)
    if src == 'privacy-policy.md':
        s = drop_ico(s)
    if ADDRESS:
        s = ADDRESS_MARK.sub(ADDRESS, s)
        s = s.replace('fill in the address and ', 'fill in the ').replace('fill in the address, ', '')
    # Contact lines (name, address, email) are separate lines in the drafts; keep them on separate lines on the page.
    held = [r'Address: .*', r'[\w.+-]+@[\w.-]+', re.escape(LEGAL_NAME)] + ([re.escape(ADDRESS)] if ADDRESS else [])
    s = re.sub(r'^(' + '|'.join(held) + r')\n(?=\S)', lambda m: m.group(1) + '\\\n', s, flags=re.M)
    # The box at the top links to the commercialisation repo's README, which isn't public.
    s = re.sub(r' and \[README\]\(README\.md[^)]*\)', '', s)
    # Editor-only blocks ("Optional block: ... Delete otherwise.") are for the drafts, not the site.
    s = re.sub(r'\n> \*\*Optional block:[^\n]*\n(>[^\n]*\n)*', '\n', s)
    # The draft box names the marker kinds; drop [SOLICITOR CHECK] from that list, then every marker of that kind.
    s = s.replace('[SOLICITOR CHECK], ', '').replace('[SOLICITOR CHECK] or ', '')
    s = SOLICITOR.sub('', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    body = re.sub(r'^# .*\n+', '', s, count=1)
    # Links between the drafts point at their .md files: point them at the site's pages.
    pages = {'privacy-policy.md': '/legal/privacy', 'eula.md': '/legal/eula',
             'terms-of-sale.md': '/legal/terms', 'refund-policy.md': '/legal/refunds'}
    for md, page in pages.items():
        body = body.replace(f']({md}', f']({page}')
    head = f'---\ntitle: "{title}"\ndescription: "{desc}"\norder: {order}\ndraft: true\n---\n\n'
    note = (f'<!-- Imported by scripts/import-legal.py from the commercialisation repo research/legal/{src}. '
            'Do not edit here: change the draft there (tracker B6) and import again. -->\n\n')
    with open(os.path.join(DST, dst), 'w', encoding='utf-8', newline='\n') as f:
        f.write(head + note + marks(body))
    if PUBLISH:
        publish(dst)


def publish(dst):
    """Final for production: real date, no draft box, draft: false."""
    p = os.path.join(DST, dst)
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'^\*\*Last updated:\*\* .*$', f'**Last updated:** {PUBLISH}', s, flags=re.M)
    if '**Last updated:**' not in s:  # the hand-written pages: put the date after the source comment
        s = re.sub(r'^(<!--[^\n]*-->\n\n)', rf'\1**Last updated:** {PUBLISH}\n\n', s, count=1, flags=re.M)
    s = re.sub(r'^> \*\*Draft[^\n]*\n(>[^\n]*\n)*\n?', '', s, flags=re.M)
    s = re.sub(r'^draft: true$', 'draft: false', s, count=1, flags=re.M)
    s = re.sub(r'(description: "[^"]*?) Draft\."', r'\1"', s, count=1)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)


# Every draft: the Paddle cookie-policy page no longer exists (404 on 14 Dec 2026); its privacy policy covers cookies.
paddle_cookies = ("[Paddle's cookie policy](https://www.paddle.com/legal/cookie-policy)",
                  "[Paddle's privacy policy](https://www.paddle.com/legal/privacy), which covers its cookies")

# ICO number: not shown until the fee is paid (DECISIONS 16 Dec 2026, tracker B8a). The draft's sentence would claim a
# registration that doesn't exist yet, so it goes, and a comment in the page source says what to add back.
ICO_SENTENCE = re.compile(r" We are registered with the UK Information Commissioner's Office \(ICO\), registration number "
                          r"\[FILL IN:[^\]]*\]\.")
ICO_COMMENT = (" <!-- ICO number (tracker B8a): once the fee is paid, add back: We are registered with the UK Information "
               "Commissioner's Office (ICO), registration number Z0000000. Or delete ICO_SENTENCE in "
               "scripts/import-legal.py and put the number in the draft. -->")


def drop_ico(s):
    if not ICO_SENTENCE.search(s):
        skipped.append(('privacy-policy.md', 'the ICO registration sentence'))
        return s
    s = ICO_SENTENCE.sub(ICO_COMMENT, s)
    return s.replace('fill in the ICO number, ', '').replace('fill in the address and ICO number, ', '')


eula_fixes = [
    # The updates item was confirmed in the app repo and reworded in the draft (14 Dec 2026), but the draft's box still
    # asks for it to be cleared.
    ("fill in the address, clear the one [CONFIRM WITH APP] item, set the date", "fill in the address, set the date"),
]

convert('privacy-policy.md', 'privacy.md', 'Privacy policy',
        'How Grant Rogers, trading as {product}, handles personal data on this website and in the app. Draft.', 1)
convert('eula.md', 'eula.md', 'Licence agreement (EULA)',
        'The licence agreement for using {product} on your Windows PCs. Draft.', 2, eula_fixes)
convert('terms-of-sale.md', 'terms.md', 'Terms of sale',
        'The terms that apply when you buy {product} Pro through Paddle, our reseller: payment, renewal and '
        'cancelling. Draft.', 3)
convert('refund-policy.md', 'refunds.md', 'Refund policy',
        'How to get a refund for {product} Pro: {refundDays} days on your first payment, {renewalRefundDays} days '
        'on yearly renewals. Draft.', 4)

if PUBLISH:
    for hand in ('cookies.md', 'third-party.md'):   # written by hand, not imported
        publish(hand)
    print(f'Published: legal pages dated {PUBLISH}, draft boxes removed, draft: false.')

for src, text in skipped:
    print(f'Not applied to {src} (the draft has changed; check by hand): {text[:100]}...')
print('Imported 4 legal pages into src/content/legal/en/.')
