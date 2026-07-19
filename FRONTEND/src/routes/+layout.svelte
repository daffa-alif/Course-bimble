<script>
	import './layout.css';
	import '../app.css';
	import favicon from '$lib/assets/favicon.svg';
	import NavBar from '$lib/components/NavBar.svelte';
	import { auth } from '$lib/stores/auth.svelte.js';

	let { children } = $props();

	// Called at component-init time (not inside onMount) so it runs before
	// any child page's onMount checks auth.isAuthenticated -- with ssr=false
	// this always executes client-side, so localStorage is safe to read here.
	auth.init();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<title>Course - Belajar & Latihan Soal</title>
</svelte:head>

<NavBar />
{@render children()}
