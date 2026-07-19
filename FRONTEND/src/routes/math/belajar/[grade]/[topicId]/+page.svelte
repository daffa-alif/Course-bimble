<script>
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { slide } from 'svelte/transition';
	import { api, fileUrl } from '$lib/api.js';
	import { reveal } from '$lib/actions/reveal.js';

	let topic = $state(null);
	let loading = $state(true);
	let error = $state('');
	let openProblemIds = $state(new Set());

	onMount(async () => {
		try {
			topic = await api.getMathTopic(page.params.topicId);
		} catch (err) {
			error = err.message ?? 'Topik tidak ditemukan.';
		} finally {
			loading = false;
		}
	});

	function toggle(problemId) {
		const next = new Set(openProblemIds);
		if (next.has(problemId)) next.delete(problemId);
		else next.add(problemId);
		openProblemIds = next;
	}
</script>

<div class="mx-auto max-w-3xl px-6 py-16">
	{#if loading}
		<p class="text-slate-500">Memuat...</p>
	{:else if error}
		<p class="rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
	{:else if topic}
		<a href={`/math/belajar/${page.params.grade}`} class="text-sm font-medium text-indigo-600 hover:underline dark:text-indigo-400">
			← Topik lain di {topic.grade.name}
		</a>

		<p class="mt-3 text-xs font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">
			{topic.chapter_label}
		</p>
		<h1 class="mt-1 text-3xl font-extrabold text-slate-900 dark:text-white">{topic.title}</h1>
		<p class="mt-3 text-slate-600 dark:text-slate-400">{topic.summary}</p>

		<div use:reveal class="mt-6 rounded-2xl border border-indigo-100 bg-indigo-50 p-5 dark:border-indigo-900 dark:bg-indigo-950/40">
			<p class="text-xs font-bold tracking-wide text-indigo-700 uppercase dark:text-indigo-300">Rumus Kunci</p>
			<pre class="mt-2 font-mono text-sm whitespace-pre-wrap text-indigo-900 dark:text-indigo-200">{topic.formula}</pre>
		</div>

		{#if topic.source_excerpt && topic.book}
			<div use:reveal={{ delay: 60 }} class="mt-6 rounded-2xl border border-slate-200 bg-white p-5 dark:border-slate-800 dark:bg-slate-900">
				<p class="text-xs font-bold tracking-wide text-slate-500 uppercase dark:text-slate-400">Materi dari Buku</p>
				<blockquote class="mt-2 border-l-4 border-indigo-200 pl-4 text-sm leading-relaxed text-slate-700 italic dark:border-indigo-800 dark:text-slate-300">
					{topic.source_excerpt}
				</blockquote>
				<div class="mt-3 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500 dark:text-slate-400">
					<span>{topic.book.title} — {topic.book.author}, {topic.source_page}</span>
					<a
						href={fileUrl(topic.book.file_url)}
						target="_blank"
						rel="noopener noreferrer"
						class="font-semibold text-indigo-600 hover:underline dark:text-indigo-400"
					>
						Baca buku lengkap →
					</a>
				</div>
			</div>
		{/if}

		<h2 class="mt-10 text-xl font-bold text-slate-900 dark:text-white">Contoh Soal &amp; Pembahasan</h2>
		<div class="mt-4 flex flex-col gap-4">
			{#each topic.problems as problem, i (problem.id)}
				{@const isOpen = openProblemIds.has(problem.id)}
				<div use:reveal={{ delay: i * 80 }} class="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900">
					<p class="text-xs font-semibold text-slate-400">Soal {i + 1}</p>
					<p class="mt-1 text-slate-800 dark:text-slate-200">{problem.prompt}</p>

					<button
						onclick={() => toggle(problem.id)}
						class="mt-4 rounded-full bg-slate-100 px-4 py-1.5 text-sm font-semibold text-slate-700 transition hover:bg-indigo-100 hover:text-indigo-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-indigo-950 dark:hover:text-indigo-300"
					>
						{isOpen ? 'Sembunyikan cara pengerjaan' : 'Lihat cara pengerjaan'}
					</button>

					{#if isOpen}
						<div transition:slide={{ duration: 250 }} class="mt-4 border-t border-slate-100 pt-4 dark:border-slate-800">
							<ol class="list-decimal space-y-1.5 pl-5 text-sm text-slate-700 dark:text-slate-300">
								{#each problem.solution_steps as step (step)}
									<li>{step}</li>
								{/each}
							</ol>
							<p class="mt-4 inline-block rounded-lg bg-emerald-50 px-3 py-1.5 text-sm font-semibold text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300">
								Jawaban: {problem.final_answer}
							</p>
						</div>
					{/if}
				</div>
			{/each}
		</div>
	{/if}
</div>
