<script lang="ts">
	// Reliability findings from conference talks (DevLog-034), filtered by the component tree selection of the
	// Components tab. Table + detail panel (width splitter and close, width kept per viewer).
	import { onMount } from 'svelte';
	import Chips from '../table/Chips.svelte';
	import ColumnChooser from '../table/ColumnChooser.svelte';
	import DataTable from '../table/DataTable.svelte';
	import type { Choice, Col, Filters, Sort } from '../table/filters';
	import { findingValue, inFamily, speakerLine, type Finding, type Talk, type TalksView } from './talks.svelte';

	let {
		view,
		cls,
		selected = '',
		onselect,
		reveal = '',
		onrevealed
	}: { view: TalksView; cls: string; selected?: string; onselect: (id: string) => void; reveal?: string; onrevealed?: () => void } = $props();

	const DET_KEY = 'pa-atlas-findings-detail';
	const DET_MIN = 280;
	let detW = $state(420);
	let dragging = $state(false);
	let pageEl: HTMLDivElement | undefined = $state();
	let q = $state('');
	let qLive = $state('');
	let filters = $state<Filters>({});
	let sort = $state<Sort | null>(null);
	let shown = $state(0);
	let chosen = $state<string[] | null>(null);
	let timer: ReturnType<typeof setTimeout> | null = null;

	onMount(() => {
		try {
			const v = JSON.parse(localStorage.getItem(DET_KEY) ?? 'null') as { w?: number } | null;
			if (typeof v?.w === 'number') detW = Math.max(DET_MIN, v.w);
		} catch {
			/* no stored width */
		}
	});

	const talkBy = $derived(new Map(view.talks.map((t) => [t.id, t])));
	const talkOf = (f: Finding) => talkBy.get(f.talk) as Talk;
	const talkLabel = (t: Talk) => `${t.speakers[0] ?? ''}${t.speakers.length > 1 ? ' et al.' : ''}, ${t.event}`;
	const inSel = $derived(view.findings.filter((f) => inFamily(f, cls)));
	const match = (f: Finding, s: string) => {
		const t = talkOf(f);
		return [f.subject, f.statement, f.parameter, f.condition, f.standard, f.cited, t.title, t.speakers.join(' '), t.affiliations.join(' ')].join(' ').toLowerCase().includes(s);
	};
	const rows = $derived(q ? inSel.filter((f) => match(f, q.toLowerCase())) : inSel);
	const famLabel = (k: string) => view.families[k] ?? k.replace(/_/g, ' ');
	const KIND_TONE: Record<string, string> = {
		failure_mechanism: 'crit',
		end_of_life_criterion: 'crit',
		stress_test: 'acc',
		qualification_rule: 'acc',
		screening: 'acc',
		test_method: 'acc',
		design_for_test: 'acc',
		field_data: 'good',
		performance_value: 'good',
		market_figure: 'good',
		roadmap: 'warn',
		design_rule: 'warn',
		lesson: 'muted'
	};
	// a talk dated only by the event year does not repeat it
	const eventLine = (t: Talk) => (t.date && !t.event.endsWith(t.date) ? `${t.event}, ${t.date}` : t.event);
	const talkTip = (t: Talk) => [t.title, speakerLine(t), eventLine(t), t.session_title && (t.session ? `Session ${t.session}: ${t.session_title}` : t.session_title), t.summary].filter(Boolean).join('\n');

	const columns: Col<Finding>[] = [
		{ key: 'kind', label: 'Kind', kind: 'enum', w: 130, tip: 'What the finding is: mechanism, test, criterion, rule, data, ...', get: (f) => f.kind, enumLabel: (v) => view.kinds[v] ?? v, cell: kindCell },
		{ key: 'subject', label: 'Subject', kind: 'text', w: 180, tip: 'What it is about', get: (f) => f.subject, cellTip: (f) => f.subject },
		{ key: 'statement', label: 'Finding', kind: 'text', w: 380, cls: 'wrap', tip: 'The finding in plain words (paraphrase of the slide)', get: (f) => f.statement },
		{ key: 'value', label: 'Value', kind: 'num', w: 110, right: true, tip: 'Number stated on the slide, with qualifier, range and unit', get: (f) => (f.value ? Number(f.value) : null), text: findingValue, cellTip: (f) => f.parameter },
		{ key: 'condition', label: 'Condition', kind: 'text', w: 150, cls: 'wrap', tip: 'Stress or operating condition', get: (f) => f.condition },
		{ key: 'standard', label: 'Standard', kind: 'text', w: 150, tip: 'Standard and clause as printed on the slide', get: (f) => f.standard || f.standards.join(', '), cellTip: (f) => f.standard },
		{ key: 'basis', label: 'Basis', kind: 'enum', w: 140, tip: "Speaker's own data, speaker's statement, restated standard, or relayed from a cited source", get: (f) => f.basis, enumLabel: (v) => view.basis[v] ?? v, cellTip: (f) => (f.cited ? 'Cited on the slide: ' + f.cited : undefined) },
		{ key: 'families', label: 'Component family', kind: 'enum', w: 130, tip: 'Component families the finding is about', get: (f) => f.families, enumLabel: famLabel, cellTip: (f) => f.families.map(famLabel).join(', ') },
		{ key: 'level', label: 'Level', kind: 'enum', w: 80, tip: 'device, chip, module, link, package, system or industry', get: (f) => f.level },
		{ key: 'talk', label: 'Talk', kind: 'enum', w: 170, tip: 'Talk the finding comes from', get: (f) => talkLabel(talkOf(f)), cellTip: (f) => talkTip(talkOf(f)) },
		{ key: 'slide', label: 'Slide', kind: 'num', w: 64, right: true, tip: 'Slide number in the talk PDF', get: (f) => (typeof f.slide === 'number' ? f.slide : null) }
	];
	const defaults = $derived(cls ? ['kind', 'subject', 'statement', 'value', 'condition', 'basis', 'talk', 'slide'] : ['kind', 'subject', 'statement', 'value', 'condition', 'basis', 'families', 'talk', 'slide']);
	const visible = $derived(chosen ?? defaults);
	const choices = $derived<Choice[]>(columns.filter((c) => c.key !== 'statement').map((c) => ({ key: c.key, label: c.label, tip: c.tip, group: 'Finding' })));
	const defaultSort: Sort = { key: 'talk', dir: 1 };
	const idNum = (f: Finding) => Number(f.id.slice(f.id.lastIndexOf('-f') + 2));
	// within a talk: slide order, then the finding number (numeric, so f9 < f10 < f201)
	const tie = (a: Finding, b: Finding) => (a.talk < b.talk ? -1 : a.talk > b.talk ? 1 : 0) || Number(a.slide || 0) - Number(b.slide || 0) || idNum(a) - idNum(b);

	const sel = $derived(view.findings.find((f) => f.id === selected));
	const selTalk = $derived(sel ? talkOf(sel) : undefined);
	const talkCount = $derived(sel ? view.findings.filter((f) => f.talk === sel.talk && inFamily(f, cls)).length : 0);

	function onInput(v: string) {
		qLive = v;
		if (timer) clearTimeout(timer);
		timer = setTimeout(() => (q = v), 300);
	}
	function onlyTalk(t: Talk) {
		filters = { ...filters, talk: { t: 'enum', sel: [talkLabel(t)] } };
	}
	function saveW() {
		try {
			localStorage.setItem(DET_KEY, JSON.stringify({ w: Math.round(detW) }));
		} catch {
			/* storage blocked */
		}
	}
	function dragStart(e: PointerEvent) {
		if (e.button !== 0 || !pageEl) return;
		const right = pageEl.getBoundingClientRect().right;
		const max = () => Math.max(DET_MIN, (pageEl?.clientWidth ?? 1200) - 360);
		dragging = true;
		const t = e.currentTarget as HTMLElement;
		t.setPointerCapture(e.pointerId);
		const move = (ev: PointerEvent) => (detW = Math.min(max(), Math.max(DET_MIN, right - ev.clientX)));
		const up = () => {
			t.removeEventListener('pointermove', move);
			t.removeEventListener('pointerup', up);
			t.removeEventListener('pointercancel', up);
			dragging = false;
			saveW();
		};
		t.addEventListener('pointermove', move);
		t.addEventListener('pointerup', up);
		t.addEventListener('pointercancel', up);
	}
	function dragKey(e: KeyboardEvent) {
		const step = e.shiftKey ? 80 : 20;
		if (e.key === 'ArrowLeft') detW = detW + step;
		else if (e.key === 'ArrowRight') detW = Math.max(DET_MIN, detW - step);
		else return;
		e.preventDefault();
		saveW();
	}
