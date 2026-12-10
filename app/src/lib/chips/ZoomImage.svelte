<script lang="ts">
	// A large picture with wheel zoom about the pointer, drag pan and double-click fit. The pixel size is known up front,
	// so the picture is placed before it has loaded and a progressive JPEG fills in where it will stay.
	import { onMount } from 'svelte';

	let { src, w, h, alt }: { src: string; w: number; h: number; alt: string } = $props();

	let box: HTMLDivElement | undefined = $state();
	let s = $state(1);
	let tx = $state(0);
	let ty = $state(0);
	let moved = false;
	let drag = $state<{ x: number; y: number } | null>(null);

	const fitScale = () => (box ? Math.min(box.clientWidth / w, box.clientHeight / h) : 1);
	function fit() {
		if (!box) return;
		s = fitScale();
		tx = (box.clientWidth - w * s) / 2;
		ty = (box.clientHeight - h * s) / 2;
		moved = false;
	}
	function onWheel(e: WheelEvent) {
		if (!box) return;
		e.preventDefault();
		const r = box.getBoundingClientRect();
		const px = e.clientX - r.left;
		const py = e.clientY - r.top;
		const k = Math.exp(-e.deltaY * (e.deltaMode === 1 ? 0.05 : 0.0015));
		const ns = Math.min(Math.max(s * k, fitScale() * 0.5), 2);
		tx = px - ((px - tx) * ns) / s;
		ty = py - ((py - ty) * ns) / s;
		s = ns;
		moved = true;
	}
	function onDown(e: PointerEvent) {
		if (e.button !== 0) return;
		(e.currentTarget as Element).setPointerCapture(e.pointerId);
		drag = { x: e.clientX, y: e.clientY };
	}
	function onMove(e: PointerEvent) {
		if (!drag) return;
		tx += e.clientX - drag.x;
		ty += e.clientY - drag.y;
		drag = { x: e.clientX, y: e.clientY };
		moved = true;
	}
	onMount(() => {
		const el = box!;
		fit();
		el.addEventListener('wheel', onWheel, { passive: false });
		// a resized pane refits until the reader has zoomed or panned
		const ro = new ResizeObserver(() => !moved && fit());
		ro.observe(el);
		return () => {
			el.removeEventListener('wheel', onWheel);
			ro.disconnect();
		};
	});
</script>

<div class="zi" class:drag={!!drag} bind:this={box} onpointerdown={onDown} onpointermove={onMove} onpointerup={() => (drag = null)} onpointercancel={() => (drag = null)} ondblclick={fit} role="presentation">
	<img {src} {alt} width={w} height={h} draggable="false" style:transform="translate({tx}px, {ty}px) scale({s})" />
</div>

<style>
	.zi { position: absolute; inset: 0; overflow: hidden; cursor: grab; touch-action: none; user-select: none; }
	.zi.drag { cursor: grabbing; }
	img { position: absolute; left: 0; top: 0; max-width: none; transform-origin: 0 0; image-rendering: auto; }
</style>
