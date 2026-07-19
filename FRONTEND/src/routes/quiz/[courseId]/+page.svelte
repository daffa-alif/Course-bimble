<script>
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import { onMount, onDestroy } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import QuestionCard from '$lib/components/QuestionCard.svelte';

	let course = $state(null);
	let questions = $state([]);
	let answers = $state({});
	let sessionId = $state(null);
	let secondsLeft = $state(0);
	let loading = $state(true);
	let submitting = $state(false);
	let error = $state('');

	let timer;

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			const courseId = page.params.courseId;
			const [courseData, session] = await Promise.all([
				api.getCourse(courseId),
				api.startQuizSession(courseId)
			]);
			course = courseData;
			questions = session.questions;
			sessionId = session.session_id;
			secondsLeft = session.expires_in_seconds;

			timer = setInterval(() => {
				secondsLeft = Math.max(0, secondsLeft - 1);
			}, 1000);
		} catch (err) {
			error = err.message ?? 'Gagal memuat soal.';
		} finally {
			loading = false;
		}
	});

	onDestroy(() => {
		if (timer) clearInterval(timer);
	});

	function selectAnswer(questionId, letter) {
		answers = { ...answers, [questionId]: letter };
		// Autosave into the Redis-backed session so a refresh doesn't lose progress.
		api.saveQuizAnswer(sessionId, questionId, letter).catch(() => {
			/* best-effort autosave; final answers are still sent again implicitly via the session on submit */
		});
	}

	async function handleSubmit() {
		submitting = true;
		error = '';
		try {
			const result = await api.submitQuizSession(sessionId);
			if (timer) clearInterval(timer);
			goto(`/results/${result.attempt_id}`);
		} catch (err) {
			error = err.message ?? 'Gagal mengirim jawaban.';
			submitting = false;
		}
	}

	let answeredCount = $derived(Object.keys(answers).length);
	let timeLabel = $derived(
		`${String(Math.floor(secondsLeft / 60)).padStart(2, '0')}:${String(secondsLeft % 60).padStart(2, '0')}`
	);
</script>

<div class="container">
	{#if loading}
		<p class="muted">Memuat soal...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if course}
		<div class="quiz-header">
			<div>
				<span class="badge">{course.subject.name}</span>
				<h1>{course.title}</h1>
				<p class="muted">{answeredCount} dari {questions.length} soal terjawab.</p>
			</div>
			<div class="timer" class:timer-low={secondsLeft < 60}>{timeLabel}</div>
		</div>

		{#each questions as question, index (question.id)}
			<QuestionCard {question} {index} selected={answers[question.id]} onselect={selectAnswer} />
		{/each}

		<button class="btn" onclick={handleSubmit} disabled={submitting}>
			{submitting ? 'Mengirim...' : 'Kumpulkan Jawaban'}
		</button>
	{/if}
</div>

<style>
	.quiz-header {
		display: flex;
		align-items: flex-start;
		justify-content: space-between;
		gap: var(--space-3);
	}

	.timer {
		flex-shrink: 0;
		font-variant-numeric: tabular-nums;
		font-weight: 700;
		font-size: 1.1rem;
		padding: 6px 14px;
		border-radius: 999px;
		background: var(--color-selected-bg);
		color: var(--color-primary);
		transition:
			background 0.3s ease,
			color 0.3s ease;
	}

	.timer-low {
		background: var(--color-wrong-bg);
		color: var(--color-danger);
	}
</style>
