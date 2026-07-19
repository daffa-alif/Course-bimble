<script>
	import { goto } from '$app/navigation';
	import { api } from '$lib/api.js';
	import { auth } from '$lib/stores/auth.svelte.js';
	import { reveal } from '$lib/actions/reveal.js';

	let step = $state('pricing'); // 'pricing' | 'checkout' | 'success'
	let submitting = $state(false);
	let error = $state('');

	let cardholderName = $state(auth.user?.full_name ?? '');
	let cardNumber = $state('');
	let expiry = $state('');
	let cvc = $state('');

	const perks = [
		{ icon: '✨', title: 'Learn with AI', text: 'Pembahasan soal dijelaskan langkah demi langkah oleh AI tutor, lengkap dengan animasi interaktif.' },
		{ icon: '📈', title: 'Statistik lanjutan', text: 'Analisis perkembangan belajar yang lebih detail per topik dan per minggu.' },
		{ icon: '📚', title: 'Akses semua buku referensi', text: 'Install dan baca semua buku Kemdikbud tanpa batas, termasuk edisi pengayaan.' },
		{ icon: '🚫', title: 'Bebas iklan', text: 'Pengalaman belajar tanpa gangguan iklan di semua halaman.' }
	];

	function formatCardNumber(value) {
		return value
			.replace(/\D/g, '')
			.slice(0, 16)
			.replace(/(.{4})/g, '$1 ')
			.trim();
	}

	function formatExpiry(value) {
		const digits = value.replace(/\D/g, '').slice(0, 4);
		if (digits.length <= 2) return digits;
		return `${digits.slice(0, 2)}/${digits.slice(2)}`;
	}

	async function handleCheckout(event) {
		event.preventDefault();
		submitting = true;
		error = '';
		try {
			const updatedUser = await api.upgradePlus({
				cardholder_name: cardholderName,
				card_number: cardNumber.replace(/\s/g, ''),
				expiry,
				cvc
			});
			auth.updateUser(updatedUser);
			step = 'success';
		} catch (err) {
			error = err.message ?? 'Pembayaran demo gagal diproses.';
		} finally {
			submitting = false;
		}
	}

	async function handleDowngrade() {
		submitting = true;
		try {
			const updatedUser = await api.downgradePlus();
			auth.updateUser(updatedUser);
		} catch (err) {
			error = err.message ?? 'Gagal membatalkan Plus.';
		} finally {
			submitting = false;
		}
	}
</script>

