# AI recipe import evidence

These images show the actual Mealie ingredient editor before and after the local fix.
The original instance uses v3.31.0. The candidate uses the local fix on the same container base.
The captures precede the later rebase onto current mealie-next.
Each version uses a separate database copy. Each database contains all seven language examples.
The manifest records identical source hashes for each pair and hashes for all fourteen untouched screenshots.

The provider is OpenRouter, with model openai/gpt-6-luna and no custom prompt overrides.
The Hebrew example uses https://www.thekitchencoach.co.il/קציצות-כרישה-פראסה/ .
The English example uses original lemon-yogurt sauce text. The other added examples use LLM translations of that text.
No native speaker checked those translations. These examples establish no success rate across models or languages.
The captures demonstrate ingredient amounts, units, and foods. Both versions produced correct instructions in these runs.

The application PR contains the code, documentation, and regression tests. This branch contains evidence only.
This branch contains no database, API key, credential, or full application log.
An LLM prepared this evidence branch and text.

| Language | Before | After |
| --- | --- | --- |
| Hebrew | ![Before Hebrew](ui-screenshots/before-hebrew.png) | ![After Hebrew](ui-screenshots/after-hebrew.png) |
| English | ![Before English](ui-screenshots/before-english.png) | ![After English](ui-screenshots/after-english.png) |
| Arabic | ![Before Arabic](ui-screenshots/before-arabic.png) | ![After Arabic](ui-screenshots/after-arabic.png) |
| Chinese | ![Before Chinese](ui-screenshots/before-chinese.png) | ![After Chinese](ui-screenshots/after-chinese.png) |
| Japanese | ![Before Japanese](ui-screenshots/before-japanese.png) | ![After Japanese](ui-screenshots/after-japanese.png) |
| Korean | ![Before Korean](ui-screenshots/before-korean.png) | ![After Korean](ui-screenshots/after-korean.png) |
| Russian (Cyrillic) | ![Before Russian (Cyrillic)](ui-screenshots/before-russian.png) | ![After Russian (Cyrillic)](ui-screenshots/after-russian.png) |
