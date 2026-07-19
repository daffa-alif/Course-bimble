<script>
	let { label, value, accent = false } = $props();
</script>

<div class="tile" class:accent>
	<p class="value">{value}</p>
	<p class="label">{label}</p>
</div>

<style>
	.tile {
		background: var(--color-surface);
		border: 1px solid var(--color-border);
		border-radius: var(--radius);
		padding: var(--space-3);
		text-align: center;
	}

	.tile.accent {
		border-color: var(--color-primary);
	}

	.value {
		margin: 0;
		font-size: 1.9rem;
		font-weight: 700;
		color: var(--color-text);
	}

	.tile.accent .value {
		color: var(--color-primary);
	}

	.label {
		margin: 4px 0 0 0;
		font-size: 0.8rem;
		color: var(--color-text-muted);
	}
</style>
