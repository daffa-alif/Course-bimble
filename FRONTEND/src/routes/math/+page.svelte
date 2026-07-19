<script>
	import { onMount, onDestroy } from 'svelte';
	import { slide, fly } from 'svelte/transition';
	import { api } from '$lib/api.js';
	import { reveal } from '$lib/actions/reveal.js';
	import { countUp } from '$lib/actions/countUp.js';

	const painPoints = [
		{
			icon: '😵',
			title: 'Baca soal langsung pusing',
			text: 'Rumus udah dihafal, tapi begitu ketemu soal cerita, bingung harus mulai dari mana.'
		},
		{
			icon: '📄',
			title: 'Kunci jawaban doang',
			text: 'LKS atau buku sekolah cuma kasih jawaban akhir — nggak dijelasin kenapa dan gimana caranya.'
		},
		{
			icon: '💸',
			title: 'Bimbel mahal, waktu terbatas',
			text: 'Nggak semua bisa ikut les tambahan, padahal butuh banyak latihan soal buat lancar.'
		},
		{
			icon: '⏰',
			title: 'H-1 ujian baru mulai belajar',
			text: 'Materi kelas 7-12 numpuk, ujian udah di depan mata, bingung harus mulai dari bab mana.'
		}
	];

	const benefits = [
		{ icon: '📐', title: 'Rumus jelas duluan', text: 'Setiap topik dibuka dengan rumus kunci sebelum masuk ke soal, bukan tiba-tiba disuruh ngerjain.' },
		{ icon: '✍️', title: 'Cara pengerjaan step-by-step', text: 'Bukan cuma jawaban akhir — tiap langkah pengerjaan dijabarkan biar kamu ngerti alurnya.' },
		{ icon: '🎓', title: 'Kelas 7 sampai 12', text: 'Materi disusun mengikuti buku Kurikulum Merdeka dari Kemdikbud, sesuai yang diajarkan di sekolah.' },
		{ icon: '🆓', title: '100% gratis diakses', text: 'Nggak ada biaya tersembunyi. Buka, pilih kelas, langsung belajar.' }
	];

	const testimonials = [
		{ name: 'Rani Puspita', text: 'Penjelasannya gampang dipahami, soal-soalnya juga mirip sama yang keluar di UAS kemarin.' },
		{ name: 'Bayu Saputra', text: 'Materinya lengkap, langkah pengerjaannya runtut banget, jadi ngerti bukan cuma hafal.' },
		{ name: 'Dewi Lestari', text: 'Sangat membantu persiapan UTBK, pembahasan logikanya detail dan mudah diikuti.' }
	];

	const faqs = [
		{ q: 'Apakah semua materinya gratis?', a: 'Iya, seluruh materi dan latihan soal di Course bisa diakses gratis, tanpa biaya tersembunyi.' },
		{ q: 'Perlu bikin akun dulu buat baca materi?', a: 'Nggak perlu. Materi dan contoh soal bisa langsung dibaca siapa saja. Akun cuma dibutuhkan kalau kamu mau simpan riwayat latihan soal kuis di bagian Course lainnya.' },
		{ q: 'Materinya sesuai kurikulum sekolah?', a: 'Iya, topik dan urutan babnya disusun mengikuti buku siswa Kurikulum Merdeka terbitan Kemdikbud untuk kelas 7 sampai 12.' },
		{ q: 'Ada latihan buat UTBK juga?', a: 'Ada. Selain materi kelas 7-12 ini, Course juga punya latihan soal khusus subtes UTBK di bagian lain aplikasi.' }
	];

	let openFaq = $state(null);
	function toggleFaq(i) {
		openFaq = openFaq === i ? null : i;
	}

	// Live demo: pull one real worked problem so visitors can try the
	// "reveal the steps" interaction before they commit to anything.
	let demoTopic = $state(null);
	let demoOpen = $state(false);
	onMount(async () => {
		try {
			const topics = await api.getMathTopics('8');
			const pythagoras = topics.find((t) => t.title.includes('Pythagoras')) ?? topics[0];
			demoTopic = await api.getMathTopic(pythagoras.id);
		} catch {
			/* demo is a nice-to-have; page still works without it */
		}
	});

	// Sticky bottom CTA bar once the visitor scrolls past the hero.
	let showStickyBar = $state(false);
	function handleScroll() {
		showStickyBar = window.scrollY > 700;
	}
	onMount(() => {
		window.addEventListener('scroll', handleScroll, { passive: true });
	});
	onDestroy(() => {
		if (typeof window !== 'undefined') window.removeEventListener('scroll', handleScroll);
	});
</script>

