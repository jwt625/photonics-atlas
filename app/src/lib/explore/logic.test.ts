import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import type { Component, Metric } from '../components.svelte';
import { OTHER_GROUP, platformFamily } from './colors';
import {
	logDtick,
	applyExFilters,
	buildScatter,
	buildStrip,
	buildVsWavelength,
	buildVsYear,
	candidates,
	colorByAttr,
	classPlatformMatrix,
	conflict,
	defaultExFilters,
	pairRows,
	qualOf,
	toMw,
	yearStack,
	type AxisSpec
} from './logic';

let n = 0;
const m = (x: Partial<Metric>): Metric => ({ metric_id: `cmp_t-m${++n}`, parameter: 'insertion_loss_db', value: '1', unit: 'dB', basis: 'measured', locator: 'p.1', ...x });
const comp = (x: Partial<Component> & { metrics: Metric[] }): Component => ({
	component_id: `cmp_t${++n}`,
	source_id: 'eo:t2026',
	class: 'fiber_chip_coupler.grating',
	label: 'test',
	row_kind: 'fabricated',
	platform: 'soi',
	fab_orgs: [],
	source: { title: 'T', year: '2026', venue: 'V', type: 'Journal article' },
	...x
});

const IL: AxisSpec = { label: 'IL', params: ['insertion_loss_db'], scopes: ['per_coupler', 'per_facet', 'loopback_half'] };
const BW: AxisSpec = { label: 'BW', params: ['bw_1db_nm'] };

describe('platform families', () => {
	it('maps the platform enum onto families, unknown to other', () => {
		expect(platformFamily('soi_rib')).toBe('soi');
		expect(platformFamily('sion')).toBe('sin');
		expect(platformFamily('lnoi_loaded_sin')).toBe('ln');
		expect(platformFamily('bto_on_sin')).toBe('eo');
		expect(platformFamily('inp_membrane')).toBe('iii_v');
		expect(platformFamily('polymer')).toBe('glass');
		expect(platformFamily('other')).toBe('other');
		expect(platformFamily(undefined)).toBe('other');
		expect(platformFamily('plasmonic_mim')).toBe('other');
		expect(platformFamily('gap_on_insulator')).toBe('iii_v');
		expect(platformFamily('iii_v_on_si_epi')).toBe('iii_v');
	});
	it('every platform enum value of components.schema.yaml has a family, except the declared neutral ones (D229a)', () => {
		const y = readFileSync(fileURLToPath(new URL('../../../../data/schema/components.schema.yaml', import.meta.url)), 'utf-8');
		const enumLine = y.match(/^\s*platform: \[([^\]]+)\]/m);
		expect(enumLine).not.toBeNull();
		const vals = enumLine![1].split(',').map((v) => v.trim());
		expect(vals).toContain('gap_on_insulator');
		const neutral = new Set(['other', 'plasmonic_mim', 'al2o3']);
		expect(vals.filter((v) => !neutral.has(v) && platformFamily(v) === 'other')).toEqual([]);
	});
});

describe('condition compatibility', () => {
	it('stated wavelengths must agree', () => {
		expect(conflict(m({ wavelength_nm: '1550' }), m({ wavelength_nm: '1551' }))).toBeNull();
		expect(conflict(m({ wavelength_nm: '1310' }), m({ wavelength_nm: '1550' }))).toBe('wavelength');
		expect(conflict(m({ wavelength_nm: '1500', wavelength_max_nm: '1600' }), m({ wavelength_nm: '1550' }))).toBeNull();
	});
	it('bands must overlap, a wavelength must fall in the other band', () => {
		expect(conflict(m({ band: 'o_band' }), m({ band: 'c_band' }))).toBe('band');
		expect(conflict(m({ band: 'c_band' }), m({ band: 'cl_band' }))).toBeNull();
		expect(conflict(m({ band: 'c_band' }), m({ band: 'l_band' }))).toBe('band');
		expect(conflict(m({ wavelength_nm: '1310' }), m({ band: 'o_band' }))).toBeNull();
		expect(conflict(m({ wavelength_nm: '1550' }), m({ band: 'o_band' }))).toBe('band');
		expect(conflict(m({ band: 'unspecified' }), m({ band: 'o_band' }))).toBeNull();
	});
	it('a row without the condition is compatible; TE vs TM and temperature conflict', () => {
		expect(conflict(m({}), m({ wavelength_nm: '1550', polarization: 'te' }))).toBeNull();
		expect(conflict(m({ polarization: 'te' }), m({ polarization: 'tm' }))).toBe('polarization');
		expect(conflict(m({ polarization: 'te' }), m({ polarization: 'both' }))).toBeNull();
		expect(conflict(m({ temperature_k: '300' }), m({ temperature_k: '4' }))).toBe('temperature');
	});
});

