<script>
	import { goto } from '$app/navigation';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';

	let email = $state('daffa@gmail.com');
	let password = $state('');
	let error = $state('');
	let loading = $state(false);

	async function handleSubmit(event) {
		event.preventDefault();
		error = '';
		loading = true;
		try {
			const token = await api.login(email, password);
			auth.login(token.access_token, null);
			const user = await api.me();
			auth.login(token.access_token, user);
			await goto('/');
		} catch (err) {
			error = err.message ?? 'Email atau kata sandi salah.';
		} finally {
			loading = false;
		}
	}
</script>

<div class="container narrow">
	<div class="card">
		<h1>Masuk</h1>
		<p>Gunakan akun demo: <strong>daffa@gmail.com</strong> / <strong>1234567890</strong></p>

		{#if error}
			<div class="alert alert-danger">{error}</div>
		{/if}

		<form onsubmit={handleSubmit}>
			<div class="field">
				<label for="email">Email</label>
				<input id="email" type="email" bind:value={email} required />
			</div>
			<div class="field">
				<label for="password">Kata Sandi</label>
				<input id="password" type="password" bind:value={password} required minlength="8" />
			</div>
			<button class="btn" type="submit" disabled={loading}>
				{loading ? 'Memproses...' : 'Masuk'}
			</button>
		</form>

		<p class="muted" style="margin-top: var(--space-3);">
			Belum punya akun? <a href="/register">Daftar di sini</a>
		</p>
	</div>
</div>

<style>
	.narrow {
		max-width: 420px;
	}
</style>
