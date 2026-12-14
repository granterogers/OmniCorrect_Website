"""Import the legal drafts from the commercialisation repo into src/content/legal/en/.

    python3 scripts/import-legal.py [path to the OmniCorrect_Commercialisation checkout]

Default path: ../omnicorrect_commercialisation. Rewrites privacy.md, eula.md, terms.md and refunds.md (cookies.md
and third-party.md are written by hand). Run it again whenever research/legal/ changes (tracker B6), then read the
diff: the corrections below were written against the 13 Dec drafts, and any that no longer apply are listed so they
can be checked by hand.

- [FILL IN] and [CONFIRM WITH APP] markers stay, highlighted on the page.
- [SOLICITOR CHECK] markers are dropped: there is no paid solicitor (DECISIONS 14 Dec 2026, B6).
- [UPDATED TO MATCH APP: ...] marks a place where the draft was corrected to match the app as built.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), 'omnicorrect_commercialisation')
SRC = os.path.join(REPO, 'research', 'legal')
DST = os.path.join(ROOT, 'src', 'content', 'legal', 'en')

MARK = re.compile(r'\[(FILL IN|CONFIRM WITH APP|UPDATED TO MATCH APP)((?::[^\]]*)?)\]')
SOLICITOR = re.compile(r' ?\[SOLICITOR CHECK(?::[^\]]*)?\]')
U = '[UPDATED TO MATCH APP: '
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


# Every draft: the Paddle cookie-policy page no longer exists.
paddle_cookies = ("see [Paddle's cookie policy](https://www.paddle.com/legal/cookie-policy).",
                  "see [Paddle's privacy policy](https://www.paddle.com/legal/privacy), which covers its cookies. "
                  + U + "the draft linked to paddle.com/legal/cookie-policy, which no longer exists (14 Dec 2026)]")

privacy_fixes = [
    ("(support emails, and crash reports if you switch them on)",
     "(support emails, and problem reports you choose to send) " + U
     + "the app has no crash reports or usage statistics (app decision D278, 14 Dec 2026)]"),
    ("Email: privacy@omnicorrect.com [FILL IN: set up this alias in Zoho, or use support@]",
     "Email: privacy@omnicorrect.com"),
    ("| **Device name you choose** [CONFIRM WITH APP: only if the Account page shows device names] |",
     "| **Device name you choose** " + U + "the Account page lists the PCs on a licence by name (app D272)] |"),
    ("""| **Crash reports** | Only if you switch them on | To find and fix bugs. Reports contain technical details (error, versions, hardware) and **no typed text, window titles or field contents** | Consent (you can withdraw it in Settings) |
| **Anonymous usage counts** (for example, how many corrections were accepted or undone; never the text) | Only if you switch them on | To improve accuracy | Consent |
| **"Report a wrong correction"** (the original and corrected word only) | Only when you press the button and confirm, and only if usage counts are on | To improve accuracy | Consent |""",
     """| **Problem reports** ("Report a problem" in the app): what you write, an optional screenshot, the app version, the program in front and the last 90 seconds of app events, **never typed text** | Only when you press Send, after seeing what will be sent | To answer you and fix the problem | Consent; legitimate interests (support) |"""),
    ("[CONFIRM WITH APP: C9 produces the full list of network destinations. Check this table against it before publishing.]",
     U + "checked against the app's list of network destinations (docs/network.md, D278). The app sends no crash "
     "reports and no usage statistics; there is no crash-reporting service. The licence server stores no IP "
     "addresses (D269).]"),
    ("| Resend | Sends licence-key emails | Email address, licence key |",
     "| Resend | Sends licence-key emails, and forwards problem reports to our support mailbox | Email address, licence key; problem reports |"),
    ("| [FILL IN: crash-report provider, e.g. Sentry, if used] | Stores opt-in crash reports | Technical crash details | [FILL IN] |\n", ""),
    ("| Crash reports | 90 days |",
     "| Problem reports | Kept as support emails (below); the licence server keeps no copy |"),
    ("- **withdraw consent** at any time (for crash reports, usage counts and correction reports: switch them off in Settings), and",
     "- **withdraw consent** at any time, where we rely on it, and"),
]

convert('privacy-policy.md', 'privacy.md', 'Privacy policy',
        'How Grant Rogers, trading as {product}, handles personal data on this website and in the app. Draft.',
        1, privacy_fixes)
convert('eula.md', 'eula.md', 'Licence agreement (EULA)',
        'The licence agreement for using {product} on your Windows PCs. Draft.', 2)
convert('terms-of-sale.md', 'terms.md', 'Terms of sale',
        'The terms that apply when you buy {product} Pro through Paddle, our reseller: payment, renewal and '
        'cancelling. Draft.', 3)
convert('refund-policy.md', 'refunds.md', 'Refund policy',
        'How to get a refund for {product} Pro: {refundDays} days on your first payment, {renewalRefundDays} days '
        'on yearly renewals. Draft.', 4)

for src, text in skipped:
    print(f'Not applied to {src} (the draft has changed; check by hand): {text[:100]}...')
print('Imported 4 legal pages into src/content/legal/en/.')
