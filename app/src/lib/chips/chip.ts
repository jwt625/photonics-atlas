// Reconstructed PIC layouts of the Chips tab (DevLog-024 stream A). Data: static/data/pic_layouts.json, written by
// scripts/build_pic_layouts.py from pic_layouts/chips/*/chip.yaml (schema: pic_layouts/SCHEMA.md).

export interface Citation {
	text: string;
	short: string;
	doi?: string;
	url?: string;
	year?: number;
}
export interface ChipSource {
	label: string;
	url?: string;
	note?: string;
}
export interface Micrograph {
	path: string;
	px: [number, number];
	credit: string;
	url?: string;
	locator?: string;
	rights?: string;
}
/** Reconstruction confidence scorecard (rubric: pic_layouts/SCORECARD.md); scores 1-5, overall = mean. */
export interface Scorecard {
	rubric: number;
	rubric_url: string;
	date: string;
	overall: number;
	items: { key: string; label: string; score: number; note: string }[];
}
export interface Chip {
	slug: string;
	name: string;
	citation?: Citation;
	source?: ChipSource;
	platform?: string;
	die_um?: [number, number];
	die_note?: string;
	scale_um_per_px?: number;
	scale_note?: string;
	counts?: { cells?: number; components?: number; connections?: number };
	rights: string;
	attribution: string;
	files: { gds: string; lvs?: string; lyp?: string };
	preview: string;
	preview_px: [number, number];
	micrograph?: Micrograph;
	gdsjam_example_id?: string;
	scorecard?: Scorecard;
	date: string;
	/** atlas components distilled from the same paper: link targets /components#<id> */
	components?: { id: string; label: string }[];
}

export const GDSJAM_ORIGIN = 'https://gdsjam.com';

/** gdsjam.com with the chip's files; `embed` adds the side panel the iframe shows (gdsjam turns embed mode on in a frame). */
export function gdsjamUrl(c: Chip, embed: boolean): string {
	const q = new URLSearchParams({ url: c.files.gds });
	if (c.files.lvs) q.set('lvs', c.files.lvs);
	if (c.files.lyp) q.set('lyp', c.files.lyp);
	if (embed) q.set('sidepanel', '1');
	return `${GDSJAM_ORIGIN}/?${q}`;
}

export const citeHref = (c: Chip): string | undefined => (c.citation ? (c.citation.doi ? `https://doi.org/${c.citation.doi}` : c.citation.url) : c.source?.url);
export const citeLabel = (c: Chip): string => (c.citation ? c.citation.short : (c.source?.label ?? ''));
export const citeTip = (c: Chip): string => (c.citation ? c.citation.text + (c.citation.doi ? `\ndoi:${c.citation.doi}` : '') : (c.source?.note ?? ''));

const mm = (um: number) => (um / 1000).toFixed(um < 10000 ? 1 : 0);
export const dieText = (c: Chip): string => (c.die_um ? `${mm(c.die_um[0])} x ${mm(c.die_um[1])}` : '');

/** Hover text: everything about where the layout and the picture come from. */
export function provenanceTip(c: Chip): string {
	const m = c.micrograph;
	return [
		`Reconstruction: ${c.attribution}`,
		`License: ${c.rights}`,
		`Files dated ${c.date}`,
		c.die_um && `Die ${Math.round(c.die_um[0])} x ${Math.round(c.die_um[1])} um${c.die_note ? ` (${c.die_note})` : ''}`,
		c.scale_um_per_px && `Scale ${c.scale_um_per_px} um/px${c.scale_note ? ` (${c.scale_note})` : ''}`,
		c.counts && countsTip(c),
		m && `${m.credit}${m.rights ? `, ${m.rights}` : ''}${m.locator ? `\n${m.locator}` : ''}`
	]
		.filter(Boolean)
		.join('\n');
}
export function countsTip(c: Chip): string {
	const n = c.counts ?? {};
	return [n.cells !== undefined && `${n.cells} layout cells`, n.components !== undefined && `${n.components} components`, n.connections !== undefined && `${n.connections} connections`].filter(Boolean).join(', ');
}

/** Scorecard as hover text: overall, then one line per aspect. */
export function scorecardTip(c: Chip): string {
	const s = c.scorecard;
	if (!s) return '';
	return [`Confidence ${s.overall.toFixed(1)} / 5 (scored ${s.date})`, ...s.items.map((i) => `${i.label} ${i.score}/5: ${i.note}`)].join('\n');
}
/** Chip list row hover: counts, then the scorecard. */
export function rowTip(c: Chip): string {
	return [countsTip(c), scorecardTip(c)].filter(Boolean).join('\n\n');
}
