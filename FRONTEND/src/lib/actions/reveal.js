/** Lightweight scroll-reveal action: no deps, just IntersectionObserver + a CSS transition. */
export function reveal(node, options = {}) {
	const { delay = 0 } = options;
	node.classList.add('reveal-init');

	const observer = new IntersectionObserver(
		(entries) => {
			for (const entry of entries) {
				if (entry.isIntersecting) {
					setTimeout(() => node.classList.add('reveal-visible'), delay);
					observer.unobserve(node);
				}
			}
		},
		{ threshold: 0.15 }
	);
	observer.observe(node);

	return {
		destroy() {
			observer.disconnect();
		}
	};
}
