// Conference talks and their findings (DevLog-034): data/talks.json of scripts/build_views.py.
import { getJson } from '../paths';
import type { Pub } from '../pub';

export interface Talk {
	id: string;
	source_id: string;
	event: string;
	date: string;
	session?: string;
	session_title?: string;
	title: string;
	summary?: string;
	url?: string;
	abstract_url?: string;
	route: 'photonics' | 'packaging' | 'mixed';
	notes?: string;
	speakers: string[];
	affiliations: string[];
	orgs: string[];
	slides: number;
}
export interface Finding {
	id: string;
	talk: string;
	kind: string;
	level: string;
	subject: string;
	statement: string;
	parameter?: string;
	value?: string;
	value_max?: string;
	unit?: string;
	qualifier?: string;
	condition?: string;
	standard?: string;
	basis: string;
	cited?: string;
	notes?: string;
	families: string[];
	standards: string[];
	slide: number | string;
	page?: number;
	page_url?: string;
	citation?: { printed: string; title?: string; year?: string; url?: string };
}
export interface TalksView {
	generated_on: string;
	kinds: Record<string, string>;
	basis: Record<string, string>;
	families: Record<string, string>;
	talks: Talk[];
	findings: Finding[];
	sources: Record<string, Pub>;
}

class TalksState {
	view = $state.raw<TalksView | null>(null);
	error = $state('');
}
export const talks = new TalksState();
let started = false;

export async function loadTalks(): Promise<void> {
	if (started) return;
	started = true;
	try {
		talks.view = await getJson<TalksView>('data/talks.json');
	} catch (e) {
		talks.error = e instanceof Error ? e.message : String(e);
	}
}

const QSYM: Record<string, string> = { lt: '<', gt: '>', le: '≤', ge: '≥', approx: '~' };

/** "~ 0.5 to 1 nm", "> 10 %": the value with qualifier, range and unit; empty when the finding has no number. */
export function findingValue(f: Finding): string {
	if (!f.value) return '';
	const q = f.qualifier ? QSYM[f.qualifier] + ' ' : '';
	return q + f.value + (f.value_max ? ' to ' + f.value_max : '') + (f.unit ? ' ' + f.unit : '');
}

/** "J. Doe, A. Roe (Org)": speakers with their printed affiliations. */
export function speakerLine(t: Talk): string {
	const who = t.speakers.join(', ');
	const aff = [...new Set(t.affiliations)].join('; ');
	return aff ? `${who} (${aff})` : who;
}

/** Families of a finding match a component-tree selection ("" = all, "laser" or "laser.dfb" = the laser family). */
export function inFamily(f: Finding, cls: string): boolean {
	if (!cls) return true;
	return f.families.includes(cls.split('.')[0]);
}

/** Findings per component family, for the tree counts. */
export function familyCounts(fs: Finding[]): Map<string, number> {
	const m = new Map<string, number>();
	for (const f of fs) for (const fam of f.families) m.set(fam, (m.get(fam) ?? 0) + 1);
	return m;
}
