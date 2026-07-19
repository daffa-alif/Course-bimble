<script>
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { reveal } from '$lib/actions/reveal.js';

	let grades = $state([]);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		try {
			grades = await api.getMathGrades();
		} catch (err) {
			error = err.message ?? 'Gagal memuat data kelas.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="mx-auto max-w-4xl px-6 py-16">
	<p class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Belajar Matematika</p>
	<h1 class="mt-2 text-3xl font-extrabold text-slate-900 dark:text-white">Pilih Kelasmu</h1>
	<p class="mt-2 text-slate-600 dark:text-slate-400">Rumus, soal, dan cara pengerjaan untuk setiap jenjang.</p>

	{#if error}
		<p class="mt-6 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
	{/if}

	{#if loading}
		<p class="mt-8 text-slate-500">Memuat...</p>
	{:else}
		<div class="mt-10 grid grid-cols-2 gap-4 sm:grid-cols-3">
			{#each grades as grade, i (grade.id)}
				<a
					use:reveal={{ delay: i * 60 }}
					href={`/math/belajar/${grade.code}`}
					class="group rounded-2xl border border-slate-200 bg-white p-6 text-center shadow-sm transition hover:-translate-y-1 hover:border-indigo-300 hover:shadow-md dark:border-slate-800 dark:bg-slate-900"
				>
					<span class="text-2xl font-extrabold text-slate-900 group-hover:text-indigo-600 dark:text-white dark:group-hover:text-indigo-400">
						{grade.code}
					</span>
					<p class="mt-1 text-sm text-slate-500 dark:text-slate-400">{grade.name}</p>
				</a>
			{/each}
		</div>
	{/if}
</div>
