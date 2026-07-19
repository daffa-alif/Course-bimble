<script>
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import QuestionCard from '$lib/components/QuestionCard.svelte';

	let result = $state(null);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			result = await api.getAttempt(page.params.attemptId);
		} catch (err) {
			error = err.message ?? 'Hasil tidak ditemukan.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="container">
	{#if loading}
		<p class="muted">Memuat hasil...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if result}
		<h1>Hasil Latihan</h1>
		<div class="card score-card">
			<span class="score">{result.score}</span>
			<p class="muted">
				{result.correct_count} dari {result.total_questions} jawaban benar
			</p>
		</div>

		<h2>Pembahasan</h2>
		{#each result.results as answerResult, index (answerResult.question_id)}
			<QuestionCard
				question={{
					id: answerResult.question_id,
					prompt: answerResult.prompt,
					option_a: answerResult.option_a,
					option_b: answerResult.option_b,
					option_c: answerResult.option_c,
					option_d: answerResult.option_d,
					option_e: answerResult.option_e
				}}
				{index}
				selected={answerResult.selected_option}
				result={answerResult}
				onselect={() => {}}
			/>
		{/each}

		<div class="actions">
			<a class="btn btn-secondary" href="/history">Lihat Riwayat</a>
			<a class="btn" href="/">Kembali ke Beranda</a>
		</div>
	{/if}
</div>

<style>
	.score-card {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: var(--space-1);
		margin-bottom: var(--space-4);
	}

	.score {
		font-size: 3rem;
		font-weight: 800;
		color: var(--color-primary);
	}

	.actions {
		display: flex;
		gap: var(--space-2);
		margin-top: var(--space-3);
	}
</style>
