<script>
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';

	let error = $state('');

	onMount(async () => {
		const token = page.url.searchParams.get('token');
		if (!token) {
			error = 'Token dari Google tidak ditemukan.';
			return;
		}

		try {
			// Set the token first so the authenticated /auth/me call below can use it.
			auth.login(token, null);
			const user = await api.me();
			auth.login(token, user);
			await goto('/');
		} catch (err) {
			auth.logout();
			error = err.message ?? 'Gagal menyelesaikan masuk dengan Google.';
		}
	});
</script>

<div class="container narrow">
	<div class="card" style="text-align: center;">
		{#if error}
			<div class="alert alert-danger">{error}</div>
			<a class="btn" href="/login">Kembali ke halaman masuk</a>
		{:else}
			<p class="muted">Menyelesaikan proses masuk dengan Google...</p>
		{/if}
	</div>
</div>

<style>
	.narrow {
		max-width: 420px;
	}
</style>
