# Anonymity rules

A report produced with this skill identifies the client and the site under test and nothing else. A reader cannot tell who tested, from where, with what tooling, or through which agency, marketplace or tracker the work arrived. Apply these rules while writing; the scanner only catches what slipped through.

## Allowed

- The client's name, brand and website, the pages tested, and the client's own contact details as they appear on the site (they are part of the evidence).
- Test dates. Times only in UTC, e.g. "26 Nov 2026, 16:44 UTC".
- Viewport sizes and "mobile device emulation" (generic, not tied to a browser).
- Named open checking rulesets that a developer needs in order to reproduce a result, e.g. "axe-core 4.9.1 rules label, select-name". These identify a method, not a person.
- Neutral roles: "the tester", "this round", "the previous report".
- Browsers, versions, operating systems and devices named **as test targets** when the user asked for cross-browser or device results ("Firefox 160 on Windows 11, 1280×842"). The scanner flags them; confirm them as intended.
- **US locations and US time zones** (e.g. "America/New_York", "You are in the United States", a US geo banner). They are common defaults for VPNs, device clouds and sites, so they do not point at the tester. Leave them in, and don't spend effort redacting or recapturing for them.
- **The device-cloud or testing-service name** (e.g. "tested on real devices via BrowserStack"). It describes the method, not the person. Naming it is fine; just don't include account names, session links or build names.
- Other locations that are not the tester's own, such as a VPN exit country or a time zone deliberately set for a capture, if the user agrees.

The aim is to hide **who** made the report and **where they actually are**. Don't over-anonymise: redacting harmless text makes the evidence harder to read.

## Never include

| Category | Examples to remove or rewrite |
|---|---|
| People and organisations behind the report | tester, reviewer, agency, freelancer, sales agent or PM names; "prepared by …"; company logos other than the client's |
| Contact details of the creator | email addresses, phone numbers, handles, profile URLs |
| Where the work came from | tracker or marketplace names and hosts (Jira, Atlassian, Linear, Asana, Upwork, Fiverr …), ticket keys like `ABC-12345`, comment IDs, links to tickets or shared drives |
| Location (the tester's real one; US ones are fine, see Allowed) | time zones (`Asia/…`, `Europe/…`, IST, CET …), UTC offsets like "UTC+1", "local time", city or country of the tester, "region detected as …", the tester's IP or geolocation result |
| Tooling and environment | browser names and versions **of the tester's own environment** (Chrome, Chromium, Firefox, Safari, Edge, Brave), OS (Windows 10/11, macOS, Linux), user-agent strings, screen resolutions of the tester's own monitor, browser extensions, automation frameworks (Playwright, Puppeteer, Selenium, MCP), file paths (`/home/…`, `/tmp/…`, `C:\Users\…`) |
| AI or automation provenance | Claude, Anthropic, GPT, "AI agent", "subagent", "workflow", "automated by …" |
| Credentials | passwords, tokens, test-account credentials, even if the client supplied them; a signed discount link may be described ("the client's discount link") but its token need not be printed |
| Internal process | which agent found what, permission prompts, "the user asked me", references to a draft that the client never saw |

Product or page names that happen to contain a listed word are fine, e.g. "Windows Server 2025" on a licensing site or "Edge" as a product. The scanner flags them for you to confirm.

## Rewrites

- "Chrome 158 on Windows 11, 1920×1073" → "Desktop 1440×900" (state only the viewports you tested).
- "Detected as Europe/<City> (EU pricing)" → "Regions tested: Europe (EUR), Canada (CAD), selected with ?region=". Do not mention which region the site picked by default if that reveals the tester's location.
- "about 17:44 CET (UTC+1)" → "about 16:44 UTC".
- "provided on ABC-1234 by <name>" → "provided by the client".
- "tested with the browse MCP / Playwright" → "in-page measurement of element positions".
- "axe-core 4.9.1" → "automated accessibility ruleset (label, select-name … rules)" when the user prefers not to name the engine. A verbatim acceptance criterion that names it stays verbatim; tell the user about it.

## Screenshots

Screenshots leak more than text. Before embedding:

- Capture the **viewport only**, never the whole desktop, so there is no tab strip, bookmarks, extensions, taskbar, clock or OS chrome.
- Set the site's region or currency explicitly before capturing, so no geo-detected text ("Based on your time zone (Asia/…)", "Prices for <your country>", local entity names) appears. If it does appear, recapture, or crop it out.
- **The site's default region is a location signal too.** A header pill or price-list title such as "Middle East · USD", or an entity name such as "invoiced by <local company>", reveals where the tester is when the site chose it automatically. Pin the region on every page, and pass the site's region and entity names to the scanner's `--deny`. Then read the hits: text that describes the site's regions as content is fine.
- OCR misses small header text. Make a contact sheet of the top strip of every embedded image (`magick img -crop 100%x14%+0+0 +repage -resize 700x top.png`, then montage) and look at the region pill yourself.
- Mailbox screenshots show local clock times ("11:14 PM" for a 18:14 UTC event), which give away the UTC offset. Crop to the message body, below the header times, rather than changing the user's mailbox settings.
- Phone screenshots from real devices include the status-bar clock. A device cloud's clock is not the tester's, so cropping it is optional: do it for tidiness, not as a leak fix.
- After cropping, check that the caption still matches the picture. If the caption says "Europe selected in the header", the crop must still show the header.
- No logged-in personal accounts, avatars or emails (for example a mailbox view showing the tester's address). The client's test mailbox is acceptable only if it is the client's own address.
- Strip metadata: `magick in.png -strip …`.
- Captions: "URL | viewport | date | what it shows". Name a browser or device only when it is a test target ("iPhone 14, 390 wide").

## Files

- Name files after the client or site and the document type, e.g. `<site-slug>-followup-qa-report.pdf`; never after the tester or tracker.
- PDF metadata: `scripts/render_pdf.py` blanks Author, Creator, Producer and XMP, and sets only a neutral Title.
- HTML `<title>` and `<meta>`: client, site and document type only; no generator tag.
