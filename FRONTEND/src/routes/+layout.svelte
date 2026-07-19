<script>
	import '../app.css';
	import favicon from '$lib/assets/favicon.svg';
	import NavBar from '$lib/components/NavBar.svelte';
	import { auth } from '$lib/stores/auth.svelte.js';
	import { onMount } from 'svelte';

	let { children } = $props();

	onMount(() => {
		auth.init();
	});
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<title>Course - Belajar & Latihan Soal</title>
</svelte:head>

<NavBar />

{@render children()}
