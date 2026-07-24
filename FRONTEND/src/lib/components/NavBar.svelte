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
		{#if auth.isAuthenticated}
			<a class="brand brand-icon" href="/" aria-label="Beranda">
				<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
					<path
						d="M3 11.5 12 4l9 7.5"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
					<path
						d="M5.5 10v9a1 1 0 0 0 1 1H9a1 1 0 0 0 1-1v-4a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v4a1 1 0 0 0 1 1h2.5a1 1 0 0 0 1-1v-9"
						stroke="currentColor"
						stroke-width="2"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>
				</svg>
			</a>
		{:else}
			<a class="brand" href="/">Course</a>
		{/if}
		<div class="links">
			<a href="/math">Belajar Matematika</a>
			<a href="/math/buku">Perpustakaan</a>
			<a href="/videos">Video</a>
			<a href="/ai-tutor" class="ai-link">AI Tutor ✨</a>
			{#if auth.isAuthenticated}
				<a href="/history">Perkembangan</a>
				{#if auth.user?.is_plus}
					<a href="/plus" class="plus-badge">✨ Plus</a>
				{:else}
					<a href="/plus" class="upgrade-link">Upgrade ke Plus</a>
				{/if}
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
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: var(--space-2) var(--space-3);
		padding-top: var(--space-3);
		padding-bottom: var(--space-3);
	}

	.brand {
		font-weight: 800;
		font-size: 1.25rem;
		color: var(--color-text);
		text-decoration: none;
		flex-shrink: 0;
	}

	.brand-icon {
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: 38px;
		height: 38px;
		border-radius: 10px;
		background: var(--color-selected-bg);
		color: var(--color-primary);
		transition: background 0.15s ease;
	}

	.brand-icon:hover {
		background: var(--color-primary);
		color: white;
	}

	.links {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: var(--space-2) var(--space-3);
	}

	.links a {
		text-decoration: none;
		color: var(--color-text);
		font-weight: 500;
		white-space: nowrap;
	}

	.ai-link {
		color: var(--color-primary);
		font-weight: 700;
	}

	.plus-badge {
		background: linear-gradient(135deg, #6366f1, #8b5cf6);
		color: white;
		padding: 3px 10px;
		border-radius: 999px;
		font-size: 0.8rem;
		font-weight: 700;
	}

	.upgrade-link {
		color: var(--color-primary);
		font-weight: 700;
		font-size: 0.85rem;
		border: 1px solid var(--color-primary);
		border-radius: 999px;
		padding: 3px 10px;
	}

	@media (max-width: 640px) {
		.navbar-inner {
			gap: var(--space-1) var(--space-2);
		}

		.links {
			gap: var(--space-1) var(--space-2);
			font-size: 0.9rem;
		}
	}
</style>
