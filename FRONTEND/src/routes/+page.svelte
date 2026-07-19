<script>
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import LevelCard from '$lib/components/LevelCard.svelte';
	import SubjectPill from '$lib/components/SubjectPill.svelte';
	import CourseCard from '$lib/components/CourseCard.svelte';

	let levels = $state([]);
	let subjects = $state([]);
	let courses = $state([]);
	let selectedLevel = $state(null);
	let selectedSubject = $state(null);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		try {
			levels = await api.getLevels();
			if (levels.length > 0) {
				await selectLevel(levels[0]);
			}
		} catch (err) {
			error = err.message ?? 'Gagal memuat data.';
		} finally {
			loading = false;
		}
	});

	async function selectLevel(level) {
		selectedLevel = level;
		selectedSubject = null;
		subjects = await api.getSubjects(level.id);
		if (subjects.length > 0) {
			await selectSubject(subjects[0]);
		} else {
			courses = [];
		}
	}

	async function selectSubject(subject) {
		selectedSubject = subject;
		courses = await api.getCourses({ subjectId: subject.id });
	}
</script>

<div class="container">
	<h1>Belajar &amp; Latihan Soal</h1>
	<p>Pilih jenjang, mata pelajaran, lalu mulai latihan soal untuk persiapan UAS atau UTBK-mu.</p>

	{#if error}
		<div class="alert alert-danger">{error}</div>
	{/if}

	{#if loading}
		<p class="muted">Memuat...</p>
	{:else}
		<h2>Jenjang</h2>
		<div class="grid grid-cols-2" style="margin-bottom: var(--space-4);">
			{#each levels as level (level.id)}
				<LevelCard {level} active={selectedLevel?.id === level.id} onselect={selectLevel} />
			{/each}
		</div>

		{#if subjects.length > 0}
			<h2>Mata Pelajaran</h2>
			<div class="pills" style="margin-bottom: var(--space-4);">
				{#each subjects as subject (subject.id)}
					<SubjectPill {subject} active={selectedSubject?.id === subject.id} onselect={selectSubject} />
				{/each}
			</div>
		{/if}

		<h2>Kursus</h2>
		{#if courses.length === 0}
			<p class="muted">Belum ada kursus untuk pilihan ini.</p>
		{:else}
			<div class="grid grid-cols-2">
				{#each courses as course (course.id)}
					<CourseCard {course} />
				{/each}
			</div>
		{/if}
	{/if}
</div>

<style>
	.pills {
		display: flex;
		flex-wrap: wrap;
		gap: var(--space-2);
	}
</style>