describe('row selection and pairing', () => {
	it('skips std rows, wrong scopes and non-numeric values', () => {
		const c = comp({
			metrics: [
				m({ value: '0.1', statistic: 'std', scope: 'per_coupler' }),
				m({ value: '3', scope: 'fiber_to_fiber' }),
				m({ value: 'x', scope: 'per_coupler' }),
				m({ value: '2', scope: 'per_coupler' })
			]
		});
		expect(candidates(c, IL, false).map((v) => v.v)).toEqual([2]);
	});
	it('measured-only drops modelled performance rows but keeps geometry', () => {
		const c = comp({ metrics: [m({ parameter: 'radius_um', unit: 'um', basis: 'design_target' }), m({ basis: 'simulated', scope: 'per_coupler' })] });
		expect(candidates(c, { label: 'R', params: ['radius_um'], geometry: true }, true)).toHaveLength(1);
		expect(candidates(c, IL, true)).toHaveLength(0);
	});
	it('pairs only compatible rows, preferring measured, unbounded, explicit, source order', () => {
		const c = comp({
			metrics: [
				m({ value: '5', scope: 'per_coupler', wavelength_nm: '1310', basis: 'simulated' }),
				m({ value: '4', scope: 'per_coupler', wavelength_nm: '1550' }),
				m({ value: '3', scope: 'per_coupler' }),
				m({ parameter: 'bw_1db_nm', unit: 'nm', value: '30', wavelength_nm: '1550' })
			]
		});
		const r = pairRows(candidates(c, BW, false), candidates(c, IL, false));
		expect(r.status).toBe('ok');
		expect(r.y?.v).toBe(4); // explicit 1550 match beats the row without a wavelength
	});
	it('reports incomparable when every pair conflicts', () => {
		const c = comp({ metrics: [m({ scope: 'per_coupler', band: 'o_band' }), m({ parameter: 'bw_1db_nm', unit: 'nm', value: '30', band: 'c_band' })] });
		expect(pairRows(candidates(c, BW, false), candidates(c, IL, false)).status).toBe('incomparable');
	});
	it('qualifiers map to bounds', () => {
		expect(qualOf(m({ qualifier: 'le' }))).toBe('lt');
		expect(qualOf(m({ qualifier: 'gt' }))).toBe('gt');
		expect(qualOf(m({ qualifier: 'approx' }))).toBeNull();
	});
	it('converts dBm to mW', () => {
		expect(toMw(m({ parameter: 'output_power_dbm', value: '10', unit: 'dBm' }), 10)?.v).toBeCloseTo(10);
	});
});

