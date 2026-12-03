// Component attributes (component_attributes.csv, DevLog-021 D1002): categorical (enum) and text facts of a component.
// Pure helpers shared by /components (columns, detail panel) and /explore (colour by an attribute).
import type { Attr, AttrDef, Component } from './components.svelte';

export type AttrDefs = Record<string, AttrDef>;

// Enum values are stored as codes; the page shows plain words. Whole values first; otherwise tokens, then phrases; the
// rest: underscores to spaces.
const VALUE: Record<string, string> = {
	cl_twe: 'capacitively loaded traveling-wave',
	micro_transfer_printed: 'micro-transfer printed',
	wafer_bonded_iii_v: 'wafer-bonded III-V',
	algaas_gaas: 'AlGaAs / GaAs',
	germanium_silicon_eam: 'germanium / silicon EAM',
	graphene_2d: 'graphene / 2D',
	ferroelectric_nematic_lc: 'ferroelectric nematic LC'
};
const TOKEN: Record<string, string> = {
	eo: 'EO',
	mzm: 'MZM',
	tw: 'traveling-wave',
	cpw: 'CPW',
	cps: 'CPS',
	gsg: 'GSG',
	gssg: 'GSSG',
	inp: 'InP',
	mqw: 'MQW',
	pzt: 'PZT',
	plzt: 'PLZT',
	ktn: 'KTN',
	qcse: 'QCSE',
	eam: 'EAM',
	pockels: 'Pockels',
	pauli: 'Pauli',
	franz: 'Franz',
	keldysh: 'Keldysh',
	iii: 'III',
	v: 'V',
	'2d': '2D'
};
const PHRASE: [RegExp, string][] = [
	[/\bpush pull\b/g, 'push-pull'],
	[/\bsingle ended\b/g, 'single-ended'],
	[/\bstress optic\b/g, 'stress-optic'],
	[/\bslow wave\b/g, 'slow-wave'],
	[/\bFranz Keldysh\b/g, 'Franz-Keldysh'],
	[/\bIII V\b/g, 'III-V']
];

/** Enum value in plain words: push_pull -> push-pull, tw_gsg -> traveling-wave GSG, inp_mqw -> InP MQW. */
export function attrValueLabel(v: string): string {
	if (VALUE[v]) return VALUE[v];
	let s = v
		.split('_')
		.map((t) => TOKEN[t] ?? t)
		.join(' ');
	for (const [re, w] of PHRASE) s = s.replace(re, w);
	return s;
}

/** Values of one attribute of a component, in stored order. */
export function attrValues(c: Component, name: string): string[] {
	const out: string[] = [];
	for (const a of c.attributes ?? []) if (a.attribute === name) out.push(a.value);
	return out;
}

export function attrRows(c: Component, name: string): Attr[] {
	return (c.attributes ?? []).filter((a) => a.attribute === name);
}

/** Display text of a component's attribute: enum values in plain words, text values as stored. */
export function attrText(c: Component, name: string, def: AttrDef | undefined): string {
	const vs = attrValues(c, name);
	return (def?.kind === 'enum' ? vs.map(attrValueLabel) : vs).join(def?.kind === 'enum' ? ', ' : '; ');
}

/** Hover text of an attribute row: value (plain words for an enum), basis, locator, notes. */
export function attrRowTip(a: Attr, def: AttrDef | undefined): string {
	const v = def?.kind === 'enum' ? attrValueLabel(a.value) : a.value;
	return [v, a.basis && a.basis.replace(/_/g, ' '), a.locator, a.notes].filter(Boolean).join('\n');
}

export interface RankedAttr {
	name: string;
	/** components of the selection with at least one value */
	n: number;
	kind: 'enum' | 'text';
}

/** Attributes reported in a selection: by coverage, then registry order. Names missing from the registry are skipped. */
export function rankAttrs(comps: Component[], defs: AttrDefs): RankedAttr[] {
	const m = new Map<string, number>();
	for (const c of comps) {
		if (!c.attributes) continue;
		const seen = new Set<string>();
		for (const a of c.attributes) seen.add(a.attribute);
		for (const k of seen) m.set(k, (m.get(k) ?? 0) + 1);
	}
	const order = Object.keys(defs);
	return [...m]
		.filter(([k]) => defs[k])
		.map(([name, n]) => ({ name, n, kind: defs[name].kind }))
		.sort((a, b) => b.n - a.n || order.indexOf(a.name) - order.indexOf(b.name));
}

/** Attribute columns shown by default when reported: the ones a reader compares first; the others stay in the chooser. */
export const DEFAULT_ATTRS = ['eo_material', 'electrode_type', 'drive', 'vpi_convention'];

/** Default attribute columns of a selection, in DEFAULT_ATTRS order: listed there and reported by at least 10 % of the
 *  selection (the coverage rule of the parameter columns). */
export function defaultAttrs(ranked: RankedAttr[], total: number): string[] {
	const min = total < 10 ? 1 : Math.max(3, Math.ceil(0.1 * total));
	const n = new Map(ranked.map((r) => [r.name, r.n]));
	return DEFAULT_ATTRS.filter((k) => (n.get(k) ?? 0) >= min);
}

/** Colour slots of an attribute (explore): its most frequent values over `comps`, at most `max`, ties in registry order.
 *  Computed over all components, not the filtered set, so a filter never repaints a value. */
export function attrSlots(comps: Component[], name: string, defs: AttrDefs, max: number): string[] {
	const m = new Map<string, number>();
	for (const c of comps) for (const v of new Set(attrValues(c, name))) m.set(v, (m.get(v) ?? 0) + 1);
	const order = defs[name]?.values ?? [];
	const rank = (v: string) => (order.includes(v) ? order.indexOf(v) : order.length);
	return [...m]
		.filter(([v]) => v !== 'other' && v !== 'unspecified')
		.sort((a, b) => b[1] - a[1] || rank(a[0]) - rank(b[0]) || a[0].localeCompare(b[0]))
		.slice(0, max)
		.map(([v]) => v);
}

/** "Label: value" lines of the listed attributes a component has (hover cards). */
export function attrLines(c: Component, names: string[], defs: AttrDefs): string[] {
	const out: string[] = [];
	for (const k of names) {
		const t = attrText(c, k, defs[k]);
		if (t) out.push(`${defs[k]?.label ?? k.replace(/_/g, ' ')}: ${t}`);
	}
	return out;
}
