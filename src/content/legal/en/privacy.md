---
title: "Privacy policy"
description: "How Grant Rogers, trading as {product}, handles personal data on this website and in the app. Draft awaiting legal review."
order: 1
draft: true
---

<!-- Imported from the commercialisation repo research/legal/privacy-policy.md (tracker B5, drafts of 13 Dec 2026). Not reviewed by a solicitor yet (B6). Markers stay visible until they are resolved. -->

> **Draft for review, not legal advice.** Lines marked <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK]</mark>, <mark class="legal-mark" data-kind="fill-in">[FILL IN]</mark> or <mark class="legal-mark" data-kind="confirm-with-app">[CONFIRM WITH APP]</mark> must be resolved before publishing. Remove this box and all markers on the live page.

**Last updated:** <mark class="legal-mark" data-kind="fill-in">[FILL IN: date of publication]</mark>

## The short version

- **What you type stays on your PC.** OmniCorrect reads your typing and the text near your cursor so it can correct it, but it does this with an AI model that runs on your own computer. Your text is never sent to us or to anyone else.
- **We hold very little about you:** your email and licence details if you buy, a scrambled ID for each PC you activate, and anything you choose to send us (support emails, and problem reports you choose to send) <mark class="legal-mark" data-kind="updated-to-match-app">[UPDATED TO MATCH APP: the app has no crash reports or usage statistics (app decision D278, 14 Dec 2026)]</mark>.
- **Paddle handles payments** as the seller of record and is responsible for your payment data.
- You can ask us to see, correct or delete your data at any time: privacy@omnicorrect.com.

## 1. Who we are

OmniCorrect is run by **Grant Rogers, trading as OmniCorrect**, a sole trader in the United Kingdom. <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: is a trading-name statement like this enough to identify the controller?]</mark>

Address: <mark class="legal-mark" data-kind="fill-in">[FILL IN: public service address chosen in tracker B8a]</mark>
Email: privacy@omnicorrect.com

For the personal data described here, we are the **controller**: we decide why and how it is used. We are registered with the UK Information Commissioner's Office (ICO), registration number <mark class="legal-mark" data-kind="fill-in">[FILL IN: after paying the fee, B8a]</mark>.

## 2. What the app does with your typing

OmniCorrect works in every Windows app. To do that, it:

- watches the keys you press, using a standard Windows keyboard hook, and
- reads the text near your cursor in the field you're typing in,

so it can fix typos and suggest the next word.

**This happens entirely on your PC.** The AI model (Google's Gemma 4, running in llama.cpp) is downloaded to your computer and runs there. Your typing is processed in memory and is **not stored, logged or sent anywhere**, except for:

- your **personal dictionary** and **learned phrases**, which are saved only on your PC so the app can learn your words. You can view and delete them in Settings, and you're offered the choice to delete them when you uninstall.

OmniCorrect **ignores password fields**. <mark class="legal-mark" data-kind="confirm-with-app">[CONFIRM WITH APP: C9 must confirm the app skips fields that Windows marks as passwords.]</mark>

You can pause OmniCorrect at any time from the tray icon, or turn it off for a particular app.

Because your text never leaves your PC, **we never see it, and we can't recover or delete it for you**: it's under your control.

## 3. Personal data we do collect

| What | When | Why (purpose) | Legal basis |
| --- | --- | --- | --- |
| **Email address, licence key, plan, renewal date, Paddle customer and subscription IDs** | When you buy Pro | To issue your licence, email you your key, and keep your licence in step with your subscription | Contract (to provide what you bought) |
| **Hashed device ID** (a one-way scrambled code made from your PC's hardware details; it can't be turned back into those details) | When you start a trial or activate a PC | To enforce 3 PCs per licence and one free trial per PC | Contract (device limit); legitimate interests (preventing trial abuse) <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: legitimate interests for trial abuse prevention, and is a hashed device ID personal data here? We treat it as personal data to be safe.]</mark> |
| **Device name you choose** <mark class="legal-mark" data-kind="updated-to-match-app">[UPDATED TO MATCH APP: the Account page lists the PCs on a licence by name (app D272)]</mark> | When you activate a PC | So you can tell your PCs apart when removing one | Contract |
| **App version, Windows version, IP address, time of request** | When the app activates, refreshes its licence (about once a day when online), checks for updates or downloads the AI model | To deliver updates and downloads, keep the licence valid, and protect the service from abuse | Contract; legitimate interests (security) |
| **Problem reports** ("Report a problem" in the app): what you write, an optional screenshot, the app version, the program in front and the last 90 seconds of app events, **never typed text** | Only when you press Send, after seeing what will be sent | To answer you and fix the problem | Consent; legitimate interests (support) <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: legal basis]</mark> |
| **Emails you send us** | When you contact support | To answer you | Legitimate interests (support); contract where it's about your purchase |
| **Website visits** | When you visit omnicorrect.com | To see which pages are useful. We use Plausible Analytics, which doesn't use cookies and doesn't collect personal data that identifies you | Legitimate interests <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: confirm cookieless Plausible needs no consent under PECR]</mark> |