describe('points and omitted counts', () => {
	const cs = [
		comp({ metrics: [m({ scope: 'per_coupler', value: '2' }), m({ parameter: 'bw_1db_nm', unit: 'nm', value: '30' })] }),
		comp({ metrics: [m({ scope: 'per_coupler', value: '2', basis: 'simulated', qualifier: 'lt' })] }),
		comp({ metrics: [m({ parameter: 'bw_1db_nm', unit: 'nm', value: '30' })] }),
		comp({ metrics: [] }),
		comp({ metrics: [m({ scope: 'per_coupler', value: '0' }), m({ parameter: 'bw_1db_nm', unit: 'nm', value: '30' })] })
	];
	it('counts missing x / y / both and nonpositive on log axes', () => {
		const r = buildScatter(cs, BW, IL, { measuredOnly: false, yLog: true });
		expect(r.omitted).toMatchObject({ total: 5, plotted: 1, missingX: 1, missingY: 1, missingBoth: 1, nonpositive: 1 });
	});
	it('wavelength axis uses the row wavelength, else a compatible center wavelength', () => {
		const w = [
			comp({ metrics: [m({ scope: 'per_coupler', wavelength_nm: '1310' })] }),
			comp({ metrics: [m({ scope: 'per_coupler', band: 'c_band' }), m({ parameter: 'center_wavelength_nm', unit: 'nm', value: '1550' })] }),
			comp({ metrics: [m({ scope: 'per_coupler', band: 'o_band' }), m({ parameter: 'center_wavelength_nm', unit: 'nm', value: '1550' })] }),
			comp({ metrics: [m({ scope: 'per_coupler', band: 'o_band' })] })
		];
		const r = buildVsWavelength(w, IL, { measuredOnly: false });
		expect(r.pts.map((p) => p.x)).toEqual([1310, 1550]);
		expect(r.omitted).toMatchObject({ plotted: 2, incomparable: 1, missingX: 1 });
	});
	it('strip plot puts present families in fixed order and marks modelled points', () => {
		const s = buildStrip(
			[
				comp({ platform: 'sin', metrics: [m({ parameter: 'prop_loss_db_per_cm', unit: 'dB/cm', value: '0.1' })] }),
				comp({ platform: 'soi', metrics: [m({ parameter: 'prop_loss_db_per_cm', unit: 'dB/cm', value: '1', basis: 'author_estimate' })] })
			],
			{ label: 'P', params: ['prop_loss_db_per_cm'] },
			{ measuredOnly: false }
		);
		expect(s.stats.map((x) => x.group)).toEqual(['soi', 'sin']);
		expect(s.pts.find((p) => p.group === 'soi')?.sim).toBe(true);
		expect(s.stats[0].median).toBeNull();
		expect(s.stats[1].median).toBe(0.1);
	});
	it('strip median uses unqualified measured values only; scopes restrict the rows', () => {
		const P = { label: 'L', params: ['insertion_loss_db'], scopes: ['per_facet', 'loopback_half'] };
		const s = buildStrip(
			[
				comp({ platform: 'sin', metrics: [m({ scope: 'per_facet', value: '1' })] }),
				comp({ platform: 'sin', metrics: [m({ scope: 'per_facet', value: '2', basis: 'derived' })] }),
				comp({ platform: 'sin', metrics: [m({ scope: 'loopback_half', value: '3', qualifier: 'lt' })] }),
				comp({ platform: 'sin', metrics: [m({ scope: 'per_coupler', value: '4' })] })
			],
			P,
			{ measuredOnly: false }
		);
		expect(s.omitted).toMatchObject({ total: 4, plotted: 3, missingY: 1 });
		expect(s.stats[0]).toMatchObject({ n: 1, total: 3, median: 1 });
	});
});

describe('filters and counts', () => {
	const cs = [
		comp({ class: 'laser.dfb', platform: 'inp', source: { year: '2024', type: 'Conference paper' }, metrics: [m({ basis: 'simulated' })] }),
		comp({ class: 'fiber_chip_coupler.edge', platform: 'soi', source: { year: '2026', type: 'Conference paper' }, metrics: [m({})] }),
		comp({ class: 'fiber_chip_coupler.grating', platform: '', metrics: [m({})] })
	];
	it('filters by class family, platform family, publication type, year and basis', () => {
		const f = defaultExFilters();
		expect(applyExFilters(cs, f)).toHaveLength(3);
		expect(applyExFilters(cs, { ...f, classes: ['fiber_chip_coupler'] })).toHaveLength(2);
		expect(applyExFilters(cs, { ...f, families: ['iii_v'] })).toHaveLength(1);
		expect(applyExFilters(cs, { ...f, families: ['other'] })).toHaveLength(1);
		expect(applyExFilters(cs, { ...f, pubTypes: ['Conference paper'] })).toHaveLength(2);
		expect(applyExFilters(cs, { ...f, yearMin: 2025 })).toHaveLength(2);
		expect(applyExFilters(cs, { ...f, measuredOnly: true })).toHaveLength(2);
	});
	it('year stack fills the year range and heat matrix counts each component once', () => {
		const y = yearStack(cs);
		expect(y.years).toEqual([2024, 2025, 2026]);
		expect(y.counts.get('fiber_chip_coupler')?.get(2026)).toBe(2);
		const h = classPlatformMatrix(cs, 'family');
		expect(h.rows[0]).toBe('fiber_chip_coupler');
		expect(h.z.flat().reduce((a, b) => a + b, 0)).toBe(3);
	});
});

describe('log axis ticks (UI audit 20)', () => {
	it('1-2-5 labels within three decades, decades beyond, none without positive values', () => {
		expect(logDtick([0.5, 3, 40])).toBe('D2');
		expect(logDtick([1e4, 5e8])).toBe(1);
		expect(logDtick([0, -1, null])).toBeUndefined();
	});
});

