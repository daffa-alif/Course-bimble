<script>
	import { goto } from '$app/navigation';
	import { api, fileUrl } from '$lib/api.js';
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

		<div class="divider"><span>atau</span></div>

		<a class="btn btn-google" href={fileUrl('/api/auth/google/login')}>
			<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true">
				<path fill="#4285F4" d="M17.64 9.2c0-.64-.06-1.25-.16-1.84H9v3.48h4.84a4.14 4.14 0 0 1-1.8 2.72v2.26h2.9c1.7-1.57 2.68-3.88 2.68-6.62z" />
				<path fill="#34A853" d="M9 18c2.43 0 4.47-.8 5.96-2.18l-2.9-2.26c-.8.54-1.84.86-3.06.86-2.35 0-4.34-1.59-5.05-3.72H.98v2.33A9 9 0 0 0 9 18z" />
				<path fill="#FBBC05" d="M3.95 10.7A5.4 5.4 0 0 1 3.66 9c0-.59.1-1.16.29-1.7V4.97H.98A9 9 0 0 0 0 9c0 1.45.35 2.83.98 4.03l2.97-2.33z" />
				<path fill="#EA4335" d="M9 3.58c1.32 0 2.51.45 3.44 1.35l2.58-2.58C13.46.89 11.43 0 9 0A9 9 0 0 0 .98 4.97l2.97 2.33C4.66 5.17 6.65 3.58 9 3.58z" />
			</svg>
			Daftar dengan Google
		</a>

		<p class="muted" style="margin-top: var(--space-3);">
			Sudah punya akun? <a href="/login">Masuk di sini</a>
		</p>
	</div>
</div>

<style>
	.narrow {
		max-width: 420px;
	}

	.divider {
		display: flex;
		align-items: center;
		gap: var(--space-2);
		margin: var(--space-3) 0;
		color: var(--color-text-muted);
		font-size: 0.85rem;
	}

	.divider::before,
	.divider::after {
		content: '';
		flex: 1;
		height: 1px;
		background: var(--color-border);
	}

	.btn-google {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 10px;
		width: 100%;
		background: var(--color-surface);
		color: var(--color-text);
		border: 1px solid var(--color-border);
		box-sizing: border-box;
	}

	.btn-google:hover {
		background: var(--color-bg);
	}
</style>
