<script>
	import { auth } from '$lib/stores/auth.svelte.js';
	import Dashboard from '$lib/components/Dashboard.svelte';
	import HomeLanding from '$lib/components/HomeLanding.svelte';
</script>

{#if auth.isAuthenticated}
	<Dashboard />
{:else}
	<HomeLanding />
{/if}