describe('colour by an attribute and the year axis', () => {
	const defs = {
		eo_material: { label: 'EO material', kind: 'enum' as const, def: 'material', classes: ['modulator'], values: ['lithium_niobate', 'eo_polymer', 'barium_titanate', 'other'] }
	};
	const mod = (mat: string | null, metrics: Metric[], year = '2024') =>
		comp({ class: 'modulator.mzm', platform: 'lnoi_rib', metrics, attributes: mat ? [{ attribute: 'eo_material', value: mat }] : undefined, source: { title: 'T', year, venue: 'V', type: 'Journal article' } });
	const BW3: AxisSpec = { label: 'BW', params: ['bw3db_ghz'] };
	const VPIL: AxisSpec = { label: 'VpiL', params: ['vpi_l_v_cm'] };
	it('slots the most frequent values (ties in registry order), folds the rest, other and missing into one group', () => {
		const cs = [mod('eo_polymer', []), mod('eo_polymer', []), mod('lithium_niobate', []), mod('barium_titanate', []), mod('other', []), mod(null, [])];
		const cb = colorByAttr('eo_material', cs, defs, 2);
		expect(cb.groups).toEqual(['eo_polymer', 'lithium_niobate', OTHER_GROUP]);
		expect(cs.map(cb.key)).toEqual(['eo_polymer', 'eo_polymer', 'lithium_niobate', OTHER_GROUP, OTHER_GROUP, OTHER_GROUP]);
		expect(cb.slot('lithium_niobate')).toBe(1);
		expect(cb.slot(OTHER_GROUP)).toBe(-1);
		expect(cb.label('eo_polymer')).toBe('EO polymer');
		// the card names the component's own value, also when it is folded
		expect(cb.text(cs[3])).toBe('barium titanate');
		expect(cb.text(cs[5])).toBe('not stated');
	});
	it('the colour key reaches the points; without it points keep the platform family', () => {
		const c = mod('lithium_niobate', [m({ parameter: 'vpi_l_v_cm', value: '2', unit: 'V cm' }), m({ parameter: 'bw3db_ghz', value: '100', unit: 'GHz' })]);
		const cb = colorByAttr('eo_material', [c], defs, 7);
		expect(buildScatter([c], VPIL, BW3, { measuredOnly: false, group: cb.key }).pts[0].group).toBe('lithium_niobate');
		expect(buildScatter([c], VPIL, BW3, { measuredOnly: false }).pts[0].group).toBe(platformFamily('lnoi_rib'));
	});
	it('year axis: publication year within +-0.3, omitted counts for missing value, year or both', () => {
		const a = mod('lithium_niobate', [m({ parameter: 'bw3db_ghz', value: '50', unit: 'GHz' })], '2021');
		const noVal = mod('lithium_niobate', [], '2022');
		const noYear = mod('lithium_niobate', [m({ parameter: 'bw3db_ghz', value: '20', unit: 'GHz' })], '');
		const neither = mod(null, [], '');
		const zero = mod('eo_polymer', [m({ parameter: 'bw3db_ghz', value: '0', unit: 'GHz' })], '2020');
		const r = buildVsYear([a, noVal, noYear, neither, zero], BW3, { measuredOnly: false, yLog: true });
		expect(r.pts.length).toBe(1);
		expect(Math.abs(r.pts[0].x - 2021)).toBeLessThanOrEqual(0.3);
		expect(r.pts[0].xText).toBe('2021');
		expect(r.omitted).toMatchObject({ total: 5, plotted: 1, missingY: 1, missingX: 1, missingBoth: 1, nonpositive: 1 });
	});
	it('measured-only drops derived values from the year axis', () => {
		const d = mod('lithium_niobate', [m({ parameter: 'bw3db_ghz', value: '50', unit: 'GHz', basis: 'derived' })]);
		expect(buildVsYear([d], BW3, { measuredOnly: true }).omitted.missingY).toBe(1);
		expect(buildVsYear([d], BW3, { measuredOnly: false }).pts.length).toBe(1);
	});
});

describe('modulator panels on the real view', () => {
	const cv = JSON.parse(readFileSync(fileURLToPath(new URL('../../../static/data/components.json', import.meta.url)), 'utf-8')) as {
		components: Component[];
		attributes?: Record<string, { label: string; kind: 'enum' | 'text'; def: string; classes: string[]; values?: string[] }>;
	};
	const mods = cv.components.filter((c) => c.class.startsWith('modulator.'));
	it('bandwidth against VpiL plots modulators only, coloured by EO material slots', () => {
		const cb = colorByAttr('eo_material', cv.components, cv.attributes ?? {}, 7);
		const r = buildScatter(mods, { label: 'VpiL', params: ['vpi_l_v_cm'] }, { label: 'BW', params: ['bw3db_ghz'] }, { measuredOnly: false, group: cb.key });
		expect(r.pts.length).toBeGreaterThan(20);
		expect(r.pts.every((p) => cb.groups.includes(p.group))).toBe(true);
		expect(cb.groups[0]).toBe('lithium_niobate');
	});
});
