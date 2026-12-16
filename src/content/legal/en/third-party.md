---
title: "Third-party notices"
description: "The open-source software, AI model and word data in {product}, and their licences."
order: 6
draft: false
---

<!-- Written by hand from the list at the top of the app repo's assets/THIRD_PARTY_NOTICES.txt (OmniCorrect D282) and section 7 of the EULA draft (checked in tracker B6). Update it when either changes. -->

**Last updated:** 16 December 2026

{product} is built with open-source software, an openly licensed AI model and openly licensed word data. Each is used under its own licence. The full notices, with every licence text, are in **THIRD_PARTY_NOTICES.txt**, installed with the app and shown on its **About** page. Their authors don't endorse {product}.

## In the app's folder

| Component | Licence |
|---|---|
| WPF-UI, WPF-UI.Tray and WPF-UI.Abstractions 4.3.0 | MIT |
| CommunityToolkit.Mvvm 8.4.2 | MIT |
| WeCantSpell.Hunspell 7.0.1 | MPL 1.1 (chosen from MPL 1.1, GPL 2.0 and LGPL 2.1) |
| SymSpell 6.7.3 | MIT |
| BouncyCastle.Cryptography 2.7.0 | MIT |
| Velopack 1.2.161 (the installer and updates) | MIT |
| Interop.UIAutomationClient 10.19041.0 | MIT |
| .NET runtime and Windows Desktop runtime | MIT, with the .NET third-party notices |
| Spelling dictionaries: SCOWL (English); RLA-ES (Spanish, unmodified) | SCOWL licence; RLA-ES used under MPL 1.1 |

## Downloaded when {product} is installed or first started

| Component | Licence |
|---|---|
| llama.cpp (llama-server), which runs the AI on your PC | MIT |
| NVIDIA CUDA runtime, only on PCs with an NVIDIA graphics card, from llama.cpp's own release | NVIDIA CUDA Toolkit EULA |
| Gemma 4 language model by Google, as GGUF files quantised (modified) by Unsloth | Apache License 2.0 |
| Microsoft Visual C++ runtime, from Microsoft | Microsoft Visual C++ redistributable terms |

## Word data

{product}'s word-frequency lists and next-word model are made from the [Leipzig Corpora Collection](https://wortschatz.uni-leipzig.de/en/download) (Leipzig University), under the [Creative Commons Attribution 4.0 licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The app contains only word counts, not the original sentences. The full credit, what we changed and the citation are in [section 7 of the licence agreement](/legal/eula#7-third-party-components).

Each language you add is a separate download with its own LICENSE.txt, naming its dictionary and its Leipzig corpus.
