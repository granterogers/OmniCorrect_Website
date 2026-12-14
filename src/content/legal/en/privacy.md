---
title: "Privacy policy"
description: "How Grant Rogers, trading as {product}, handles personal data on this website and in the app. Draft."
order: 1
draft: true
---

<!-- Imported by scripts/import-legal.py from the commercialisation repo research/legal/privacy-policy.md. Do not edit here: change the draft there (tracker B6) and import again. -->

> **Draft, not legal advice.** Checked by Cowork on 14 December 2026 against Paddle's seller-policy requirements and ICO guidance (no solicitor, see tracker B6). Before publishing: fill in the address and ICO number, set the date, and remove this box and all markers.

**Last updated:** 14 December 2026 (change to the publication date)

## The short version

- **What you type stays on your PC.** OmniCorrect reads your typing and the text near your cursor so it can correct it, using an AI model that runs on your own computer. Your text is never sent to us or to anyone else.
- **No usage data and no crash reports.** The app sends no "telemetry" of any kind. If it crashes, the crash log stays on your PC.
- **We hold very little about you:** your email and licence details if you buy, a scrambled code for each PC that uses a trial or Pro, and anything you choose to send us (support emails and problem reports).
- **Paddle handles payments** as our reseller and Merchant of Record, and is responsible for your payment data.
- You can ask us to see, correct or delete your data, or complain about how we handle it, at any time: privacy@omnicorrect.com.

## 1. Who we are

OmniCorrect is run by **Grant Rogers, trading as OmniCorrect**, a sole trader in the United Kingdom. Grant Rogers is the legal person responsible for your data; "OmniCorrect" is the trading name.

Address: <mark class="legal-mark" data-kind="fill-in">[FILL IN: UK Postbox service address, tracker B11]</mark>
Email: privacy@omnicorrect.com

For the personal data described here, we are the **controller**: we decide why and how it is used. We are registered with the UK Information Commissioner's Office (ICO), registration number <mark class="legal-mark" data-kind="fill-in">[FILL IN: ICO registration number, after paying the fee, tracker B8a]</mark>.

## 2. What the app does with your typing

OmniCorrect works in every Windows app. To do that, it:

- watches the keys you press, using a standard Windows keyboard hook, and
- reads the text near your cursor in the field you're typing in,

so it can fix typos and suggest the next word.

