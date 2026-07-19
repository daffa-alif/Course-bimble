<script>
	import { goto } from '$app/navigation';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import StatTile from '$lib/components/StatTile.svelte';
	import ScoreTrendChart from '$lib/components/ScoreTrendChart.svelte';
	import SubjectBarChart from '$lib/components/SubjectBarChart.svelte';

	let stats = $state(null);
	let attempts = $state([]);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			[stats, attempts] = await Promise.all([api.getMyStats(), api.getMyAttempts()]);
		} catch (err) {
			error = err.message ?? 'Gagal memuat statistik.';
		} finally {
			loading = false;
		}
	});

	let trendPoints = $derived(
		stats
			? stats.trend.map((t) => ({
					score: t.score,
					label: `${t.course_title} • ${new Date(t.submitted_at).toLocaleDateString('id-ID', { day: 'numeric', month: 'short' })}`
				}))
			: []
	);
</script>

<div class="container">
	<h1>Perkembangan Belajar</h1>

	{#if loading}
		<p class="muted">Memuat statistik...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if stats && stats.total_attempts === 0}
		<div class="card">
			<p>Kamu belum pernah mengerjakan latihan soal.</p>
			<a class="btn" href="/">Mulai Latihan Pertamamu</a>
		</div>
	{:else if stats}
		<div class="grid grid-cols-2 stat-grid">
			<StatTile label="Total latihan dikerjakan" value={stats.total_attempts} accent />
			<StatTile label="Rata-rata skor" value={stats.average_score} />
			<StatTile label="Skor terbaik" value={stats.best_score} />
			<StatTile label="Rentetan hari belajar" value={`${stats.current_streak_days} hari`} />
		</div>

		<div class="card section">
			<h2>Perkembangan Skor</h2>
			<p class="muted">20 latihan terakhir, urut dari yang paling lama.</p>
			<ScoreTrendChart points={trendPoints} />
		</div>

		<div class="card section">
			<h2>Rata-rata per Mata Pelajaran</h2>
			<p class="muted">Diurutkan dari mata pelajaran yang paling sering dilatih.</p>
			<SubjectBarChart subjects={stats.by_subject} />
		</div>

		<div class="card section">
			<h2>Riwayat Terbaru</h2>
			{#if attempts.length === 0}
				<p class="muted">Belum ada riwayat.</p>
			{:else}
				<div class="attempt-list">
					{#each attempts as attempt (attempt.id)}
						<a class="attempt-row" href={`/results/${attempt.id}`}>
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
	{/if}
</div>

<style>
	.stat-grid {
		margin-bottom: var(--space-4);
	}

	.section {
		margin-bottom: var(--space-4);
	}

	.section h2 {
		margin-bottom: 2px;
	}

	.section .muted {
		margin-bottom: var(--space-3);
	}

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
		border: 1px solid var(--color-border);
		border-radius: var(--radius);
		padding: var(--space-3);
	}

	.attempt-row:hover {
		border-color: var(--color-primary);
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
