<script>
	let { course } = $props();
</script>

<a class="card course-card" href={`/courses/${course.id}`}>
	<h3>{course.title}</h3>
	<p>{course.description}</p>
	<span class="badge">{course.question_count} soal</span>
</a>

<style>
	.course-card {
		text-decoration: none;
		color: inherit;
		display: block;
		transition: transform 0.1s ease;
	}

	.course-card:hover {
		transform: translateY(-2px);
	}
</style>
