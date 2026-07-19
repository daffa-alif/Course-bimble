<script>
	/** @type {{ problem: { prompt: string, solution_steps: string[], final_answer: string } }} */
	let { problem } = $props();

	let expanded = $state(new Set());

	function toggle(i) {
		const next = new Set(expanded);
		if (next.has(i)) next.delete(i);
		else next.add(i);
		expanded = next;
	}
</script>

{#key problem}
	<div class="chat">
		<div class="bubble user-bubble">
			<p>{problem.prompt}</p>
		</div>

		<div class="bubble ai-bubble typing-bubble">
			<span class="dot"></span>
			<span class="dot"></span>
			<span class="dot"></span>
		</div>

		<div class="bubble ai-bubble intro-bubble">
			<span class="ai-avatar">✨</span>
			<p>Oke, aku bantu jelaskan langkah demi langkah ya. Arahkan kursor (atau ketuk) ke tiap langkah untuk lihat penjelasannya.</p>
		</div>

		<ol class="steps">
			{#each problem.solution_steps as step, i (i)}
				<li
					class="step-bubble"
					class:expanded={expanded.has(i)}
					style={`--i: ${i}`}
					onclick={() => toggle(i)}
					onkeydown={(e) => e.key === 'Enter' && toggle(i)}
					role="button"
					tabindex="0"
				>
					<div class="step-head">
						<span class="ai-avatar small">🤖</span>
						<span class="step-title">Langkah {i + 1}</span>
						<span class="hint">hover / ketuk</span>
					</div>
					<div class="step-body">
						<div class="step-body-inner">
							<p>{step}</p>
						</div>
					</div>
				</li>
			{/each}
		</ol>

		<div class="bubble ai-bubble answer-bubble" style={`--i: ${problem.solution_steps.length}`}>
			<span class="ai-avatar">✅</span>
			<p><strong>Jawaban akhirnya: {problem.final_answer}</strong></p>
		</div>
	</div>
{/key}

<style>
	.chat {
		display: flex;
		flex-direction: column;
		gap: 12px;
	}

	.bubble {
		max-width: 85%;
		padding: 12px 16px;
		border-radius: 16px;
		opacity: 0;
		animation: bubble-in 0.4s ease forwards;
	}

	.bubble p {
		margin: 0;
		font-size: 0.9rem;
		line-height: 1.5;
	}

	.user-bubble {
		align-self: flex-end;
		background: var(--tutor-user-bg, #4f46e5);
		color: white;
		border-bottom-right-radius: 4px;
		animation-delay: 0s;
	}

	.ai-bubble {
		align-self: flex-start;
		background: var(--tutor-ai-bg, #f1f0fb);
		color: var(--tutor-ai-text, #1b1f2a);
		border-bottom-left-radius: 4px;
		display: flex;
		align-items: flex-start;
		gap: 8px;
	}

	.typing-bubble {
		align-items: center;
		gap: 4px;
		padding: 14px 18px;
		animation:
			bubble-in 0.3s ease forwards,
			bubble-fade-out 0.25s ease forwards 0.9s;
	}

	.dot {
		width: 6px;
		height: 6px;
		border-radius: 50%;
		background: var(--tutor-dot, #9490c9);
		animation: typing-bounce 1.1s infinite ease-in-out;
	}
	.dot:nth-child(2) {
		animation-delay: 0.15s;
	}
	.dot:nth-child(3) {
		animation-delay: 0.3s;
	}

	.intro-bubble {
		animation-delay: 1.1s;
	}

	.ai-avatar {
		font-size: 1.1rem;
		flex-shrink: 0;
	}

	.ai-avatar.small {
		font-size: 0.95rem;
	}

	.steps {
		list-style: none;
		margin: 0;
		padding: 0;
		display: flex;
		flex-direction: column;
		gap: 8px;
	}

	.step-bubble {
		align-self: flex-start;
		max-width: 85%;
		width: 100%;
		background: var(--tutor-ai-bg, #f1f0fb);
		border: 1px solid transparent;
		border-radius: 14px;
		padding: 10px 14px;
		cursor: pointer;
		opacity: 0;
		animation: bubble-in 0.4s ease forwards;
		animation-delay: calc(1.4s + var(--i) * 0.28s);
		transition:
			background 0.2s ease,
			border-color 0.2s ease,
			transform 0.2s ease;
	}

	.step-bubble:hover,
	.step-bubble.expanded,
	.step-bubble:focus-visible {
		background: var(--tutor-ai-bg-hover, #e4e1fb);
		border-color: var(--color-primary);
		transform: translateY(-1px);
	}

	.step-head {
		display: flex;
		align-items: center;
		gap: 8px;
	}

	.step-title {
		font-size: 0.85rem;
		font-weight: 700;
		color: var(--color-primary);
	}

	.hint {
		margin-left: auto;
		font-size: 0.7rem;
		color: var(--tutor-hint, #9490a8);
		opacity: 0.8;
	}

	.step-body {
		display: grid;
		grid-template-rows: 0fr;
		transition: grid-template-rows 0.35s ease;
	}

	.step-bubble:hover .step-body,
	.step-bubble.expanded .step-body,
	.step-bubble:focus-visible .step-body {
		grid-template-rows: 1fr;
	}

	.step-body-inner {
		overflow: hidden;
	}

	.step-body-inner p {
		margin: 8px 0 0 0;
		font-size: 0.88rem;
		line-height: 1.5;
		color: var(--tutor-ai-text, #1b1f2a);
	}

	.answer-bubble {
		animation-delay: calc(1.4s + var(--i) * 0.28s + 0.2s);
		background: var(--tutor-answer-bg, #e7fbf1);
	}

	@keyframes bubble-in {
		from {
			opacity: 0;
			transform: translateY(10px) scale(0.98);
		}
		to {
			opacity: 1;
			transform: translateY(0) scale(1);
		}
	}

	@keyframes bubble-fade-out {
		to {
			opacity: 0;
			height: 0;
			padding: 0;
			margin: 0;
		}
	}

	@keyframes typing-bounce {
		0%,
		60%,
		100% {
			transform: translateY(0);
		}
		30% {
			transform: translateY(-4px);
		}
	}

	@media (prefers-color-scheme: dark) {
		.ai-bubble,
		.step-bubble {
			--tutor-ai-bg: #262b45;
			--tutor-ai-bg-hover: #313876;
			--tutor-ai-text: #e7e9f0;
			--tutor-dot: #7a76c9;
			--tutor-hint: #7b7996;
		}
		.answer-bubble {
			--tutor-answer-bg: #10241a;
		}
	}
</style>
