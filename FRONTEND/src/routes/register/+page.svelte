<script>
	import { goto } from '$app/navigation';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';

	let fullName = $state('');
	let email = $state('');
	let password = $state('');
	let error = $state('');
	let loading = $state(false);

	async function handleSubmit(event) {
		event.preventDefault();
		error = '';
		loading = true;
		try {
			await api.register(email, password, fullName);
			const token = await api.login(email, password);
			auth.login(token.access_token, null);
			const user = await api.me();
			auth.login(token.access_token, user);
			goto('/');
		} catch (err) {
			error = err.message ?? 'Pendaftaran gagal.';
		} finally {
			loading = false;
		}
	}
</script>

<div class="container narrow">
	<div class="card">
		<h1>Daftar Akun</h1>
		<p>Buat akun baru untuk mulai berlatih soal.</p>

		{#if error}
			<div class="alert alert-danger">{error}</div>
		{/if}

		<form onsubmit={handleSubmit}>
			<div class="field">
				<label for="fullName">Nama Lengkap</label>
				<input id="fullName" type="text" bind:value={fullName} required />
			</div>
			<div class="field">
				<label for="email">Email</label>
				<input id="email" type="email" bind:value={email} required />
			</div>
			<div class="field">
				<label for="password">Kata Sandi</label>
				<input id="password" type="password" bind:value={password} required minlength="8" maxlength="72" />
			</div>
			<button class="btn" type="submit" disabled={loading}>
				{loading ? 'Memproses...' : 'Daftar'}
			</button>
		</form>

		<p class="muted" style="margin-top: var(--space-3);">
			Sudah punya akun? <a href="/login">Masuk di sini</a>
		</p>
	</div>
</div>

<style>
	.narrow {
		max-width: 420px;
	}
</style>
