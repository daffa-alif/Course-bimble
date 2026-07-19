<script>
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import ReviewSection from '$lib/components/ReviewSection.svelte';

	let course = $state(null);
	let error = $state('');
	let loading = $state(true);

	onMount(async () => {
		try {
			course = await api.getCourse(page.params.id);
		} catch (err) {
			error = err.message ?? 'Kursus tidak ditemukan.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="container">
	{#if loading}
		<p class="muted">Memuat...</p>
	{:else if error}
		<div class="alert alert-danger">{error}</div>
	{:else if course}
		<span class="badge">{course.level.name} &middot; {course.subject.name}</span>
		<h1>{course.title}</h1>
		<p>{course.description}</p>

		<div class="card">
			<p>Kursus ini berisi <strong>{course.question_count} soal</strong> pilihan ganda lengkap dengan pembahasan.</p>
			{#if auth.isAuthenticated}
				<a class="btn" href={`/quiz/${course.id}`}>Mulai Latihan</a>
			{:else}
				<p class="muted">Masuk terlebih dahulu untuk mulai mengerjakan latihan dan menyimpan hasilmu.</p>
				<a class="btn" href="/login">Masuk untuk Mulai</a>
			{/if}
		</div>

		<ReviewSection courseId={course.id} />
	{/if}
</div>
