# Cross-browser and real-device testing

Use this whenever the brief or original report covers several browsers, platforms or devices, or the user asks for other browsers (Firefox, Safari, Edge) or real phones. **If a BrowserStack MCP is connected, prefer it over every other option** (including emulating a phone viewport in the main browser, which cannot show Safari or real-device behaviour). Detect it by the presence of `mcp__browserstack__*` tools or `searchTools "browserstack"`. If it is not connected, say so and ask the user whether to connect it or to test those targets by hand. The notes below were learned on BrowserStack; check the contracts of whatever tool you have before relying on them.

Typical target set when the user gives none (confirm it first): Firefox (current) on Windows 11, Safari (current) on macOS, a current iPhone (390pt wide) and a current Android phone, plus Edge on Windows if the client's audience is business desktop. Use real devices (`real_mobile:'true'`) for phones.

## Pick the drivable mode
- A hosted "Live" session (e.g. BrowserStack `runBrowserLiveSession`) is for a human; the agent cannot click or read in it. Use the agent-drivable mode instead. On BrowserStack that is the **devicecontrol** product: `listProducts` → `searchCapability({product:'devicecontrol', query:'*'})` → `describeCapability({name, product:'devicecontrol'})` → `invokeCapability`. Names like `create_session` exist in several products, so always pass `product`.
- Starting a session is a write that uses the user's paid minutes. Ask once up front, naming the targets and the number of sessions, and say that a dead session may need a second one. Every write call then carries `user_permission:'granted'` and a `change_summary`.
- Before fanning out, do a one-session smoke test in the main session: create, navigate, screenshot, read a property, end. It proves the account works and shows the screenshot format. Then paste the working calls into the briefs, so agents don't rediscover the API.

## Choosing targets
- Read `list_browsers` with `select.distinct` (it returns thousands of rows, oldest first). Copy the exact strings: desktop needs `browser_name`, `browser_version`, `os` and `os_version`; mobile needs `browser_name` named after the platform (`iphone`, `android`), `device_name`, `os_version` and `real_mobile:'true'`.
- For phone criteria written at 390px, choose an iPhone with a 390pt-wide screen (iPhone 12–14 class). Android phones are usually 360 or 412 wide; record the width you measure.
- Check `get_plan` for the number of parallel sessions allowed (5 on a free plan) before launching one agent per target.

## What these sessions can and cannot do
- **No script execution and no window resizing.** You cannot reproduce criterion widths such as 320, 768, 1024 or 1440, or run an accessibility ruleset. Measure the real viewport (`html` clientWidth × clientHeight) and report results "at the observed W×H". A result at another width is not a PASS or FAIL against the criterion's width.
- **Property reads** (`get_element_property`: scrollWidth, clientWidth, offsetTop, offsetWidth, value) work on desktop browsers and Chrome for Android. **Safari on iOS answers 405 to all of them**, so iPhone evidence is visual plus `get_element_attribute` and `get_element_text`. Each result should say which method it used.
- Markup checks (label[for], aria-label) do work everywhere and stand in for the accessibility ruleset. Call them a markup check, not a ruleset result.
- `idle_timeout` maxes out at 300s. Agents that think slowly must keep calling, or the session ends.
- `take_screenshot` returns the viewport as an attached image. The harness saves it under the session's `tool-results/` directory and prints the path ("[Image: source: …png]"). Copy that file into the evidence folder and check it with `file`.
- **Never click a print / "save as PDF" control.** It opens the browser's native print dialog. On Firefox and on Android this hung the session until it died, and the session could not be recovered. On iOS a print sheet opened and could be dismissed by navigating away. Record "print control present; native dialog not inspected", or test it last.
- On a phone, typing opens the soft keyboard, which shrinks the viewport and intercepts later taps. Close it by choosing a dropdown option or tapping a heading. After `scroll_to_element`, wait about 2s before clicking, because of smooth scrolling.
- `navigate_to` on iOS can return before the page has changed; confirm with `get_current_url` or `get_title`.
- Always end with `set_session_status` and then `delete_session`. At the end of the round, call `get_plan` and confirm `parallel_sessions_running: 0`.

## Location leaks specific to device clouds
- The cloud's machines have their own IP and time zone, so sites show geo banners for them (e.g. "Based in the United States? …"). These are not the tester's location and US ones are fine to leave in. Dismiss a banner only when it hides what the shot is meant to show.
- iPhone screenshots are full-screen and include the status-bar clock. Crop about the top 160px (at 3× scale) before embedding.
- A currency or region button inside a calculator can change the site-wide region for later pages. Re-pin the region per page.

## Agent briefs for targets
- Use one agent per target. Give each agent its exact `create_session` body, its measurement method (property reads or visual-only), the findings matrix for its type (mobile: overflow and overlap at the real width, tap targets, mobile menu; desktop: first-screen visibility, keyboard focus, anchors), the send-button denylist, and the print-control warning.
- Tell agents they may open **one** session. If it dies, they report what they have and stop. To relaunch, give the new agent a list of what is already done and what remains.
- Agents write raw JSON to a file before finishing, with one entry per finding: status, observed_at, method, actual, differs_from_main, screenshots.
- An oddity seen only in the scripted main pass (for example a validation message appearing beside a radio that looks selected) should be checked on these targets. If no real browser reproduces it, report it as a test artefact, not a defect.

## Coverage per target
- Keep a small flow-by-target table in your notes: each end-to-end flow (contact, quote, proposal, checklist, booking, and so on) against each target, with one of: submitted, validated up to the send step, not run. Live submissions on every target multiply records on the client's side, so ask before doing them; the default is validation up to the send step on the targets, with the real submission on the main pass.
- State this table's result in the report in one sentence (for example "flows were submitted once on the main pass; on the four other targets they were exercised up to the send step"). Never describe it as "all flows on all targets" unless that is true.

## Reporting
- No status should change on the strength of a single target without a main-session re-check. Write "where a finding could be tested on another target, the result matched", not "confirmed every status", unless every criterion really was testable there.
- Name the targets plainly (browser, version, OS or device, viewport). Naming the device cloud is fine; leave out account names, session URLs and build names.
- Put a per-target line in each card ("OTHER BROWSERS / DEVICES") and a matrix in an appendix. See report-format.md.
