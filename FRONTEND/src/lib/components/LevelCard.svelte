<script>
	let { level, active = false, onselect } = $props();
</script>

<button class="level-card" class:active onclick={() => onselect(level)}>
	<strong>{level.name}</strong>
	<span class="muted">{level.description}</span>
</button>

<style>
	.level-card {
		text-align: left;
		background: var(--color-surface);
		border: 1px solid var(--color-border);
		border-radius: var(--radius);
		padding: var(--space-3);
		cursor: pointer;
		display: flex;
		flex-direction: column;
		gap: var(--space-1);
		font: inherit;
		color: inherit;
	}

	.level-card.active {
		border-color: var(--color-primary);
		box-shadow: 0 0 0 2px var(--color-primary) inset;
	}

	.level-card .muted {
		font-size: 0.85rem;
	}
</style>
