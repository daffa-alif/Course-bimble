<script>
	import { goto } from '$app/navigation';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';

	let attempts = $state([]);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			attempts = await api.getMyAttempts();
		} catch (err) {
			error = err.message ?? 'Gagal memuat riwayat.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="container">
	<h1>Riwayat Latihan</h1>

	{#if loading}
		<p class="muted">Memuat...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if attempts.length === 0}
		<p class="muted">Kamu belum pernah mengerjakan latihan soal.</p>
	{:else}
		<div class="attempt-list">
			{#each attempts as attempt (attempt.id)}
				<a class="card attempt-row" href={`/results/${attempt.id}`}>
					<div>
						<strong>{attempt.course_title}</strong>
						<p class="muted">{new Date(attempt.submitted_at).toLocaleString('id-ID')}</p>
					</div>
					<div class="score-summary">
						<span class="badge">{attempt.score}</span>
						<span class="muted">{attempt.correct_count}/{attempt.total_questions} benar</span>
					</div>
				</a>
			{/each}
		</div>
	{/if}
</div>

<style>
	.attempt-list {
		display: flex;
		flex-direction: column;
		gap: var(--space-2);
	}

	.attempt-row {
		display: flex;
		align-items: center;
		justify-content: space-between;
		text-decoration: none;
		color: inherit;
	}

	.attempt-row p {
		margin: 0;
	}

	.score-summary {
		display: flex;
		flex-direction: column;
		align-items: flex-end;
		gap: var(--space-1);
	}
</style>