**This happens entirely on your PC.** The AI model (Google's Gemma 4, running in llama.cpp) is downloaded to your computer and runs there; your text goes only to that local AI, never over the internet. Your typing is processed in memory and is **not sent anywhere**. What the app keeps, it keeps **only on your PC**, in your Windows user folder (`%APPDATA%\OmniCorrect`):

- your **settings, personal dictionary and rules**, and
- a **typing history and the phrases you repeat**, used to suggest your next word. These are **encrypted** so only your Windows account can read them.

You can view and delete your dictionary in Settings. Uninstalling removes the program and the AI files but leaves this folder, in case you reinstall; delete the folder to remove everything (the uninstall help page explains how).

OmniCorrect **never reads or changes password boxes**, and leaves password managers, terminals, remote-desktop apps and programs running as administrator alone. You can pause it at any time from the tray icon, or turn it off for any app.

Because your text never leaves your PC, **we never see it, and we can't recover or delete it for you**: it's under your control.

## 3. Personal data we collect

| What | Where it comes from | Why (purpose) | Legal basis |
| --- | --- | --- | --- |
| **Email address, country, licence key, plan, renewal date, Paddle customer and subscription IDs** | Paddle, when you buy Pro | To issue your licence, email you your key, and keep your licence in step with your subscription | Contract (to provide what you bought) |
| **Device code** (a one-way scrambled code made from your Windows installation ID and your PC's motherboard ID; it can't be turned back into those details, and it never includes your PC's name) | The app, when you start a trial or activate Pro | To keep Pro to 3 PCs per licence and give one free trial per PC | Contract (the device limit you agree to); legitimate interests (stopping the same PC taking repeated free trials, a form of fraud prevention) |
| **PC label** (by default "Windows PC (added [date])"; you can rename it) | The app | So you can tell your PCs apart when removing one | Contract |
| **Email address for a trial** (optional) | You, if you give it when starting a trial | To send you your trial details | Legitimate interests (helping you with your trial) |
| **App version, IP address, time of request** | The app, when it starts a trial, activates, checks your licence (about once a day when online), downloads updates or the AI model | To deliver downloads, keep the licence valid, and protect the service from abuse. Our licence server uses your IP address only to limit repeated requests and doesn't store it | Contract; legitimate interests (security) |
| **Problem reports** | You, only when you press **Send** in **Report a problem**, after seeing what will be sent | To answer you and fix the problem. A report holds what you wrote, an optional screenshot (which shows whatever is on your screen, so check it first), the app version, the program you were using and a note of the last 90 seconds of app events, **never what you typed** | Legitimate interests (support) |
| **Emails you send us** | You | To answer you | Legitimate interests (support); contract where it's about your purchase |
| **Website visits** | Your browser, on omnicorrect.com | To see which pages are useful. We use Plausible Analytics, which doesn't use cookies or store anything on your device and doesn't identify you | Legitimate interests |

We use these interests only where they don't override your rights: the device code can't identify you or your PC by name, and problem reports are sent only when you choose. We've written down this balance (a legitimate interests assessment) and can share it on request.

Giving us your email is needed to buy Pro (Paddle needs it to sell to you); everything else in this table is optional or happens only when you use a feature. We don't make decisions about you by automated means that have legal or similarly significant effects. We don't sell your data, use it for advertising, or build profiles about you.

**Your PC and PECR.** Reading the two hardware IDs on your PC to make the device code counts as accessing information on your device. We do it without asking for separate consent because it is strictly necessary for the licence and trial you ask for, and to prevent fraud, which the law lists as strictly necessary.

## 4. Payments: Paddle

Our order process is conducted by our online reseller **Paddle.com**. Paddle.com is the Merchant of Record for all our orders. When you buy, you enter your payment details on Paddle's checkout and Paddle processes them. **Paddle is a separate controller** for the data it collects (name, email, address, payment details, tax information) under its own [privacy policy](https://www.paddle.com/legal/privacy). We never see your full card details.

Paddle shares with us what we need to provide your licence: your email, country, plan, and subscription and payment status.

## 5. Who we share data with

We use these service providers (**processors**), who handle data only on our instructions:

| Provider | What they do | Data | Where |
| --- | --- | --- | --- |
| Cloudflare, Inc. | Hosts the website, downloads, updates and our licence server | Licence data, device codes, PC labels, IP addresses (for the moment a request is handled) | Global network; company in the USA |
| Plus Five Five, Inc. (Resend) | Sends licence-key emails and delivers problem reports to our support mailbox | Email address, licence key, problem reports | Company in the USA; emails sent from its EU region (Ireland) |
| Zoho Corporation | Our support and privacy mailbox | Emails and problem reports you send us | EU data centre |
| Plausible Insights OÜ | Website statistics, without cookies | Aggregated page views | EU |

We also share data with:

- **Paddle**, as described above.
- **Professional advisers** (such as an accountant) where needed.
- **Authorities** where the law requires it.

## 6. International transfers

Some providers are based in the USA. When your data goes there, we rely on these safeguards:

- **Cloudflare:** the UK Extension to the EU–US Data Privacy Framework (a UK adequacy regulation), with the EU Standard Contractual Clauses and the UK Addendum in Cloudflare's data processing terms as a back-up.
- **Resend:** the UK Addendum to the EU Standard Contractual Clauses in Resend's data processing terms; Resend also takes part in the UK Extension to the Data Privacy Framework.

Data held in the EU (Zoho, Plausible, Resend's sending region) is covered by the UK's adequacy regulations for the European Economic Area. You can ask us for a copy of the safeguard used for any provider.

## 7. How long we keep data

| Data | How long |
| --- | --- |
| Licence and subscription records | While your subscription is active, then 2 years after it ends (to handle reactivations, refunds and disputes) |
| Device codes on a licence, and PC labels | Until you remove the PC, or the licence record is deleted |
| Device codes used for trials (and any trial email) | 3 years from the start of the trial, so the same PC can't restart free trials, then deleted |
| Licence server activity records (which licence or device code did what, never keys or emails) | 2 years |
| Paddle event records | 90 days |
| Hosting request logs | Up to 30 days |
| Problem reports and support emails | 2 years after the conversation ends |
| Business and tax records (payout statements; payment records are held mainly by Paddle) | At least 5 years after the 31 January Self Assessment deadline for the tax year, as HMRC requires |
| Website statistics | Aggregated only; no personal data |

## 8. Security

We keep what we hold to a minimum. All connections use HTTPS. Licence files, updates and downloads are digitally signed so they can't be forged. Access to our systems is protected by strong passwords and two-factor authentication, and secret keys are kept in a password manager or secret store, never in code. Your typed text is never transmitted, so it can't be exposed by a breach of our systems.

## 9. Your rights

Under UK GDPR (and EU GDPR if you're in the EU), you have the right to:

- **access** the personal data we hold about you,
- have it **corrected** if it's wrong,
- have it **erased**,
- **restrict** how we use it,
- **receive it in a portable format** (data portability),
- **object** to our use of it, including where we rely on legitimate interests,
- **withdraw consent** at any time where we rely on consent (we don't currently rely on consent for anything), and
- **complain** to us and to a data protection authority.

To use any of these rights, email privacy@omnicorrect.com. We'll reply **within one month**. We may need to check it's you, for example by asking you to write from the email address linked to your licence.

## 10. Complaints

If you're unhappy with how we've handled your data, please tell us first at privacy@omnicorrect.com (or by post to the address above). We'll acknowledge your complaint **within 30 days**, look into it, and tell you the outcome without undue delay.

You can also complain to the UK [Information Commissioner's Office](https://ico.org.uk/make-a-complaint/) at any time. If you're in the EU, you can contact your local data protection authority.

## 11. Cookies

omnicorrect.com doesn't use cookies for analytics or advertising, so it has no cookie banner. Paddle's checkout, when you open it to buy, may set cookies it needs to process your payment and prevent fraud; these are strictly necessary for the purchase you ask for. See [Paddle's privacy policy](https://www.paddle.com/legal/privacy), which covers its cookies.

## 12. Children

OmniCorrect isn't aimed at children under 13, and we don't knowingly collect their data. You must be old enough to make a purchase under Paddle's terms to buy Pro.

## 13. Changes

If we change this policy, we'll update the date at the top. If a change is significant, we'll tell customers by email or in the app before it takes effect.

## 14. Contact

Grant Rogers, trading as OmniCorrect
<mark class="legal-mark" data-kind="fill-in">[FILL IN: UK Postbox service address, tracker B11]</mark>
privacy@omnicorrect.com
