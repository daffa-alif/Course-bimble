<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import { reveal } from '$lib/actions/reveal.js';

	let items = $state([]);
	let loading = $state(true);
	let error = $state('');

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			items = await api.getCmsContent();
		} catch (err) {
			error = err.message ?? 'Gagal memuat video.';
		} finally {
			loading = false;
		}
	});
</script>

<div class="mx-auto max-w-4xl px-6 py-16">
	<p class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Video Belajar</p>
	<h1 class="mt-2 text-3xl font-extrabold text-slate-900 dark:text-white">Koleksi Video</h1>
	<p class="mt-2 text-slate-600 dark:text-slate-400">
		Dikelola lewat CMS admin. File video akan menyusul — slotnya sudah disiapkan.
	</p>

	{#if error}
		<p class="mt-6 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
	{/if}

	{#if loading}
		<p class="mt-8 text-slate-500">Memuat...</p>
	{:else if items.length === 0}
		<p class="mt-8 text-slate-500">Belum ada video yang dipublikasikan.</p>
	{:else}
		<div class="mt-8 grid gap-5 sm:grid-cols-2">
			{#each items as item, i (item.id)}
				<div
					use:reveal={{ delay: i * 70 }}
					class="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-900"
				>
					<div class="flex aspect-video items-center justify-center bg-slate-100 dark:bg-slate-800">
						<div class="text-center text-slate-400 dark:text-slate-500">
							<span class="text-3xl">🎬</span>
							<p class="mt-1 text-xs">Video belum tersedia</p>
						</div>
					</div>
					<div class="p-4">
						<p class="font-semibold text-slate-900 dark:text-white">{item.title}</p>
						<p class="mt-1 text-sm text-slate-600 dark:text-slate-400">{item.description}</p>
					</div>
				</div>
			{/each}
		</div>
	{/if}
</div>
