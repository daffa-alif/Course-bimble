<script>
	/** @type {{ points: { label: string, score: number }[] }} */
	let { points } = $props();

	const width = 640;
	const height = 220;
	const padding = { top: 16, right: 16, bottom: 28, left: 32 };
	const plotW = width - padding.left - padding.right;
	const plotH = height - padding.top - padding.bottom;

	function x(i) {
		if (points.length <= 1) return padding.left + plotW / 2;
		return padding.left + (i / (points.length - 1)) * plotW;
	}
	function y(score) {
		return padding.top + plotH - (score / 100) * plotH;
	}

	let linePath = $derived(points.map((p, i) => `${i === 0 ? 'M' : 'L'} ${x(i)} ${y(p.score)}`).join(' '));
	let areaPath = $derived(
		points.length
			? `${linePath} L ${x(points.length - 1)} ${padding.top + plotH} L ${x(0)} ${padding.top + plotH} Z`
			: ''
	);

	let hoverIndex = $state(null);
	let hovered = $derived(hoverIndex === null ? null : points[hoverIndex]);

	function handleMove(event) {
		if (points.length === 0) return;
		const rect = event.currentTarget.getBoundingClientRect();
		const relX = ((event.clientX - rect.left) / rect.width) * width;
		let nearest = 0;
		let best = Infinity;
		points.forEach((_, i) => {
			const d = Math.abs(x(i) - relX);
			if (d < best) {
				best = d;
				nearest = i;
			}
		});
		hoverIndex = nearest;
	}

	const gridLines = [0, 25, 50, 75, 100];
</script>

<div class="chart-wrap">
	{#if points.length === 0}
		<p class="empty">Belum ada data latihan.</p>
	{:else}
		<svg
			viewBox={`0 0 ${width} ${height}`}
			role="img"
			aria-label="Grafik perkembangan skor dari waktu ke waktu"
			onpointermove={handleMove}
			onpointerleave={() => (hoverIndex = null)}
		>
			{#each gridLines as g (g)}
				<line x1={padding.left} y1={y(g)} x2={width - padding.right} y2={y(g)} class="gridline" />
				<text x={padding.left - 8} y={y(g) + 3} class="axis-label" text-anchor="end">{g}</text>
			{/each}

			<path d={areaPath} class="area" />
			<path d={linePath} class="line" />

			{#if hoverIndex !== null}
				<line x1={x(hoverIndex)} y1={padding.top} x2={x(hoverIndex)} y2={padding.top + plotH} class="crosshair" />
			{/if}

			{#each points as p, i (i)}
				<circle
					cx={x(i)}
					cy={y(p.score)}
					r={i === hoverIndex ? 6 : 4}
					class="marker"
					class:marker-active={i === hoverIndex}
				/>
			{/each}

			{#if points.length > 0}
				<text x={x(points.length - 1)} y={y(points[points.length - 1].score) - 12} class="end-label" text-anchor="end">
					{points[points.length - 1].score}
				</text>
			{/if}
		</svg>

		{#if hovered}
			<div
				class="tooltip"
				style={`left: ${(x(hoverIndex) / width) * 100}%; top: ${(y(hovered.score) / height) * 100}%`}
			>
				<strong>{hovered.score}</strong>
				<span>{hovered.label}</span>
			</div>
		{/if}
	{/if}
</div>

<style>
	.chart-wrap {
		position: relative;
	}

	.empty {
		color: var(--color-text-muted);
		font-size: 0.9rem;
		padding: var(--space-4) 0;
		text-align: center;
	}

	svg {
		width: 100%;
		height: auto;
		overflow: visible;
	}

	.gridline {
		stroke: var(--color-border);
		stroke-width: 1;
	}

	.axis-label {
		fill: var(--color-text-muted);
		font-size: 10px;
	}

	.area {
		fill: var(--color-primary);
		opacity: 0.1;
	}

	.line {
		fill: none;
		stroke: var(--color-primary);
		stroke-width: 2;
		stroke-linecap: round;
		stroke-linejoin: round;
	}

	.crosshair {
		stroke: var(--color-text-muted);
		stroke-width: 1;
		stroke-dasharray: 3 3;
	}

	.marker {
		fill: var(--color-primary);
		stroke: var(--color-surface);
		stroke-width: 2;
		transition: r 0.1s ease;
	}

	.marker-active {
		fill: var(--color-primary-hover);
	}

	.end-label {
		fill: var(--color-text);
		font-size: 12px;
		font-weight: 700;
	}

	.tooltip {
		position: absolute;
		transform: translate(-50%, -130%);
		background: var(--color-text);
		color: var(--color-surface);
		padding: 4px 10px;
		border-radius: 6px;
		font-size: 0.8rem;
		white-space: nowrap;
		pointer-events: none;
		display: flex;
		gap: 6px;
		align-items: baseline;
	}

	.tooltip strong {
		font-size: 0.95rem;
	}

	.tooltip span {
		opacity: 0.8;
	}
</style>
