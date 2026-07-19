<script>
	let { subject, active = false, onselect } = $props();
</script>

<button class="pill" class:active onclick={() => onselect(subject)}>
	{subject.name}
</button>

<style>
	.pill {
		border: 1px solid var(--color-border);
		background: var(--color-surface);
		border-radius: 999px;
		padding: 6px 16px;
		cursor: pointer;
		font: inherit;
		font-weight: 600;
		color: var(--color-text);
	}

	.pill.active {
		background: var(--color-primary);
		border-color: var(--color-primary);
		color: white;
	}
</style>