<mark class="legal-mark" data-kind="updated-to-match-app">[UPDATED TO MATCH APP: checked against the app's list of network destinations (docs/network.md, D278). The app sends no crash reports and no usage statistics; there is no crash-reporting service. The licence server stores no IP addresses (D269).]</mark>

We don't sell your data, use it for advertising, or build profiles about you.

## 4. Payments: Paddle

Our products are sold by **Paddle.com**, our online reseller and Merchant of Record. When you buy, you enter your payment details on Paddle's checkout and Paddle processes them. **Paddle is a separate controller** for the data it collects (name, email, address, payment details, tax information) under its own [privacy policy](https://www.paddle.com/legal/privacy). We never see your full card details.

Paddle shares with us what we need to provide your licence: your email, country, plan, and subscription and payment status.

## 5. Who we share data with

We use these service providers (**processors**), who handle data only on our instructions:

| Provider | What they do | Data | Where |
| --- | --- | --- | --- |
| Cloudflare, Inc. | Hosts the website, downloads, updates and our licence server (Workers, D1, R2) | Licence data, hashed device IDs, IP addresses, request logs | Global network; company in the USA |
| Resend | Sends licence-key emails, and forwards problem reports to our support mailbox | Email address, licence key; problem reports | USA (company); emails sent from its EU region (Ireland) |
| Zoho Corporation | Our email mailbox for support | Emails you send us | EU data centre |
| Plausible Insights OÜ | Website statistics, without cookies | Aggregated page views | EU |

We also share data with:

- **Paddle**, as described above.
- **Professional advisers** (such as an accountant or solicitor) where needed.
- **Authorities** where the law requires it.

## 6. International transfers

Some providers are based outside the UK and the European Economic Area, mainly in the USA. When data goes there, we rely on one of these safeguards:

- a UK adequacy regulation (including the UK Extension to the EU–US Data Privacy Framework, where the provider is certified), or
- the UK International Data Transfer Agreement (IDTA) or the UK Addendum to the EU Standard Contractual Clauses (SCCs) in the provider's data processing terms.

You can ask us for details of the safeguard used for any provider. <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: confirm the right mechanism for Cloudflare and Resend.]</mark>

## 7. How long we keep data

| Data | How long |
| --- | --- |
| Licence and subscription records | While your subscription is active, then 2 years after it ends (to handle reactivations and disputes) <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK]</mark> |
| Records needed for tax (held mainly by Paddle) | As long as UK tax law requires, normally 6 years <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: link to accountant's advice, B4]</mark> |
| Hashed device IDs used for trials | 3 years, so the same PC can't restart free trials <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: proportionate?]</mark> |
| Hashed device IDs on a licence | Until you remove the PC, or the licence record is deleted |
| Server request logs | Up to 30 days |
| Problem reports | Kept as support emails (below); the licence server keeps no copy |
| Support emails | 2 years after the conversation ends |
| Website statistics | Kept in aggregate only; no personal data |

## 8. Security

We keep what we hold to a minimum. All connections use HTTPS. Licence files are digitally signed so they can't be forged. Access to our systems is protected by strong passwords and two-factor authentication, and secret keys are kept in a password manager, never in code. Your typed text is never transmitted, so it can't be exposed by a breach of our systems.

## 9. Your rights

Under UK GDPR (and EU GDPR if you're in the EU), you have the right to:

- **access** the personal data we hold about you,
- have it **corrected** if it's wrong,
- have it **erased**,
- **restrict** how we use it,
- **receive it in a portable format** (data portability),
- **object** to our use of it, including where we rely on legitimate interests,
- **withdraw consent** at any time, where we rely on it, and
- **complain** to a data protection authority.

To use any of these rights, email privacy@omnicorrect.com. We'll reply **within one month**. We may need to check it's you, for example by asking you to write from the email address linked to your licence.

To complain in the UK, contact the [Information Commissioner's Office](https://ico.org.uk/make-a-complaint/). If you're in the EU, you can contact your local data protection authority. We'd appreciate the chance to sort things out first.

## 10. Cookies

omnicorrect.com doesn't use cookies for analytics or advertising. Paddle's checkout, when you open it to buy, may set cookies it needs to process your payment and prevent fraud; see [Paddle's privacy policy](https://www.paddle.com/legal/privacy), which covers its cookies. <mark class="legal-mark" data-kind="updated-to-match-app">[UPDATED TO MATCH APP: the draft linked to paddle.com/legal/cookie-policy, which no longer exists (14 Dec 2026)]</mark> <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: is a cookie banner needed when only Paddle's checkout sets strictly necessary cookies?]</mark>

## 11. Children

OmniCorrect isn't aimed at children under 13, and we don't knowingly collect their data. <mark class="legal-mark" data-kind="solicitor-check">[SOLICITOR CHECK: right age threshold for a worldwide consumer app (13 in the UK for information society services; up to 16 in some EU countries).]</mark>

## 12. Changes

If we change this policy, we'll update the date at the top. If a change is significant, we'll tell customers by email or in the app before it takes effect.

## 13. Contact

Grant Rogers, trading as OmniCorrect
<mark class="legal-mark" data-kind="fill-in">[FILL IN: public service address]</mark>
privacy@omnicorrect.com
