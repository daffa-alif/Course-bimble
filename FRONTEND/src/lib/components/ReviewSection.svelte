<script>
	import { onMount } from 'svelte';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';

	let { courseId } = $props();

	let reviews = $state([]);
	let loading = $state(true);
	let rating = $state(5);
	let comment = $state('');
	let submitting = $state(false);
	let error = $state('');

	onMount(loadReviews);

	async function loadReviews() {
		loading = true;
		try {
			reviews = await api.getReviews(courseId);
		} catch {
			/* non-critical: leave the list empty on failure */
		} finally {
			loading = false;
		}
	}

	async function handleSubmit(event) {
		event.preventDefault();
		submitting = true;
		error = '';
		try {
			await api.createReview(courseId, rating, comment);
			comment = '';
			rating = 5;
			await loadReviews();
		} catch (err) {
			error = err.message ?? 'Gagal mengirim ulasan.';
		} finally {
			submitting = false;
		}
	}

	let average = $derived(
		reviews.length ? (reviews.reduce((sum, r) => sum + r.rating, 0) / reviews.length).toFixed(1) : null
	);
</script>

<section class="mt-8">
	<div class="flex items-baseline gap-2">
		<h2 class="text-lg font-bold text-slate-900 dark:text-white">Ulasan</h2>
		{#if average}
			<span class="text-sm text-slate-500 dark:text-slate-400">⭐ {average} ({reviews.length} ulasan)</span>
		{/if}
	</div>

	{#if loading}
		<p class="mt-3 text-sm text-slate-500">Memuat ulasan...</p>
	{:else if reviews.length === 0}
		<p class="mt-3 text-sm text-slate-500">Belum ada ulasan untuk kursus ini.</p>
	{:else}
		<div class="mt-4 flex flex-col gap-3">
			{#each reviews as review (review.id)}
				<div class="rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
					<div class="flex items-center justify-between">
						<p class="font-semibold text-slate-900 dark:text-white">{review.author_name}</p>
						<span class="text-sm text-amber-500">{'★'.repeat(review.rating)}{'☆'.repeat(5 - review.rating)}</span>
					</div>
					<p class="mt-1 text-sm text-slate-600 dark:text-slate-400">{review.comment}</p>
				</div>
			{/each}
		</div>
	{/if}

	{#if auth.isAuthenticated}
		<form onsubmit={handleSubmit} class="mt-5 rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
			<p class="text-sm font-semibold text-slate-900 dark:text-white">Tulis ulasan</p>
			{#if error}
				<p class="mt-2 text-sm text-red-600 dark:text-red-400">{error}</p>
			{/if}
			<div class="mt-2 flex gap-1">
				{#each [1, 2, 3, 4, 5] as star (star)}
					<button
						type="button"
						onclick={() => (rating = star)}
						class="text-2xl transition hover:scale-110 {star <= rating ? 'text-amber-500' : 'text-slate-300 dark:text-slate-700'}"
						aria-label={`${star} bintang`}
					>
						★
					</button>
				{/each}
			</div>
			<textarea
				bind:value={comment}
				required
				minlength="1"
				placeholder="Ceritakan pengalamanmu mengerjakan kursus ini..."
				class="mt-3 w-full rounded-lg border border-slate-200 p-2 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
				rows="3"
			></textarea>
			<button
				type="submit"
				disabled={submitting}
				class="mt-3 rounded-full bg-indigo-600 px-5 py-2 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:opacity-60"
			>
				{submitting ? 'Mengirim...' : 'Kirim Ulasan'}
			</button>
		</form>
	{/if}
</section>
