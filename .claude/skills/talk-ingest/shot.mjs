// Headless check of the Components tab Reliability mode (talk findings), local build or live site.
// usage (repo root): node .claude/skills/talk-ingest/shot.mjs <base url> <out dir> <finding id> [family label]
//   base url   e.g. http://127.0.0.1:<port>  or  https://outside5sigma.com/photonics-atlas
//   finding id a finding of the new batch, e.g. fd_repp2026_1_6_taoyang-f26 (deep link check)
//   family     a family tree label with findings of the batch, e.g. "Switch fabric"
// Writes 1_all.png, 2_family.png, 3_detail.png, 4_components_mode.png, 5_deeplink.png and prints the deep-link URL
// before and after closing the panel (both must keep ?view=reliability) and every console / page error (must be []).
// Uses the app's playwright-core and the newest chromium in the ms-playwright cache (macOS paths).
import { existsSync, readdirSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

const { chromium } = await import(new URL('../../../app/node_modules/playwright-core/index.mjs', import.meta.url).href);

function browserPath() {
	const root = join(homedir(), 'Library/Caches/ms-playwright');
	const dirs = readdirSync(root)
		.filter((d) => d.startsWith('chromium-'))
		.sort((a, b) => Number(b.split('-')[1]) - Number(a.split('-')[1]));
	for (const d of dirs)
		for (const p of [
			'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing',
			'chrome-mac/Chromium.app/Contents/MacOS/Chromium'
		])
			if (existsSync(join(root, d, p))) return join(root, d, p);
	throw new Error('no chromium in the ms-playwright cache');
}

const [base, out, finding, family] = process.argv.slice(2);
if (!base || !out || !finding) throw new Error('usage: shot.mjs <base url> <out dir> <finding id> [family label]');
const b = await chromium.launch({ headless: true, executablePath: browserPath() });
const p = await b.newPage({ viewport: { width: 1600, height: 900 }, colorScheme: 'dark' });
const errs = [];
p.on('pageerror', (e) => errs.push(String(e)));
p.on('console', (m) => m.type() === 'error' && errs.push(m.text()));

await p.goto(base + '/components?view=reliability', { waitUntil: 'networkidle' });
await p.waitForSelector('table tbody tr', { timeout: 20000 });
await p.screenshot({ path: out + '/1_all.png' });
if (family) {
	await p.locator('.tree .node', { hasText: family }).first().click();
	await p.waitForTimeout(400);
	await p.screenshot({ path: out + '/2_family.png' });
}
await p.locator('table tbody tr').first().click();
await p.waitForTimeout(400);
await p.screenshot({ path: out + '/3_detail.png' });
await p.goto(base + '/components', { waitUntil: 'networkidle' });
await p.waitForSelector('table tbody tr', { timeout: 20000 });
await p.screenshot({ path: out + '/4_components_mode.png' });
await p.goto(base + '/components#' + finding, { waitUntil: 'networkidle' });
await p.waitForTimeout(1200);
console.log('deep link url:', p.url());
await p.screenshot({ path: out + '/5_deeplink.png' });
await p.locator('aside button', { hasText: 'x' }).first().click();
await p.waitForTimeout(300);
console.log('after close url:', p.url());
console.log('errors:', JSON.stringify(errs));
await b.close();
