/** Lightweight count-up-on-scroll action: no deps, IntersectionObserver + rAF. */
export function countUp(node, { end = 0, duration = 1200, suffix = '' } = {}) {
	let started = false;

	const observer = new IntersectionObserver(
		(entries) => {
			for (const entry of entries) {
				if (entry.isIntersecting && !started) {
					started = true;
					const startTime = performance.now();

					function tick(now) {
						const progress = Math.min((now - startTime) / duration, 1);
						const eased = 1 - Math.pow(1 - progress, 3);
						node.textContent = Math.round(eased * end) + suffix;
						if (progress < 1) requestAnimationFrame(tick);
					}

					requestAnimationFrame(tick);
					observer.unobserve(node);
				}
			}
		},
		{ threshold: 0.5 }
	);
	observer.observe(node);

	return {
		destroy() {
			observer.disconnect();
		}
	};
}
