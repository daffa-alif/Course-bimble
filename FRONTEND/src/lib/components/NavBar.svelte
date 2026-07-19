<script>
	import { auth } from '$lib/stores/auth.svelte.js';
	import { goto } from '$app/navigation';

	function handleLogout() {
		auth.logout();
		goto('/login');
	}
</script>

<nav class="navbar">
	<div class="navbar-inner container">
		<a class="brand" href="/">Course</a>
		<div class="links">
			{#if auth.isAuthenticated}
				<a href="/history">Riwayat</a>
				<span class="muted">{auth.user?.full_name}</span>
				<button class="btn btn-secondary" onclick={handleLogout}>Keluar</button>
			{:else}
				<a href="/login">Masuk</a>
				<a class="btn" href="/register">Daftar</a>
			{/if}
		</div>
	</div>
</nav>

<style>
	.navbar {
		background: var(--color-surface);
		border-bottom: 1px solid var(--color-border);
	}

	.navbar-inner {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding-top: var(--space-3);
		padding-bottom: var(--space-3);
	}

	.brand {
		font-weight: 800;
		font-size: 1.25rem;
		color: var(--color-text);
		text-decoration: none;
	}

	.links {
		display: flex;
		align-items: center;
		gap: var(--space-3);
	}

	.links a {
		text-decoration: none;
		color: var(--color-text);
		font-weight: 500;
	}
</style>