</script>

{#snippet kindCell(f: Finding)}<span class="tag {KIND_TONE[f.kind] ?? 'muted'}">{view.kinds[f.kind] ?? f.kind}</span>{/snippet}

<div class="fp" class:open={!!sel} class:dragging bind:this={pageEl} style:--det-w="{detW}px">
	<div class="main">
		<div class="bar">
			<input type="search" placeholder="Search finding, talk, speaker, standard" value={qLive} oninput={(e) => onInput(e.currentTarget.value)} onkeydown={(e) => e.key === 'Enter' && (q = qLive)} />
			<ColumnChooser {choices} {visible} total={inSel.length} onchange={(k) => (chosen = k)} onreset={() => (chosen = null)} />
			<span class="muted num" data-tip="findings shown / in this selection; {view.talks.length} talks listed">{shown} / {inSel.length} findings</span>
		</div>
		<Chips sets={[{ columns, filters }]} onremove={(_, k) => { const n = { ...filters }; delete n[k]; filters = n; }} onclear={() => (filters = {})} />
		{#key cls}
			<DataTable {columns} {visible} {rows} rowKey={(f) => f.id} {selected} {onselect} {reveal} {onrevealed} {defaultSort} {tie} bind:filters bind:sort bind:shown empty={inSel.length ? 'No finding matches.' : 'No talk finding for this family yet.'} />
		{/key}
	</div>
	{#if sel && selTalk}
		<!-- svelte-ignore a11y_no_noninteractive_tabindex, a11y_no_noninteractive_element_interactions -->
		<div class="split" role="separator" aria-orientation="vertical" aria-label="Resize the finding panel" aria-valuenow={Math.round(detW)} tabindex="0" onpointerdown={dragStart} onkeydown={dragKey} data-tip="Drag to resize the finding panel"></div>
		<aside class="detail">
			<div class="dh"><h2>{sel.subject}</h2><button class="x" onclick={() => onselect('')} aria-label="Close" data-tip="Close this panel">x</button></div>
			<div class="tags"><span class="tag {KIND_TONE[sel.kind] ?? 'muted'}">{view.kinds[sel.kind] ?? sel.kind}</span> <span class="tag muted">{sel.level}</span>{#each sel.families as fam (fam)} <span class="tag muted">{famLabel(fam)}</span>{/each}</div>
			<p class="st">{sel.statement}</p>
			<dl>
				{#if sel.value}<dt>value</dt><dd data-tip={sel.parameter}>{findingValue(sel)}{#if sel.parameter}<span class="muted">{` (${sel.parameter})`}</span>{/if}</dd>{/if}
				{#if sel.condition}<dt>condition</dt><dd>{sel.condition}</dd>{/if}
				{#if sel.standard || sel.standards.length}<dt>standard</dt><dd>{sel.standard || sel.standards.join(', ')}</dd>{/if}
				<dt>basis</dt><dd>{view.basis[sel.basis] ?? sel.basis}</dd>
				{#if sel.cited}<dt>cited</dt><dd>{#if sel.citation?.url}<a href={sel.citation.url} target="_blank" rel="noopener" data-tip={sel.citation.title}>{sel.cited}</a>{:else}{sel.cited}{/if}</dd>{/if}
				{#if sel.notes}<dt>notes</dt><dd>{sel.notes}</dd>{/if}
			</dl>
			<h3>Talk</h3>
			<p class="tt">{#if selTalk.url}<a href={selTalk.url} target="_blank" rel="noopener" data-tip="Slides (PDF) on the event site">{selTalk.title}</a>{:else}{selTalk.title}{/if}</p>
			<dl>
				<dt>speaker</dt><dd>{speakerLine(selTalk)}</dd>
				<dt>event</dt><dd>{eventLine(selTalk)}{#if selTalk.abstract_url}, <a href={selTalk.abstract_url} target="_blank" rel="noopener" data-tip="Abstracts page of the event">abstract</a>{/if}</dd>
				{#if selTalk.session_title}<dt>session</dt><dd>{selTalk.session ? `${selTalk.session}. ` : ''}{selTalk.session_title}</dd>{/if}
				<dt>slide</dt><dd>{#if sel.page_url}<a href={sel.page_url} target="_blank" rel="noopener" data-tip={!sel.page_url.includes('#page=') ? 'Opens the web page of the talk (no direct PDF address)' : sel.page !== sel.slide ? 'Opens the PDF at this page (two slides per page)' : 'Opens the PDF at this page'}>slide {sel.slide}, PDF page {sel.page}</a>{:else}{sel.slide}{/if}</dd>
			</dl>
			{#if selTalk.summary}<p class="muted">{selTalk.summary}</p>{/if}
			{#if talkCount > 1}<button class="more" onclick={() => onlyTalk(selTalk)} data-tip="Filter the table to this talk">All {talkCount} findings of this talk</button>{/if}
		</aside>
	{/if}
</div>

<style>
	.fp { height: 100%; min-height: 0; display: grid; grid-template-columns: minmax(0, 1fr); grid-template-rows: minmax(0, 1fr); }
	.fp.open { grid-template-columns: minmax(0, 1fr) 5px minmax(0, var(--det-w)); }
	.main { min-width: 0; min-height: 0; display: flex; flex-direction: column; }
	.main > :global(.scroll) { flex: 1; height: auto; }
	.bar { display: flex; gap: 6px; align-items: center; padding: 6px 8px; background: var(--surface); border-bottom: 1px solid var(--border); min-width: 0; }
	.bar input { flex: 1; min-width: 60px; }
	.bar > .muted { white-space: nowrap; }
	.split { cursor: col-resize; background: var(--border); touch-action: none; }
	.split:hover, .split:focus-visible, .dragging .split { background: var(--ink-3); outline: none; }
	.dragging { cursor: col-resize; user-select: none; }
	.detail { min-height: 0; min-width: 0; overflow: auto; padding: 8px 10px; background: var(--surface); }
	.dh { display: flex; align-items: flex-start; gap: 8px; }
	.dh h2 { flex: 1; min-width: 0; margin: 0 0 6px; font-size: 14px; overflow-wrap: anywhere; }
	.x { flex: none; width: 20px; height: 20px; padding: 0; }
	.tags { display: flex; flex-wrap: wrap; gap: 4px; }
	.st { margin: 8px 0; line-height: 1.45; }
	.tt { margin: 0 0 6px; }
	h3 { margin: 12px 0 4px; font-size: 11px; color: var(--ink-3); font-weight: 600; text-transform: uppercase; letter-spacing: 0.04em; }
	dl { display: grid; grid-template-columns: 80px 1fr; gap: 2px 8px; margin: 0; }
	dt { color: var(--ink-3); }
	dd { margin: 0; overflow-wrap: anywhere; }
	.more { margin-top: 8px; }
	.tag { display: inline-block; padding: 0 5px; font-size: 11px; line-height: 16px; white-space: nowrap; border-radius: 0; }
	.tag.crit { background: color-mix(in srgb, var(--crit) 18%, transparent); color: color-mix(in srgb, var(--crit) 75%, var(--ink)); }
	.tag.acc { background: color-mix(in srgb, var(--accent) 18%, transparent); color: color-mix(in srgb, var(--accent) 75%, var(--ink)); }
	.tag.good { background: color-mix(in srgb, var(--good) 18%, transparent); color: color-mix(in srgb, var(--good) 75%, var(--ink)); }
	.tag.warn { background: color-mix(in srgb, var(--warn) 18%, transparent); color: color-mix(in srgb, var(--warn) 70%, var(--ink)); }
	.tag.muted { background: var(--surface-2); color: var(--ink-2); }
	@media (max-width: 1100px) {
		.fp.open { grid-template-columns: minmax(0, 1fr); position: relative; }
		.split { display: none; }
		.detail { position: absolute; top: 0; right: 0; bottom: 0; width: min(420px, 100%); z-index: 6; border-left: 1px solid var(--line); box-shadow: -3px 0 10px rgba(0, 0, 0, 0.3); }
	}
</style>
