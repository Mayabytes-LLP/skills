# Testing techniques

Snippets assume a Playwright-style `page` (e.g. the browse MCP's `execute`). Measure, don't eyeball: every status should rest on a number or a reproducible observation.

## Viewports
- Use the browser tool's emulation (e.g. `browse.emulate({viewport:{width:390,height:844,deviceScaleFactor:2,mobile:true}})`) for phone widths; iframe-based widths are weaker evidence. Re-apply after navigation if the tool resets it, and confirm `innerWidth`.
- Typical set: 1440×900, 1024×768 (desktop); 768 (tablet); 390×844 and 320×640 (phone).

## Horizontal overflow
```js
await page.evaluate(() => ({
  iw: innerWidth, cw: document.documentElement.clientWidth, sw: document.documentElement.scrollWidth,
  over: [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > document.documentElement.clientWidth + .5; })
        .slice(0, 10).map(e => e.tagName + '#' + e.id + '.' + [...e.classList].join('.') + ' r=' + Math.round(e.getBoundingClientRect().right))
}))
```
Document width = viewport means `sw === cw`. If `innerWidth` grows past the device width the page renders zoomed-out — that is a fail even without a scrollbar. Overflow often depends on state (an open cart/proposal) — test with the state the criterion names.

## Fixed element overlap (floating buttons, sticky bars)
Scroll in 70–100px steps; at each step, sample a grid inside the fixed element with `document.elementsFromPoint(x,y)` and record interactive elements underneath (`button, input, select, textarea, [role=button], label, a`). Report buttons/inputs separately from plain links — criteria often say "button or input". Note elements hidden until first scroll (opacity 0) and capture a screenshot at a step where the overlap is visible.

## Accessibility (axe-core)
Ask the user whether the report may name the engine; many prefer "automated accessibility ruleset" with the rule IDs listed. The instructions below are for running it.
Inject without relying on script-tag CSP: fetch the source and eval it in the page.
```js
await page.evaluate(async () => { const s = await (await fetch('https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.9.1/axe.min.js')).text(); (0, eval)(s); });
const res = await page.evaluate(() => axe.run(document, { runOnly: ['label','select-name','label-content-name-mismatch','color-contrast','button-name'] }));
```
`label-content-name-mismatch` is experimental — enable it explicitly if your axe version needs it. Report rule, selector, and count. For contrast, also record the computed colours and ratio.

## Simulating request failures without sending anything
The page's `fetch` must be replaced **in the page's main world**. `page.evaluate` may run in an isolated world where overriding `window.fetch` does nothing — then the click sends a real request.
```js
await page.evaluate(mode => {
  const s = document.createElement('script');
  s.textContent = `(() => { const real = window.fetch; window.__calls = [];
    window.fetch = async (u, o) => { const url = String(u && u.url || u);
      if (/\\/api\\/enquiry/.test(url)) { window.__calls.push(url);
        if ('${mode}' === 'net') throw new TypeError('Failed to fetch');
        return new Response('{}', { status: ${mode === 'net' ? 200 : mode}, headers: {'content-type':'application/json'} }); }
      return real(u, o); }; })();`;
  document.documentElement.appendChild(s);
}, '500');
// VERIFY before clicking: in main world fetch must no longer be native
const patched = await page.evaluate(() => { const s=document.createElement('script'); s.textContent='document.documentElement.dataset.fp=String(!/native code/.test(window.fetch.toString()))'; document.documentElement.appendChild(s); return document.documentElement.dataset.fp; });
if (patched !== 'true') throw new Error('interception not active — do not click');
```
Adjust the endpoint pattern to the site. After the click, confirm `__calls.length === 1`. If it is 0, assume a real request went out and log it. Also block `navigator.sendBeacon`/XHR if the site uses them.

## Signed links, discounts, URL state
- Decode token payloads (base64url) to read claims (discount, expiry, id); convert `exp` to a date and compare with what the page states.
- Tamper tests: change one signature character; re-encode a payload with a bigger discount keeping the old signature; drop the token; add query params like `d=50`, `staff=1`. Each should show list prices.
- Watch network for verification endpoints; simulate their failure (main-world interception) to learn whether the check fails open or closed, and whether "unknown" is treated as valid.
- Use the client-supplied link exactly; when copying it out of tool output, take it from raw data, not rendered text (`&amp;` vs `&`).

## Shared browser state
Agents share one profile: localStorage (carts, region, currency, dismissed banners) leaks between tabs and runs. Before a test that depends on state: save the relevant keys, set the state explicitly, test, restore. Note in the finding when results depend on stored state.

## Forms
- Validation tests (empty, malformed emails) never need submission — stop before the final send.
- Live submissions only with explicit user approval in the main session; use the client's prefix (e.g. "TEST – audit") and the client-provided mailbox; log date/time (UTC), form, identity used, outcome. Stop booking flows before the final confirm unless told otherwise.
- Mailbox checks: the user signs in via handoff; check arrival time, content vs. submission, rendering at phone width, every link's landing page and status.

## Screenshots
- **Before any capture, pin the region and currency explicitly** (the site's region selector or URL parameter) and dismiss geo banners. Sites print the visitor's detected time zone, country or local entity ("Based on your time zone (…)"), and that ends up in the evidence. If your browser tool's emulation supports timezone, locale or geolocation overrides, set timezone UTC and a neutral locale (check the tool's docs; don't assume). Otherwise pin through the site.
- **Recapturing a page whose text shows the browser time zone.** If the browser tool cannot override the time zone, use local headless Chromium with the `TZ` environment variable. The tester's own zone never reaches the page:
  ```bash
  TZ=Etc/UTC chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1440,2400 --virtual-time-budget=6000 --screenshot=out.png 'https://site/page?region=EU'
  ```
  Use a tall window, then crop with `magick out.png -crop 1440x900+0+Y +repage -strip shot.png`. With UTC some sites hide their location box entirely. If the box is the subject of a finding, pick a zone that the user has agreed may be shown. Run the same capture in two zones to tell zone-based text from IP-based or static text: if the text does not change, it is not derived from the time zone.
- **Redacting a word inside a screenshot**: find its box with `tesseract shot.png - tsv` (columns: left, top, width, height, text), then `magick shot.png -fill '#5b6577' -draw 'rectangle x1,y1 x2,y2' -strip out.png`. In a shell template the `#` colour must be quoted or passed as an argument, otherwise the shell reads it as a comment. Say in the caption what was hidden ("time-zone name hidden").
- `page.screenshot({path})` of the viewport; scroll the defect into view first. For fails, outline the element in-page (`el.style.outline='3px solid red'`) before capture if it helps.
- Verify each file: size (<10 KB is usually blank) and a visual check via contact sheet: `magick montage a.png b.png -geometry 420x420+4+4 -tile 4x sheet.png`.

## Server responses
Read-only GETs (`curl -sL URL | grep -oiE '<title>[^<]*'`) are fine for confirming titles, status codes and API health; never POST to the client's endpoints outside an approved submission.
