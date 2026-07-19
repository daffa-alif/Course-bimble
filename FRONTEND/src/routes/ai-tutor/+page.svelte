<script>
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import { reveal } from '$lib/actions/reveal.js';
	import AiChatWalkthrough from '$lib/components/AiChatWalkthrough.svelte';

	let grades = $state([]);
	let topics = $state([]);
	let selectedGrade = $state(null);
	let selectedTopic = $state(null);
	let selectedProblem = $state(null);
	let loading = $state(true);
	let error = $state('');

	let canAccess = $derived(auth.isAuthenticated && auth.user?.is_plus);

	onMount(async () => {
		if (!canAccess) {
			loading = false;
			return;
		}
		try {
			grades = await api.getMathGrades();
		} catch (err) {
			error = err.message ?? 'Gagal memuat data.';
		} finally {
			loading = false;
		}
	});

	async function selectGrade(grade) {
		selectedGrade = grade;
		selectedTopic = null;
		selectedProblem = null;
		topics = await api.getMathTopics(grade.code);
	}

	async function selectTopic(topicSummary) {
		selectedProblem = null;
		selectedTopic = await api.getMathTopic(topicSummary.id);
	}

	function selectProblem(problem) {
		selectedProblem = problem;
	}
</script>

<div class="mx-auto max-w-3xl px-6 py-16">
	{#if !auth.isAuthenticated}
		<div class="rounded-2xl border border-slate-200 bg-white p-8 text-center dark:border-slate-800 dark:bg-slate-900">
			<p class="text-3xl">🤖</p>
			<h1 class="mt-2 text-2xl font-extrabold text-slate-900 dark:text-white">AI Tutor</h1>
			<p class="mt-2 text-slate-600 dark:text-slate-400">Masuk dulu untuk mencoba Learn with AI.</p>
			<a href="/login" class="mt-4 inline-block rounded-full bg-indigo-600 px-6 py-2 font-semibold text-white transition hover:bg-indigo-700">
				Masuk
			</a>
		</div>
	{:else if !auth.user?.is_plus}
		<div use:reveal class="rounded-2xl border border-indigo-200 bg-gradient-to-br from-indigo-50 to-white p-8 text-center dark:border-indigo-900 dark:from-indigo-950/40 dark:to-slate-900">
			<p class="text-3xl">✨</p>
			<h1 class="mt-2 text-2xl font-extrabold text-slate-900 dark:text-white">Learn with AI — Fitur Plus</h1>
			<p class="mx-auto mt-2 max-w-sm text-slate-600 dark:text-slate-400">
				Dapatkan penjelasan cara pengerjaan soal secara interaktif dari AI tutor. Upgrade ke Plus untuk mencobanya.
			</p>
			<a href="/plus" class="mt-6 inline-block rounded-full bg-indigo-600 px-6 py-2.5 font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95">
				Lihat Paket Plus →
			</a>
		</div>
	{:else}
		<p class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Learn with AI</p>
		<h1 class="mt-1 text-3xl font-extrabold text-slate-900 dark:text-white">AI Tutor</h1>
		<p class="mt-2 text-slate-600 dark:text-slate-400">Pilih soal, lalu ikuti penjelasan langkah demi langkah dari AI tutor.</p>
		<p class="mt-2 inline-block rounded-full bg-amber-50 px-3 py-1 text-xs font-semibold text-amber-700 dark:bg-amber-950 dark:text-amber-300">
			🧪 Demo — jawaban AI di bawah masih data contoh, belum terhubung ke model AI sungguhan.
		</p>

		{#if error}
			<p class="mt-4 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
		{/if}

		{#if loading}
			<p class="mt-8 text-slate-500">Memuat...</p>
		{:else}
			<div class="mt-6 flex flex-wrap gap-2">
				{#each grades as grade (grade.id)}
					<button
						onclick={() => selectGrade(grade)}
						class="rounded-full px-3 py-1.5 text-xs font-semibold transition {selectedGrade?.id === grade.id ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300'}"
					>
						{grade.name}
					</button>
				{/each}
			</div>

			{#if topics.length > 0}
				<div class="mt-4 flex flex-wrap gap-2">
					{#each topics as topic (topic.id)}
						<button
							onclick={() => selectTopic(topic)}
							class="rounded-full border px-3 py-1.5 text-xs font-semibold transition {selectedTopic?.id === topic.id ? 'border-indigo-600 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300' : 'border-slate-200 text-slate-600 dark:border-slate-700 dark:text-slate-300'}"
						>
							{topic.title}
						</button>
					{/each}
				</div>
			{/if}

			{#if selectedTopic}
				<div class="mt-4 flex flex-wrap gap-2">
					{#each selectedTopic.problems as problem, i (problem.id)}
						<button
							onclick={() => selectProblem(problem)}
							class="rounded-full px-3 py-1.5 text-xs font-semibold transition {selectedProblem?.id === problem.id ? 'bg-slate-900 text-white dark:bg-white dark:text-slate-900' : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300'}"
						>
							Soal {i + 1}
						</button>
					{/each}
				</div>
			{/if}

			{#if selectedProblem}
				<div class="mt-6 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900">
					<AiChatWalkthrough problem={selectedProblem} />
				</div>
			{:else}
				<p class="mt-10 text-center text-sm text-slate-400">Pilih kelas → topik → soal untuk mulai belajar dengan AI.</p>
			{/if}
		{/if}
	{/if}
</div>