<div class="mx-auto max-w-3xl px-6 py-16">
	{#if !auth.isAuthenticated}
		<div class="rounded-2xl border border-slate-200 bg-white p-8 text-center dark:border-slate-800 dark:bg-slate-900">
			<p class="text-slate-600 dark:text-slate-400">Masuk dulu untuk upgrade ke Course Plus.</p>
			<a href="/login" class="mt-4 inline-block rounded-full bg-indigo-600 px-6 py-2 font-semibold text-white transition hover:bg-indigo-700">
				Masuk
			</a>
		</div>
	{:else if auth.user?.is_plus && step !== 'success'}
		<div use:reveal class="rounded-2xl border border-indigo-200 bg-indigo-50 p-8 text-center dark:border-indigo-800 dark:bg-indigo-950/40">
			<p class="text-3xl">✨</p>
			<h1 class="mt-2 text-2xl font-extrabold text-slate-900 dark:text-white">Kamu sudah Course Plus</h1>
			<p class="mt-2 text-slate-600 dark:text-slate-400">Semua fitur premium, termasuk Learn with AI, sudah aktif di akunmu.</p>
			<div class="mt-6 flex justify-center gap-3">
				<a href="/ai-tutor" class="rounded-full bg-indigo-600 px-6 py-2.5 font-semibold text-white transition hover:bg-indigo-700">
					Coba Learn with AI →
				</a>
				<button
					onclick={handleDowngrade}
					disabled={submitting}
					class="rounded-full border border-slate-300 px-6 py-2.5 font-semibold text-slate-600 transition hover:bg-slate-100 disabled:opacity-60 dark:border-slate-700 dark:text-slate-300 dark:hover:bg-slate-800"
				>
					Batalkan Plus (Demo)
				</button>
			</div>
		</div>
	{:else if step === 'pricing'}
		<div class="text-center">
			<p use:reveal class="text-sm font-semibold tracking-widest text-indigo-600 uppercase dark:text-indigo-400">Course Plus</p>
			<h1 use:reveal={{ delay: 60 }} class="mt-2 text-3xl font-extrabold text-slate-900 dark:text-white">
				Belajar lebih dalam, dibantu AI
			</h1>
			<p use:reveal={{ delay: 120 }} class="mx-auto mt-2 max-w-md text-slate-600 dark:text-slate-400">
				Prototipe demo — belum ada pembayaran maupun AI sungguhan yang terhubung.
			</p>
		</div>

		<div use:reveal={{ delay: 180 }} class="mx-auto mt-8 max-w-sm rounded-2xl border-2 border-indigo-600 bg-white p-6 text-center shadow-lg dark:bg-slate-900">
			<p class="text-sm font-semibold text-indigo-600 dark:text-indigo-400">Plus</p>
			<p class="mt-1">
				<span class="text-4xl font-extrabold text-slate-900 dark:text-white">Rp29.000</span>
				<span class="text-slate-500 dark:text-slate-400">/bulan</span>
			</p>
			<button
				onclick={() => (step = 'checkout')}
				class="mt-5 w-full rounded-full bg-indigo-600 px-6 py-3 font-semibold text-white shadow-lg shadow-indigo-600/25 transition hover:scale-105 hover:bg-indigo-700 active:scale-95"
			>
				Upgrade Sekarang
			</button>
		</div>

		<div class="mt-10 grid gap-4 sm:grid-cols-2">
			{#each perks as perk, i (perk.title)}
				<div use:reveal={{ delay: i * 80 }} class="flex gap-3 rounded-xl border border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900">
					<span class="text-2xl">{perk.icon}</span>
					<div>
						<p class="font-semibold text-slate-900 dark:text-white">{perk.title}</p>
						<p class="text-sm text-slate-600 dark:text-slate-400">{perk.text}</p>
					</div>
				</div>
			{/each}
		</div>
	{:else if step === 'checkout'}
		<button onclick={() => (step = 'pricing')} class="text-sm font-medium text-indigo-600 hover:underline dark:text-indigo-400">
			← Kembali
		</button>
		<h1 class="mt-3 text-2xl font-extrabold text-slate-900 dark:text-white">Checkout (Demo)</h1>
		<p class="mt-1 text-sm text-slate-500 dark:text-slate-400">
			Form ini hanya simulasi — jangan masukkan data kartu asli. Tidak ada pembayaran sungguhan yang diproses.
		</p>

		{#if error}
			<p class="mt-4 rounded-xl bg-red-50 px-4 py-3 text-red-700 dark:bg-red-950 dark:text-red-300">{error}</p>
		{/if}

		<form onsubmit={handleCheckout} class="mt-6 max-w-sm rounded-2xl border border-slate-200 bg-white p-6 dark:border-slate-800 dark:bg-slate-900">
			<label class="block text-sm font-semibold text-slate-700 dark:text-slate-200" for="cardholder">Nama pemegang kartu</label>
			<input
				id="cardholder"
				bind:value={cardholderName}
				required
				placeholder="Nama Lengkap"
				class="mt-1 mb-4 w-full rounded-lg border border-slate-300 p-2.5 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
			/>

			<label class="block text-sm font-semibold text-slate-700 dark:text-slate-200" for="cardnum">Nomor kartu</label>
			<input
				id="cardnum"
				value={cardNumber}
				oninput={(e) => (cardNumber = formatCardNumber(e.currentTarget.value))}
				required
				placeholder="4242 4242 4242 4242"
				class="mt-1 mb-4 w-full rounded-lg border border-slate-300 p-2.5 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
			/>

			<div class="mb-4 flex gap-3">
				<div class="flex-1">
					<label class="block text-sm font-semibold text-slate-700 dark:text-slate-200" for="expiry">Berlaku hingga</label>
					<input
						id="expiry"
						value={expiry}
						oninput={(e) => (expiry = formatExpiry(e.currentTarget.value))}
						required
						placeholder="MM/YY"
						class="mt-1 w-full rounded-lg border border-slate-300 p-2.5 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
					/>
				</div>
				<div class="flex-1">
					<label class="block text-sm font-semibold text-slate-700 dark:text-slate-200" for="cvc">CVC</label>
					<input
						id="cvc"
						bind:value={cvc}
						maxlength="4"
						required
						placeholder="123"
						class="mt-1 w-full rounded-lg border border-slate-300 p-2.5 text-sm dark:border-slate-700 dark:bg-slate-950 dark:text-white"
					/>
				</div>
			</div>

			<button
				type="submit"
				disabled={submitting}
				class="w-full rounded-full bg-indigo-600 px-6 py-3 font-semibold text-white transition hover:bg-indigo-700 disabled:opacity-60"
			>
				{submitting ? 'Memproses...' : 'Bayar Rp29.000 (Demo)'}
			</button>
		</form>
	{:else if step === 'success'}
		<div use:reveal class="rounded-2xl border border-emerald-200 bg-emerald-50 p-8 text-center dark:border-emerald-900 dark:bg-emerald-950/40">
			<p class="text-4xl">🎉</p>
			<h1 class="mt-2 text-2xl font-extrabold text-slate-900 dark:text-white">Selamat, kamu sekarang Plus!</h1>
			<p class="mt-2 text-slate-600 dark:text-slate-400">Fitur Learn with AI sudah bisa kamu coba sekarang.</p>
			<a
				href="/ai-tutor"
				class="mt-6 inline-block rounded-full bg-indigo-600 px-6 py-2.5 font-semibold text-white transition hover:bg-indigo-700"
			>
				Coba Learn with AI →
			</a>
		</div>
	{/if}
</div>
