<script>
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { reveal } from '$lib/actions/reveal.js';

	let topics = $state([]);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		try {
			topics = await api.getMathTopics(page.params.grade);
		} catch (err) {
			error = err.message ?? 'Kelas tidak ditemukan.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="mx-auto max-w-4xl px-6 py-16">
	<a href="/math/belajar" class="text-sm font-medium text-indigo-600 hover:underline dark:text-indigo-400">← Pilih kelas lain</a>
	<h1 class="mt-3 text-3xl font-extrabold text-slate-900 dark:text-white">Kelas {page.params.grade}</h1>
	<p class="mt-2 text-slate-600 dark:text-slate-400">Pilih topik untuk melihat rumus dan contoh soalnya.</p>

	{#if error}
		<p class="mt-6 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
	{/if}

	{#if loading}
		<p class="mt-8 text-slate-500">Memuat...</p>
	{:else}
		<div class="mt-8 flex flex-col gap-3">
			{#each topics as topic, i (topic.id)}
				<a
					use:reveal={{ delay: i * 60 }}
					href={`/math/belajar/${page.params.grade}/${topic.id}`}
					class="flex items-center justify-between rounded-xl border border-slate-200 bg-white px-5 py-4 shadow-sm transition hover:-translate-y-0.5 hover:border-indigo-300 hover:shadow-md dark:border-slate-800 dark:bg-slate-900"
				>
					<div>
						<p class="text-xs font-semibold tracking-wide text-indigo-600 uppercase dark:text-indigo-400">
							{topic.chapter_label}
						</p>
						<p class="mt-1 font-semibold text-slate-900 dark:text-white">{topic.title}</p>
						<p class="mt-1 text-sm text-slate-500 dark:text-slate-400">{topic.summary}</p>
					</div>
					<span class="ml-4 shrink-0 rounded-full bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-600 dark:bg-indigo-950 dark:text-indigo-300">
						{topic.problem_count} soal
					</span>
				</a>
			{/each}
		</div>
	{/if}
</div>
