import { describe, expect, it } from 'vitest';
import { chips } from './data';
import { gdsjamUrl, provenanceTip, rowTip } from './chip';

describe('chips data', () => {
	it('has the published entries with their files and images', () => {
		expect(chips.length).toBeGreaterThan(0);
		for (const c of chips) {
			expect(c.slug).toMatch(/^[a-z0-9]+(-[a-z0-9]+)*$/);
			expect(c.files.gds).toMatch(/^https:\/\//);
			expect(c.preview).toBe(`pic_layouts/${c.slug}/${c.preview.split('/').pop()}`);
			expect(c.preview_px[0]).toBeGreaterThan(0);
			if (c.micrograph) expect(c.micrograph.px[0]).toBeGreaterThan(0);
			expect(c.citation || c.source).toBeTruthy();
		}
	});
	it('shows no internal shorthands in its text', () => {
		const text = JSON.stringify(chips.map(({ components, ...c }) => ({ ...c, labels: components?.map((x) => x.label) })));
		expect(text).not.toMatch(/\bD\d{3,4}\b|DevLog|\bcmp_|\blit_|\blit:|\beo:|ofc2026:/);
	});
});

describe('gdsjam links', () => {
	const c = chips[0];
	it('embeds with the side panel and opens without it', () => {
		const e = new URL(gdsjamUrl(c, true));
		expect(e.origin).toBe('https://gdsjam.com');
		expect(e.searchParams.get('url')).toBe(c.files.gds);
		expect(e.searchParams.get('lvs')).toBe(c.files.lvs ?? null);
		expect(e.searchParams.get('lyp')).toBe(c.files.lyp ?? null);
		expect(e.searchParams.get('sidepanel')).toBe('1');
		expect(new URL(gdsjamUrl(c, false)).searchParams.has('sidepanel')).toBe(false);
	});
	it('states license, attribution and date on hover', () => {
		const t = provenanceTip(c);
		expect(t).toContain(c.rights);
		expect(t).toContain(c.attribution);
		expect(t).toContain(c.date);
	});
});

describe('confidence scorecard', () => {
	it('scores every chip on the seven aspects, overall = mean', () => {
		for (const c of chips) {
			const s = c.scorecard;
			expect(s, c.slug).toBeTruthy();
			if (!s) continue;
			expect(s.items.map((i) => i.key)).toEqual(['scale', 'placement', 'geometry', 'optical', 'electrical', 'completeness', 'review']);
			for (const i of s.items) expect(i.score >= 1 && i.score <= 5 && i.note.length > 0).toBe(true);
			const mean = s.items.reduce((a, i) => a + i.score, 0) / s.items.length;
			expect(s.overall).toBeCloseTo(Math.round(mean * 10) / 10, 5);
		}
	});
	it('shows on the list row hover', () => {
		const c = chips[0];
		const t = rowTip(c);
		expect(t).toContain(`Confidence ${c.scorecard?.overall.toFixed(1)} / 5`);
		for (const i of c.scorecard?.items ?? []) expect(t).toContain(`${i.label} ${i.score}/5: ${i.note}`);
	});
});
