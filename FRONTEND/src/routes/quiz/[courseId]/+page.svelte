<script>
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import QuestionCard from '$lib/components/QuestionCard.svelte';

	let course = $state(null);
	let questions = $state([]);
	let answers = $state({});
	let loading = $state(true);
	let submitting = $state(false);
	let error = $state('');

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			const courseId = page.params.courseId;
			[course, questions] = await Promise.all([
				api.getCourse(courseId),
				api.getCourseQuestions(courseId)
			]);
		} catch (err) {
			error = err.message ?? 'Gagal memuat soal.';
		} finally {
			loading = false;
		}
	});

	function selectAnswer(questionId, letter) {
		answers = { ...answers, [questionId]: letter };
	}

	async function handleSubmit() {
		submitting = true;
		error = '';
		try {
			const payload = questions.map((q) => ({
				question_id: q.id,
				selected_option: answers[q.id] ?? null
			}));
			const result = await api.submitAttempt(course.id, payload);
			goto(`/results/${result.attempt_id}`);
		} catch (err) {
			error = err.message ?? 'Gagal mengirim jawaban.';
			submitting = false;
		}
	}

	let answeredCount = $derived(Object.keys(answers).length);
</script>

<div class="container">
	{#if loading}
		<p class="muted">Memuat soal...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if course}
		<span class="badge">{course.subject.name}</span>
		<h1>{course.title}</h1>
		<p class="muted">{answeredCount} dari {questions.length} soal terjawab.</p>

		{#each questions as question, index (question.id)}
			<QuestionCard {question} {index} selected={answers[question.id]} onselect={selectAnswer} />
		{/each}

		<button class="btn" onclick={handleSubmit} disabled={submitting}>
			{submitting ? 'Mengirim...' : 'Kumpulkan Jawaban'}
		</button>
	{/if}
</div>
