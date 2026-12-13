<script lang="ts">
	// Reconstructed PIC layouts (DevLog-024 stream A). Left: the chips. Right: the selected chip's layout; a prerendered
	// render paints at once, the gdsjam.com viewer (layout + LVS cross-probe) mounts on selection and replaces it when it
	// reports the file loaded. Micrograph toggle off by default; the picture loads only when it is turned on.
	// ?id=<slug> selects a chip; read client-side only.
	import { onMount } from 'svelte';
	import { afterNavigate } from '$app/navigation';
	import { link, staticUrl } from '../../lib/paths';
	import DataTable from '../../lib/table/DataTable.svelte';
	import type { Col } from '../../lib/table/filters';
	import { chips } from '../../lib/chips/data';
	import { GDSJAM_ORIGIN, citeHref, citeLabel, citeTip, countsTip, dieText, gdsjamUrl, provenanceTip, type Chip } from '../../lib/chips/chip';
	import ScoreRadar from '../../lib/chips/ScoreRadar.svelte';
	import ZoomImage from '../../lib/chips/ZoomImage.svelte';

	let id = $state('');
	let mounted = $state(false);
	let loaded = $state(false);
	let micro = $state(false);
	let microSeen = $state(false);
	let frame: HTMLIFrameElement | undefined = $state();
	let fallback: ReturnType<typeof setTimeout> | null = null;
	// chip list: width set by dragging the divider, hidden with the header toggle; both kept across visits
	const LIST_KEY = 'chips.list';
	const LIST_MIN = 200;
	let listW = $state(460);
	let listOpen = $state(true);
	let dragging = $state(false);
	let pageEl: HTMLDivElement | undefined = $state();

	const sel = $derived<Chip | undefined>(chips.find((c) => c.slug === id) ?? chips[0]);
	const readId = () => (id = new URLSearchParams(location.search).get('id') ?? '');

	onMount(() => {
		readId();
		try {
			const v = JSON.parse(localStorage.getItem(LIST_KEY) ?? 'null') as { w?: number; open?: boolean } | null;
			if (typeof v?.w === 'number') listW = Math.max(LIST_MIN, v.w);
			if (typeof v?.open === 'boolean') listOpen = v.open;
		} catch {
			/* no stored layout */
		}
		mounted = true;
		const onMessage = (e: MessageEvent) => {
			if (e.origin !== GDSJAM_ORIGIN || !frame || e.source !== frame.contentWindow) return;
			const t = (e.data as { type?: string } | null)?.type;
			// gdsjam posts `rendered` once the first frame is on screen; `fileLoaded` comes earlier, while its progress
			// overlay is still up, so it only arms a fallback for a gdsjam build without `rendered`
			if (t === 'gdsjam:rendered' || t === 'gdsjam:error') reveal();
			else if (t === 'gdsjam:fileLoaded') {
				if (fallback) clearTimeout(fallback);
				fallback = setTimeout(reveal, 3000);
			}
		};
		addEventListener('message', onMessage);
		return () => {
			removeEventListener('message', onMessage);
			if (fallback) clearTimeout(fallback);
		};
	});
	afterNavigate(readId);

	// a new chip: its viewer starts over behind the preview
	$effect(() => {
		void sel?.slug;
		loaded = false;
		if (fallback) clearTimeout(fallback);
		fallback = null;
	});
	function reveal() {
		if (fallback) clearTimeout(fallback);
		fallback = null;
		loaded = true;
	}
	// a viewer that never reports (an older gdsjam, a blocked message) is shown some seconds after its page has loaded
	function onFrameLoad() {
		if (!loaded && !fallback) fallback = setTimeout(reveal, 10000);
	}
	function select(slug: string) {
		id = slug;
		const u = new URL(location.href);
		u.searchParams.set('id', slug);
		history.replaceState(history.state, '', u);
	}
	function saveList() {
		try {
			localStorage.setItem(LIST_KEY, JSON.stringify({ w: Math.round(listW), open: listOpen }));
		} catch {
			/* storage blocked */
		}
	}
	function toggleList() {
		listOpen = !listOpen;
		saveList();
	}
	function dragStart(e: PointerEvent) {
		if (e.button !== 0 || !pageEl) return;
		const x0 = pageEl.getBoundingClientRect().left;
		const max = () => Math.max(LIST_MIN, (pageEl?.clientWidth ?? 1200) - 320);
		dragging = true;
		(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
		const move = (ev: PointerEvent) => (listW = Math.min(max(), Math.max(LIST_MIN, ev.clientX - x0)));
		const up = (ev: PointerEvent) => {
			const t = ev.currentTarget as HTMLElement;
			t.removeEventListener('pointermove', move);
			t.removeEventListener('pointerup', up);
			t.removeEventListener('pointercancel', up);
			dragging = false;
			saveList();
		};
		const t = e.currentTarget as HTMLElement;
		t.addEventListener('pointermove', move);
		t.addEventListener('pointerup', up);
		t.addEventListener('pointercancel', up);
	}
	function dragKey(e: KeyboardEvent) {
		const step = e.shiftKey ? 80 : 20;
		if (e.key === 'ArrowLeft') listW = Math.max(LIST_MIN, listW - step);
		else if (e.key === 'ArrowRight') listW = listW + step;
		else return;
		e.preventDefault();
		saveList();
	}
	function toggleMicro() {
		micro = !micro;
		if (micro) microSeen = true;
	}

	// scorecard radar: hover a Score cell to show it, click to keep it open (a click outside or Escape closes it)
	let score = $state<{ slug: string; left: number; top: number; pinned: boolean } | null>(null);
	let scorePop: HTMLDivElement | undefined = $state();
	let scoreTimer: ReturnType<typeof setTimeout> | null = null;
	const scoreChip = $derived(score ? chips.find((c) => c.slug === score?.slug) : undefined);
	function scoreAt(el: HTMLElement, slug: string, pinned: boolean) {
		const r = el.getBoundingClientRect();
		score = { slug, pinned, left: Math.max(4, Math.min(r.right + 8, innerWidth - 336)), top: Math.max(4, Math.min(r.top - 60, innerHeight - 300)) };
	}
	function scoreClear() {
		if (scoreTimer) clearTimeout(scoreTimer);
		scoreTimer = null;
	}
	function scoreEnter(e: PointerEvent, slug: string) {
		scoreClear();
		if (score?.pinned) return;
		if (score?.slug !== slug) scoreAt(e.currentTarget as HTMLElement, slug, false);
	}
	function scoreLeave() {
		scoreClear();
		if (!score?.pinned) scoreTimer = setTimeout(() => (score = null), 180);
	}
	function scoreClick(e: MouseEvent, slug: string) {
		e.stopPropagation();
		scoreClear();
		if (score?.pinned && score.slug === slug) score = null;
		else scoreAt(e.currentTarget as HTMLElement, slug, true);
	}
	$effect(() => {
		if (!score?.pinned) return;
		const down = (e: PointerEvent) => {
			const t = e.target as Element | null;
			if (!scorePop?.contains(t) && !t?.closest?.('.sc-btn')) score = null;
		};
		const key = (e: KeyboardEvent) => {
			if (e.key === 'Escape') score = null;
		};
		document.addEventListener('pointerdown', down, true);
		document.addEventListener('keydown', key);
		return () => {
			document.removeEventListener('pointerdown', down, true);
			document.removeEventListener('keydown', key);
		};
	});

	const columns: Col<Chip>[] = [
		{ key: 'name', label: 'Chip', kind: 'text', w: 190, get: (c) => c.name },
		{ key: 'score', label: 'Score', kind: 'num', w: 68, right: true, tip: 'Reconstruction confidence, 1-5 (mean of seven aspects); hover for the radar, click to keep it open', get: (c) => c.scorecard?.overall, cell: scoreCell },
		{ key: 'source', label: 'Source', kind: 'text', w: 160, tip: 'Paper the layout is backed by, or the picture it was rebuilt from', get: (c) => citeLabel(c), cellTip: (c) => citeTip(c) || undefined },
		{ key: 'year', label: 'Year', kind: 'num', w: 64, right: true, tip: 'Publication year of the paper', get: (c) => c.citation?.year },
		{ key: 'platform', label: 'Platform', kind: 'enum', w: 80, get: (c) => c.platform },
		{ key: 'die', label: 'Die', unit: 'mm', kind: 'num', w: 78, right: true, tip: 'Die width x height; sorted by area', get: (c) => (c.die_um ? (c.die_um[0] * c.die_um[1]) / 1e6 : undefined), text: dieText, cellTip: (c) => c.die_note },
		{ key: 'cells', label: 'Cells', kind: 'num', w: 56, right: true, tip: 'Cells in the GDS hierarchy', get: (c) => c.counts?.cells },
		{ key: 'components', label: 'Comp.', kind: 'num', w: 58, right: true, tip: 'Components in the LVS manifest', get: (c) => c.counts?.components },
		{ key: 'connections', label: 'Conn.', kind: 'num', w: 58, right: true, tip: 'Connections in the LVS manifest', get: (c) => c.counts?.connections },
		{ key: 'license', label: 'License', kind: 'enum', w: 170, get: (c) => c.rights, cellTip: (c) => c.attribution }
	];
</script>

{#snippet scoreCell(c: Chip)}{#if c.scorecard}<button class="sc-btn" class:on={score?.slug === c.slug} data-tip="" aria-label="Confidence {c.scorecard.overall.toFixed(1)} of 5; hover for the radar, click to keep it open" onpointerenter={(e) => scoreEnter(e, c.slug)} onpointerleave={scoreLeave} onclick={(e) => scoreClick(e, c.slug)}>{c.scorecard.overall.toFixed(1)}</button>{/if}{/snippet}

<svelte:head>
	<link rel="preconnect" href={GDSJAM_ORIGIN} />
	<link rel="preconnect" href="https://huggingface.co" crossorigin="anonymous" />
</svelte:head>

<div class="page" class:closed={!listOpen} class:dragging bind:this={pageEl} style:--list-w="{listW}px">
	{#if listOpen}
		<div class="left">
			<DataTable {columns} rows={chips} rowKey={(c) => c.slug} selected={sel?.slug ?? ''} onselect={select} rowTip={countsTip} empty="No chip yet." />
		</div>
		<!-- svelte-ignore a11y_no_noninteractive_tabindex, a11y_no_noninteractive_element_interactions -->
		<div class="split" role="separator" aria-orientation="vertical" aria-label="Resize chip list" aria-valuenow={Math.round(listW)} tabindex="0" onpointerdown={dragStart} onkeydown={dragKey} ondblclick={toggleList} data-tip="Drag to resize the chip list; double click hides it"></div>
	{/if}
	<section class="view">
		{#if sel}
			{@const href = citeHref(sel)}
			<header class="hd">
				<button class="tog" aria-pressed={listOpen} aria-label={listOpen ? 'Hide chip list' : 'Show chip list'} onclick={toggleList} data-tip={listOpen ? 'Hide the chip list' : 'Show the chip list'}>{listOpen ? '\u2039' : '\u203a'}</button>
				<h1>{sel.name}</h1>
				{#if href}<a {href} target="_blank" rel="noopener" data-tip={citeTip(sel)}>{citeLabel(sel)}{sel.citation?.year ? ` ${sel.citation.year}` : ''}</a>{:else}<span data-tip={citeTip(sel)}>{citeLabel(sel)}</span>{/if}
				<a href={gdsjamUrl(sel, false)} target="_blank" rel="noopener" data-tip="Layout, layers and LVS cross-probe in gdsjam, in a new tab">Open in gdsjam</a>
				{#if sel.components?.length}
					<span class="cmps">atlas components: {#each sel.components as c, i}{i ? ', ' : ''}<a href={link('/components') + '#' + encodeURIComponent(c.id)}>{c.label}</a>{/each}</span>
				{/if}
				<span class="grow"></span>
				<span class="prov" data-tip={provenanceTip(sel)}>provenance</span>
				{#if sel.micrograph}<button class:on={micro} aria-pressed={micro} onclick={toggleMicro} data-tip={sel.micrograph.credit + '\nloads the die picture; wheel zooms, drag pans, double click fits'}>Micrograph</button>{/if}
			</header>
			<div class="stage">
				<img class="pv" src={staticUrl(sel.preview)} width={sel.preview_px[0]} height={sel.preview_px[1]} alt="Layout of the {sel.name}" />
				{#if mounted}
					{#key sel.slug}
						<iframe class="gj" class:shown={loaded} bind:this={frame} src={gdsjamUrl(sel, true)} title="Layout viewer: {sel.name}" onload={onFrameLoad}></iframe>
					{/key}
				{/if}
				{#if microSeen && sel.micrograph}
					{@const m = sel.micrograph}
					<div class="micro" class:off={!micro}>
						{#key sel.slug}<ZoomImage src={staticUrl(m.path)} w={m.px[0]} h={m.px[1]} alt="Die micrograph of the {sel.name}" />{/key}
						<div class="credit">{#if m.url}<a href={m.url} target="_blank" rel="noopener" data-tip={m.locator ?? ''}>{m.credit}</a>{:else}<span data-tip={m.locator ?? ''}>{m.credit}</span>{/if}</div>
					</div>
				{/if}
			</div>
		{/if}
	</section>
</div>

{#if score && scoreChip?.scorecard}
	<!-- svelte-ignore a11y_no_static_element_interactions -->
	<div class="score-pop" bind:this={scorePop} style:left="{score.left}px" style:top="{score.top}px" onpointerenter={scoreClear} onpointerleave={scoreLeave} data-testid="chip-score-pop">
		<div class="sp-name">{scoreChip.name}</div>
		<ScoreRadar card={scoreChip.scorecard} size={310} />
	</div>
{/if}

<style>
	.sc-btn { all: unset; cursor: pointer; padding: 0 2px; font-variant-numeric: tabular-nums; color: var(--ink); }
	.sc-btn:hover, .sc-btn.on { color: var(--accent); }
	.sc-btn:focus-visible { outline: 1px solid var(--accent); }
	.score-pop { position: fixed; z-index: 90; box-sizing: border-box; padding: 6px 8px; background: var(--surface); border: 1px solid var(--line); box-shadow: 0 3px 10px rgba(0, 0, 0, 0.3); border-radius: 0; }
	.sp-name { font-size: 11px; color: var(--ink-3); margin-bottom: 4px; max-width: 310px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
	.page { height: 100%; display: grid; grid-template-columns: minmax(0, var(--list-w)) 5px minmax(0, 1fr); grid-template-rows: minmax(0, 1fr); }
	.page.closed { grid-template-columns: minmax(0, 1fr); }
	.split { cursor: col-resize; background: var(--border); touch-action: none; }
	.split:hover, .split:focus-visible, .dragging .split { background: var(--ink-3); outline: none; }
	.dragging { cursor: col-resize; user-select: none; }
	.dragging .stage { pointer-events: none; }
	.hd .tog { flex: none; min-width: 22px; padding: 0 4px; }
	.left { min-width: 0; min-height: 0; display: flex; flex-direction: column; }
	.left > :global(.scroll) { flex: 1; height: auto; }
	.view { min-width: 0; min-height: 0; display: flex; flex-direction: column; }
	.hd { display: flex; align-items: center; gap: 12px; min-height: 32px; padding: 3px 8px; background: var(--surface); border-bottom: 1px solid var(--border); white-space: nowrap; overflow: hidden; }
	h1 { margin: 0; font-size: 13px; font-weight: 600; }
	.cmps { min-width: 0; overflow: hidden; text-overflow: ellipsis; color: var(--ink-3); }
	.grow { flex: 1; }
	.prov { color: var(--ink-3); cursor: help; }
	.hd button { flex: none; }
	.stage { position: relative; flex: 1; min-height: 0; overflow: hidden; background: #0d0d0d; }
	.pv { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; padding: 12px; }
	.gj { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; opacity: 0; pointer-events: none; transition: opacity 0.15s; }
	.gj.shown { opacity: 1; pointer-events: auto; }
	.micro { position: absolute; inset: 0; z-index: 1; background: #0d0d0d; }
	.micro.off { visibility: hidden; }
	.credit { position: absolute; right: 0; bottom: 0; padding: 1px 6px; font-size: 10px; color: #c3c2b7; background: rgba(13, 13, 13, 0.75); }
	.credit a { color: inherit; }
	@media (max-width: 900px) {
		.page { grid-template-columns: 1fr; grid-template-rows: 30% minmax(0, 1fr); }
		.page.closed { grid-template-rows: minmax(0, 1fr); }
		.split { display: none; }
		.left { border-bottom: 1px solid var(--border); }
		.cmps { display: none; }
	}
</style>
