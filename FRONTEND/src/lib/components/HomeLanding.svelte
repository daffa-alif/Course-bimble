<script>
	import { reveal } from '$lib/actions/reveal.js';

	const painPoints = [
		{ icon: '📚', title: 'Sumber belajar berantakan', text: 'Soal UAS di satu tempat, buku cetak di tempat lain, video penjelasan entah di mana.' },
		{ icon: '📉', title: 'Gak tau progress sendiri', text: 'Udah belajar berbulan-bulan, tapi gak ada gambaran jelas sudah sejauh mana dan di mana yang masih lemah.' },
		{ icon: '🙋', title: 'Bingung sendiri, gak ada yang jelasin', text: 'Baca pembahasan singkat di buku kadang masih belum cukup buat benar-benar paham.' }
	];

	const benefits = [
		{ icon: '📝', title: 'Latihan UAS & UTBK', text: 'Ratusan soal pilihan ganda lengkap dengan pembahasan, dari SD sampai persiapan UTBK.' },
		{ icon: '📖', title: 'Belajar Matematika dari buku asli', text: 'Materi diambil langsung dari buku Kurikulum Merdeka Kemdikbud, bukan rangkuman asal-asalan.' },
		{ icon: '✨', title: 'AI Tutor (Plus)', text: 'Penjelasan cara pengerjaan soal yang interaktif, langkah demi langkah.' },
		{ icon: '📈', title: 'Pantau perkembanganmu', text: 'Dashboard statistik menunjukkan skor rata-rata, tren, dan progress per mata pelajaran.' }
	];
</script>

<div class="bg-slate-50 dark:bg-slate-950">
	<section class="relative overflow-hidden px-6 py-20 text-center sm:py-28">
		<div
			class="absolute inset-0 -z-10 bg-[radial-gradient(circle_at_top,theme(colors.indigo.100),transparent_60%)] dark:bg-[radial-gradient(circle_at_top,theme(colors.indigo.950),transparent_60%)]"
		></div>

		<span
			use:reveal
			class="inline-flex items-center gap-2 rounded-full bg-indigo-100 px-4 py-1.5 text-xs font-semibold text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300"
		>
			🎓 Satu tempat buat semua persiapan ujianmu
		</span>
		<h1 use:reveal={{ delay: 80 }} class="mx-auto mt-5 max-w-2xl text-4xl font-extrabold tracking-tight text-slate-900 sm:text-5xl dark:text-white">
			Belajar, Latihan Soal, dan Pantau Progress — Semua di Course
		</h1>
		<p use:reveal={{ delay: 160 }} class="mx-auto mt-6 max-w-xl text-lg text-slate-600 dark:text-slate-300">
			Persiapan UAS untuk SD, SMP, SMA/MA/SMK, dan UTBK, plus materi Matematika lengkap dari buku resmi Kemdikbud.
		</p>
		<div use:reveal={{ delay: 240 }} class="mt-10 flex flex-col items-center justify-center gap-3 sm:flex-row">
			<a
				href="/register"
				class="rounded-full bg-indigo-600 px-8 py-3 font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95"
			>
				Daftar Gratis
			</a>
			<a
				href="/login"
				class="rounded-full px-8 py-3 font-semibold text-slate-700 transition hover:text-indigo-600 dark:text-slate-200 dark:hover:text-indigo-400"
			>
				Sudah punya akun? Masuk →
			</a>
		</div>
	</section>

	<section class="mx-auto max-w-5xl px-6 py-20">
		<div use:reveal class="mx-auto max-w-xl text-center">
			<p class="text-sm font-semibold tracking-widest text-rose-600 uppercase dark:text-rose-400">Familier?</p>
			<h2 class="mt-2 text-3xl font-bold text-slate-900 dark:text-white">Belajar sendiri itu memang berat</h2>
		</div>
		<div class="mt-12 grid gap-5 sm:grid-cols-3">
			{#each painPoints as point, i (point.title)}
				<div use:reveal={{ delay: i * 90 }} class="flex gap-4 rounded-2xl border border-rose-100 bg-rose-50/60 p-5 dark:border-rose-950 dark:bg-rose-950/20">
					<span class="text-2xl">{point.icon}</span>
					<div>
						<h3 class="font-semibold text-slate-900 dark:text-white">{point.title}</h3>
						<p class="mt-1 text-sm text-slate-600 dark:text-slate-400">{point.text}</p>
					</div>
				</div>
			{/each}
		</div>
	</section>

	<section class="bg-white px-6 py-20 dark:bg-slate-900">
		<div class="mx-auto max-w-5xl">
			<h2 use:reveal class="text-center text-3xl font-bold text-slate-900 dark:text-white">Semuanya sudah disiapkan</h2>
			<div class="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
				{#each benefits as benefit, i (benefit.title)}
					<div
						use:reveal={{ delay: i * 100 }}
						class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-md dark:border-slate-800 dark:bg-slate-950"
					>
						<div class="text-3xl">{benefit.icon}</div>
						<h3 class="mt-3 font-semibold text-slate-900 dark:text-white">{benefit.title}</h3>
						<p class="mt-1 text-sm text-slate-600 dark:text-slate-400">{benefit.text}</p>
					</div>
				{/each}
			</div>
		</div>
	</section>

	<section class="px-6 py-24 text-center">
		<h2 use:reveal class="text-3xl font-bold text-slate-900 dark:text-white">Yuk, mulai belajar hari ini</h2>
		<p use:reveal={{ delay: 80 }} class="mx-auto mt-3 max-w-md text-slate-600 dark:text-slate-400">
			Gratis untuk mulai. Semua materi, latihan soal, buku, dan video butuh akun supaya progressmu tersimpan.
		</p>
		<a
			use:reveal={{ delay: 160 }}
			href="/register"
			class="mt-8 inline-block rounded-full bg-indigo-600 px-10 py-4 text-lg font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95"
		>
			Daftar Gratis Sekarang →
		</a>
	</section>
</div>
