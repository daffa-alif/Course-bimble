<script>
	/** @type {{ subjects: { subject_name: string, level_name: string, average_score: number, attempts: number }[] }} */
	let { subjects } = $props();

	let hoverIndex = $state(null);

	const rowHeight = 34;
	const barMax = 100;
</script>

<div class="bars">
	{#if subjects.length === 0}
		<p class="empty">Belum ada data per mata pelajaran.</p>
	{:else}
		{#each subjects as s, i (s.subject_name + s.level_name)}
			<div
				class="row"
				onpointerenter={() => (hoverIndex = i)}
				onpointerleave={() => (hoverIndex = null)}
				role="img"
				aria-label={`${s.subject_name}: rata-rata ${s.average_score}`}
			>
				<div class="row-label">
					<span class="subject-name">{s.subject_name}</span>
					<span class="level-name">{s.level_name}</span>
				</div>
				<div class="track">
					<div
						class="fill"
						class:fill-active={hoverIndex === i}
						style={`width: ${(s.average_score / barMax) * 100}%`}
					></div>
				</div>
				<span class="value">{s.average_score}</span>

				{#if hoverIndex === i}
					<div class="tooltip">
						<strong>{s.average_score}</strong>
						<span>rata-rata dari {s.attempts} percobaan</span>
					</div>
				{/if}
			</div>
		{/each}
	{/if}
</div>

<style>
	.bars {
		display: flex;
		flex-direction: column;
		gap: 10px;
	}

	.empty {
		color: var(--color-text-muted);
		font-size: 0.9rem;
		padding: var(--space-3) 0;
	}

	.row {
		position: relative;
		display: grid;
		grid-template-columns: 140px 1fr 36px;
		align-items: center;
		gap: 10px;
	}

	.row-label {
		display: flex;
		flex-direction: column;
		line-height: 1.2;
		overflow: hidden;
	}

	.subject-name {
		font-size: 0.85rem;
		font-weight: 600;
		color: var(--color-text);
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}

	.level-name {
		font-size: 0.72rem;
		color: var(--color-text-muted);
	}

	.track {
		height: 14px;
		border-radius: 4px;
		background: var(--color-selected-bg);
		overflow: hidden;
	}

	.fill {
		height: 100%;
		border-radius: 4px;
		background: var(--color-primary);
		transition:
			width 0.4s ease,
			background 0.15s ease;
	}

	.fill-active {
		background: var(--color-primary-hover);
	}

	.value {
		font-size: 0.8rem;
		font-weight: 700;
		font-variant-numeric: tabular-nums;
		color: var(--color-text);
		text-align: right;
	}

	.tooltip {
		position: absolute;
		left: 140px;
		bottom: 100%;
		transform: translateY(-4px);
		background: var(--color-text);
		color: var(--color-surface);
		padding: 4px 10px;
		border-radius: 6px;
		font-size: 0.78rem;
		white-space: nowrap;
		pointer-events: none;
		display: flex;
		gap: 6px;
		align-items: baseline;
		z-index: 1;
	}

	.tooltip strong {
		font-size: 0.9rem;
	}

	.tooltip span {
		opacity: 0.8;
	}
</style>
