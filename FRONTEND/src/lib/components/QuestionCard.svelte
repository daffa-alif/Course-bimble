<script>
	let { question, index, selected, onselect, result = null } = $props();

	const letters = ['A', 'B', 'C', 'D', 'E'];

	function optionsOf(q) {
		return letters
			.map((letter) => ({ letter, text: q[`option_${letter.toLowerCase()}`] }))
			.filter((o) => o.text !== null && o.text !== undefined);
	}
</script>

<div class="card question-card">
	<p class="question-number">Soal {index + 1}</p>
	<p class="prompt">{question.prompt}</p>

	<div class="options">
		{#each optionsOf(question) as option (option.letter)}
			{@const isSelected = selected === option.letter}
			{@const isCorrect = result && option.letter === result.correct_option}
			{@const isWrongPick = result && isSelected && !result.is_correct}
			<label
				class="option"
				class:selected={isSelected && !result}
				class:correct={isCorrect}
				class:wrong={isWrongPick}
			>
				<input
					type="radio"
					name={`question-${question.id}`}
					checked={isSelected}
					disabled={!!result}
					onchange={() => onselect(question.id, option.letter)}
				/>
				<span class="letter">{option.letter}</span>
				<span>{option.text}</span>
			</label>
		{/each}
	</div>

	{#if result}
		<div class="alert" class:alert-success={result.is_correct} class:alert-danger={!result.is_correct}>
			{result.is_correct ? 'Jawaban benar.' : `Jawaban salah, kunci: ${result.correct_option}.`}
		</div>
		<p class="muted"><strong>Penjelasan:</strong> {result.explanation}</p>
	{/if}
</div>

<style>
	.question-card {
		margin-bottom: var(--space-3);
	}

	.question-number {
		margin: 0;
		font-size: 0.85rem;
		font-weight: 700;
		color: var(--color-primary);
		text-transform: uppercase;
		letter-spacing: 0.04em;
	}

	.prompt {
		color: var(--color-text);
		font-size: 1.05rem;
		white-space: pre-line;
	}

	.options {
		display: flex;
		flex-direction: column;
		gap: var(--space-2);
	}

	.option {
		display: flex;
		align-items: center;
		gap: var(--space-2);
		border: 1px solid var(--color-border);
		border-radius: var(--radius);
		padding: 10px 14px;
		cursor: pointer;
	}

	.option.selected {
		border-color: var(--color-primary);
		background: var(--color-selected-bg);
	}

	.option.correct {
		border-color: var(--color-success);
		background: var(--color-correct-bg);
	}

	.option.wrong {
		border-color: var(--color-danger);
		background: var(--color-wrong-bg);
	}

	.letter {
		display: inline-flex;
		align-items: center;
		justify-content: center;
		width: 24px;
		height: 24px;
		border-radius: 999px;
		background: var(--color-border);
		font-weight: 700;
		font-size: 0.8rem;
		flex-shrink: 0;
	}
</style>
