<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { api, fileUrl } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import { reveal } from '$lib/actions/reveal.js';

	let grades = $state([]);
	let books = $state([]);
	let selectedGrade = $state(null);
	let view = $state('all'); // 'all' | 'mine'
	let loading = $state(true);
	let error = $state('');
	let pendingBookId = $state(null);

	onMount(async () => {
		if (!auth.isAuthenticated) {
			goto('/login');
			return;
		}

		try {
			grades = await api.getMathGrades();
			await loadBooks();
		} catch (err) {
			error = err.message ?? 'Gagal memuat perpustakaan.';
		} finally {
			loading = false;
		}
	});

	async function loadBooks() {
		if (view === 'mine') {
			books = await api.getInstalledBooks();
		} else {
			books = await api.getBooks({ gradeId: selectedGrade?.id });
		}
	}

	async function selectGrade(grade) {
		selectedGrade = grade;
		await loadBooks();
	}

	async function selectView(next) {
		view = next;
		if (next === 'all') selectedGrade = null;
		await loadBooks();
	}

	async function toggleInstall(book) {
		if (!auth.isAuthenticated) return;
		pendingBookId = book.id;
		try {
			if (book.is_installed) {
				await api.uninstallBook(book.id);
			} else {
				await api.installBook(book.id);
			}
			await loadBooks();
		} catch (err) {
			error = err.message ?? 'Gagal memperbarui perpustakaan.';
		} finally {
			pendingBookId = null;
		}
	}
</script>

<div class="mx-auto max-w-5xl px-6 py-16">
	<p class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Perpustakaan</p>
	<h1 class="mt-2 text-3xl font-extrabold text-slate-900 dark:text-white">Buku Referensi</h1>
	<p class="mt-2 text-slate-600 dark:text-slate-400">
		Buku siswa resmi Kurikulum Merdeka dari Kemdikbud. Install ke perpustakaanmu untuk akses cepat.
	</p>

	<div class="mt-6 flex flex-wrap items-center gap-2">
		<button
			onclick={() => selectView('all')}
			class="rounded-full px-4 py-1.5 text-sm font-semibold transition {view === 'all' ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-200'}"
		>
			Semua Buku
		</button>
		{#if auth.isAuthenticated}
			<button
				onclick={() => selectView('mine')}
				class="rounded-full px-4 py-1.5 text-sm font-semibold transition {view === 'mine' ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-200'}"
			>
				Perpustakaan Saya
			</button>
		{/if}

		{#if view === 'all'}
			<span class="mx-2 h-4 w-px bg-slate-300 dark:bg-slate-700"></span>
			<button
				onclick={() => selectGrade(null)}
				class="rounded-full px-3 py-1.5 text-xs font-semibold transition {!selectedGrade ? 'bg-slate-900 text-white dark:bg-white dark:text-slate-900' : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300'}"
			>
				Semua Kelas
			</button>
			{#each grades as grade (grade.id)}
				<button
					onclick={() => selectGrade(grade)}
					class="rounded-full px-3 py-1.5 text-xs font-semibold transition {selectedGrade?.id === grade.id ? 'bg-slate-900 text-white dark:bg-white dark:text-slate-900' : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300'}"
				>
					{grade.name}
				</button>
			{/each}
		{/if}
	</div>

	{#if error}
		<p class="mt-6 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
	{/if}

	{#if loading}
		<p class="mt-8 text-slate-500">Memuat...</p>
	{:else if books.length === 0}
		<p class="mt-8 text-slate-500">
			{view === 'mine' ? 'Belum ada buku yang kamu install.' : 'Tidak ada buku untuk filter ini.'}
		</p>
	{:else}
		<div class="mt-8 grid gap-4 sm:grid-cols-2">
			{#each books as book, i (book.id)}
				<div
					use:reveal={{ delay: i * 40 }}
					class="flex flex-col rounded-2xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900"
				>
					<div class="flex items-start justify-between gap-2">
						<span class="rounded-full bg-indigo-50 px-2.5 py-0.5 text-xs font-semibold text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300">
							{book.grade ? book.grade.name : 'Umum SMA'}
						</span>
						<span class="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-600 dark:bg-slate-800 dark:text-slate-300">
							{book.book_type === 'siswa' ? 'Buku Siswa' : 'Referensi'}
						</span>
					</div>

					<h3 class="mt-3 font-semibold text-slate-900 dark:text-white">{book.title}</h3>
					<p class="mt-1 text-xs text-slate-500 dark:text-slate-400">{book.author}</p>
					<p class="mt-2 flex-1 text-sm text-slate-600 dark:text-slate-400">{book.description}</p>
					<p class="mt-3 text-xs text-slate-400">{book.file_size_mb} MB</p>

					<div class="mt-4 flex items-center gap-2">
						<a
							href={fileUrl(book.file_url)}
							target="_blank"
							rel="noopener noreferrer"
							class="rounded-full bg-slate-100 px-4 py-1.5 text-sm font-semibold text-slate-700 transition hover:bg-slate-200 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700"
						>
							Baca PDF
						</a>
						{#if auth.isAuthenticated}
							<button
								onclick={() => toggleInstall(book)}
								disabled={pendingBookId === book.id}
								class="rounded-full px-4 py-1.5 text-sm font-semibold transition disabled:opacity-60 {book.is_installed
									? 'bg-emerald-50 text-emerald-700 hover:bg-emerald-100 dark:bg-emerald-950 dark:text-emerald-300'
									: 'bg-indigo-600 text-white hover:bg-indigo-700'}"
							>
								{book.is_installed ? '✓ Terinstall' : 'Install'}
							</button>
						{:else}
							<a href="/login" class="rounded-full bg-indigo-600 px-4 py-1.5 text-sm font-semibold text-white transition hover:bg-indigo-700">
								Masuk untuk install
							</a>
						{/if}
					</div>
				</div>
			{/each}
		</div>
	{/if}
</div>