<div class="bg-slate-50 dark:bg-slate-950">
	<!-- Attention -->
	<section class="relative overflow-hidden px-6 py-20 text-center sm:py-28">
		<div
			class="absolute inset-0 -z-10 bg-[radial-gradient(circle_at_top,theme(colors.indigo.100),transparent_60%)] dark:bg-[radial-gradient(circle_at_top,theme(colors.indigo.950),transparent_60%)]"
		></div>

		<span
			use:reveal
			class="inline-flex items-center gap-2 rounded-full bg-indigo-100 px-4 py-1.5 text-xs font-semibold text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300"
		>
			🔥 Persiapan UAS &amp; UTBK 2026 makin dekat
		</span>

		<h1
			use:reveal={{ delay: 80 }}
			class="mx-auto mt-5 max-w-3xl text-4xl font-extrabold tracking-tight text-slate-900 sm:text-6xl dark:text-white"
		>
			Matematika Nggak Perlu Bikin Pusing.
		</h1>
		<p use:reveal={{ delay: 160 }} class="mx-auto mt-6 max-w-xl text-lg text-slate-600 dark:text-slate-300">
			Rumus, contoh soal, dan cara pengerjaan langkah demi langkah untuk UAS SMP/SMA sampai UTBK — disusun dari
			buku resmi Kurikulum Merdeka.
		</p>
		<div use:reveal={{ delay: 240 }} class="mt-10 flex flex-col items-center justify-center gap-3 sm:flex-row">
			<a
				href="/math/belajar"
				class="rounded-full bg-indigo-600 px-8 py-3 font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95"
			>
				Mulai Belajar Sekarang
			</a>
			<a
				href="#masalah"
				class="rounded-full px-8 py-3 font-semibold text-slate-700 transition hover:text-indigo-600 dark:text-slate-200 dark:hover:text-indigo-400"
			>
				Kok bisa bantu? ↓
			</a>
		</div>
	</section>

	<!-- Problem / Agitate -->
	<section id="masalah" class="mx-auto max-w-5xl px-6 py-20">
		<div use:reveal class="mx-auto max-w-xl text-center">
			<p class="text-sm font-semibold tracking-widest text-rose-600 uppercase dark:text-rose-400">Rasanya familier?</p>
			<h2 class="mt-2 text-3xl font-bold text-slate-900 dark:text-white">4 alasan matematika kerasa berat</h2>
		</div>
		<div class="mt-12 grid gap-5 sm:grid-cols-2">
			{#each painPoints as point, i (point.title)}
				<div
					use:reveal={{ delay: i * 90 }}
					class="flex gap-4 rounded-2xl border border-rose-100 bg-rose-50/60 p-5 dark:border-rose-950 dark:bg-rose-950/20"
				>
					<span class="text-2xl">{point.icon}</span>
					<div>
						<h3 class="font-semibold text-slate-900 dark:text-white">{point.title}</h3>
						<p class="mt-1 text-sm text-slate-600 dark:text-slate-400">{point.text}</p>
					</div>
				</div>
			{/each}
		</div>
		<p use:reveal class="mx-auto mt-10 max-w-md text-center font-medium text-slate-500 dark:text-slate-400">
			Makanya, Course dibikin buat jadi jalan keluarnya. 👇
		</p>
	</section>

	<!-- Solution / Interest -->
	<section class="bg-white px-6 py-20 dark:bg-slate-900">
		<div class="mx-auto max-w-5xl">
			<h2 use:reveal class="text-center text-3xl font-bold text-slate-900 dark:text-white">
				Semua yang kamu butuhkan buat paham, bukan cuma hafal
			</h2>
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

	<!-- Live demo (tangible Desire) -->
	{#if demoTopic}
		<section class="mx-auto max-w-3xl px-6 py-20">
			<div use:reveal class="text-center">
				<p class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Coba Langsung</p>
				<h2 class="mt-2 text-3xl font-bold text-slate-900 dark:text-white">Ini contoh isinya, bukan cuma janji</h2>
				<p class="mt-2 text-slate-600 dark:text-slate-400">
					Materi {demoTopic.grade.name} · {demoTopic.title}
				</p>
			</div>

			<div use:reveal={{ delay: 100 }} class="mt-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
				<p class="text-xs font-semibold text-slate-400">Soal contoh</p>
				<p class="mt-1 text-slate-800 dark:text-slate-200">{demoTopic.problems[0].prompt}</p>

				<button
					onclick={() => (demoOpen = !demoOpen)}
					class="mt-4 rounded-full bg-indigo-50 px-4 py-1.5 text-sm font-semibold text-indigo-700 transition hover:bg-indigo-100 dark:bg-indigo-950 dark:text-indigo-300 dark:hover:bg-indigo-900"
				>
					{demoOpen ? 'Sembunyikan cara pengerjaan' : 'Coba lihat cara pengerjaan →'}
				</button>

				{#if demoOpen}
					<div transition:slide={{ duration: 250 }} class="mt-4 border-t border-slate-100 pt-4 dark:border-slate-800">
						<ol class="list-decimal space-y-1.5 pl-5 text-sm text-slate-700 dark:text-slate-300">
							{#each demoTopic.problems[0].solution_steps as step (step)}
								<li>{step}</li>
							{/each}
						</ol>
						<p class="mt-4 inline-block rounded-lg bg-emerald-50 px-3 py-1.5 text-sm font-semibold text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300">
							Jawaban: {demoTopic.problems[0].final_answer}
						</p>
					</div>
				{/if}
			</div>
			<p use:reveal={{ delay: 160 }} class="mt-4 text-center text-sm text-slate-500 dark:text-slate-400">
				Dan ini baru 1 dari 50+ soal serupa yang tersedia. 😉
			</p>
		</section>
	{/if}

	<!-- Desire: social proof + stats -->
	<section class="bg-white px-6 py-20 dark:bg-slate-900">
		<div class="mx-auto max-w-5xl">
			<h2 use:reveal class="text-center text-3xl font-bold text-slate-900 dark:text-white">
				Sudah dipakai buat latihan beneran
			</h2>
			<div class="mt-12 grid gap-6 sm:grid-cols-3">
				{#each testimonials as t, i (t.name)}
					<div use:reveal={{ delay: i * 100 }} class="rounded-2xl bg-slate-50 p-6 dark:bg-slate-950">
						<p class="text-sm text-slate-700 italic dark:text-slate-300">"{t.text}"</p>
						<p class="mt-4 text-sm font-semibold text-slate-900 dark:text-white">{t.name}</p>
					</div>
				{/each}
			</div>

			<div use:reveal class="mt-16 grid grid-cols-3 gap-4 text-center">
				<div>
					<p class="text-3xl font-extrabold text-indigo-600 dark:text-indigo-400">
						<span use:countUp={{ end: 6 }}>0</span>
					</p>
					<p class="text-sm text-slate-600 dark:text-slate-400">Jenjang kelas</p>
				</div>
				<div>
					<p class="text-3xl font-extrabold text-indigo-600 dark:text-indigo-400">
						<span use:countUp={{ end: 18 }}>0</span>
					</p>
					<p class="text-sm text-slate-600 dark:text-slate-400">Topik materi</p>
				</div>
				<div>
					<p class="text-3xl font-extrabold text-indigo-600 dark:text-indigo-400">
						<span use:countUp={{ end: 50, suffix: '+' }}>0</span>
					</p>
					<p class="text-sm text-slate-600 dark:text-slate-400">Soal &amp; pembahasan</p>
				</div>
			</div>
		</div>
	</section>

	<!-- FAQ (removes friction before Action) -->
	<section class="mx-auto max-w-2xl px-6 py-20">
		<h2 use:reveal class="text-center text-3xl font-bold text-slate-900 dark:text-white">Masih ragu?</h2>
		<div class="mt-8 flex flex-col gap-3">
			{#each faqs as faq, i (faq.q)}
				<div use:reveal={{ delay: i * 60 }} class="rounded-xl border border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-900">
					<button
						onclick={() => toggleFaq(i)}
						class="flex w-full items-center justify-between px-5 py-4 text-left font-semibold text-slate-900 dark:text-white"
					>
						{faq.q}
						<span class="text-indigo-500 transition {openFaq === i ? 'rotate-45' : ''}">+</span>
					</button>
					{#if openFaq === i}
						<div transition:slide={{ duration: 200 }} class="px-5 pb-4 text-sm text-slate-600 dark:text-slate-400">
							{faq.a}
						</div>
					{/if}
				</div>
			{/each}
		</div>
	</section>

	<!-- Action -->
	<section class="px-6 py-24 text-center">
		<h2 use:reveal class="text-3xl font-bold text-slate-900 dark:text-white">Yuk, mulai dari kelasmu sekarang</h2>
		<p use:reveal={{ delay: 80 }} class="mx-auto mt-3 max-w-md text-slate-600 dark:text-slate-400">
			Pilih kelas 7 sampai 12, dan langsung latihan dengan pembahasan lengkap. Gratis, nggak perlu daftar dulu.
		</p>
		<a
			use:reveal={{ delay: 160 }}
			href="/math/belajar"
			class="mt-8 inline-block rounded-full bg-indigo-600 px-10 py-4 text-lg font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95"
		>
			Mulai Belajar Sekarang →
		</a>
	</section>
</div>

{#if showStickyBar}
	<div
		transition:fly={{ y: 60, duration: 220 }}
		class="fixed inset-x-0 bottom-0 z-40 border-t border-slate-200 bg-white/95 px-6 py-3 shadow-[0_-4px_16px_rgba(0,0,0,0.06)] backdrop-blur dark:border-slate-800 dark:bg-slate-950/95"
	>
		<div class="mx-auto flex max-w-5xl items-center justify-between gap-4">
			<p class="hidden text-sm font-medium text-slate-700 sm:block dark:text-slate-300">
				Siap mulai belajar matematika kelas 7-12?
			</p>
			<a
				href="/math/belajar"
				class="ml-auto rounded-full bg-indigo-600 px-6 py-2.5 text-sm font-semibold text-white transition hover:bg-indigo-700"
			>
				Mulai Belajar Sekarang
			</a>
		</div>
	</div>
{/if}
