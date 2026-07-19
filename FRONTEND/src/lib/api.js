import { auth } from './stores/auth.svelte.js';

const BASE_URL = import.meta.env.VITE_API_BASE_URL;

export function fileUrl(relativeUrl) {
	return `${BASE_URL}${relativeUrl}`;
}

class ApiError extends Error {
	constructor(message, status) {
		super(message);
		this.status = status;
	}
}

async function request(path, { method = 'GET', body, auth: requireAuth = false } = {}) {
	const headers = {};
	if (body) headers['Content-Type'] = 'application/json';
	if (requireAuth && auth.token) headers['Authorization'] = `Bearer ${auth.token}`;

	const res = await fetch(`${BASE_URL}${path}`, {
		method,
		headers,
		body: body ? JSON.stringify(body) : undefined
	});

	if (!res.ok) {
		let detail = res.statusText;
		try {
			const data = await res.json();
			detail = data.detail ?? detail;
		} catch {
			/* response had no JSON body */
		}
		throw new ApiError(detail, res.status);
	}

	if (res.status === 204) return null;
	return res.json();
}

export const api = {
	async register(email, password, fullName) {
		return request('/api/auth/register', {
			method: 'POST',
			body: { email, password, full_name: fullName }
		});
	},

	async login(email, password) {
		// OAuth2PasswordRequestForm expects a form-encoded body, not JSON.
		const form = new URLSearchParams();
		form.set('username', email);
		form.set('password', password);

		const res = await fetch(`${BASE_URL}/api/auth/login`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
			body: form
		});

		if (!res.ok) {
			let detail = 'Login gagal';
			try {
				const data = await res.json();
				detail = data.detail ?? detail;
			} catch {
				/* response had no JSON body */
			}
			throw new ApiError(detail, res.status);
		}

		return res.json();
	},

	async me() {
		return request('/api/auth/me', { auth: true });
	},

	async upgradePlus(checkout) {
		return request('/api/account/upgrade-plus', {
			method: 'POST',
			auth: true,
			body: checkout
		});
	},

	async downgradePlus() {
		return request('/api/account/downgrade-plus', { method: 'POST', auth: true });
	},

	async getLevels() {
		return request('/api/levels');
	},

	async getSubjects(levelId) {
		const query = levelId ? `?level_id=${levelId}` : '';
		return request(`/api/subjects${query}`);
	},

	async getCourses({ levelId, subjectId } = {}) {
		const params = new URLSearchParams();
		if (levelId) params.set('level_id', levelId);
		if (subjectId) params.set('subject_id', subjectId);
		const query = params.toString() ? `?${params.toString()}` : '';
		return request(`/api/courses${query}`);
	},

	async getCourse(courseId) {
		return request(`/api/courses/${courseId}`);
	},

	async getCourseQuestions(courseId) {
		return request(`/api/courses/${courseId}/questions`);
	},

	async submitAttempt(courseId, answers) {
		return request('/api/attempts', {
			method: 'POST',
			auth: true,
			body: { course_id: courseId, answers }
		});
	},

	async getMyAttempts() {
		return request('/api/attempts', { auth: true });
	},

	async getMyStats() {
		return request('/api/attempts/stats', { auth: true });
	},

	async getAttempt(attemptId) {
		return request(`/api/attempts/${attemptId}`, { auth: true });
	},

	// Session-based quiz flow: answers live in Redis while the quiz is in
	// progress (so a page refresh doesn't lose them), then get graded and
	// persisted to MySQL on submit.
	async startQuizSession(courseId) {
		return request('/api/quiz/sessions', {
			method: 'POST',
			auth: true,
			body: { course_id: courseId }
		});
	},

	async getQuizSession(sessionId) {
		return request(`/api/quiz/sessions/${sessionId}`, { auth: true });
	},

	async saveQuizAnswer(sessionId, questionId, selectedOption) {
		return request(`/api/quiz/sessions/${sessionId}/answer`, {
			method: 'PUT',
			auth: true,
			body: { question_id: questionId, selected_option: selectedOption }
		});
	},

	async submitQuizSession(sessionId) {
		return request(`/api/quiz/sessions/${sessionId}/submit`, {
			method: 'POST',
			auth: true
		});
	},

	async getMathGrades() {
		return request('/api/math/grades');
	},

	async getMathTopics(gradeCode) {
		return request(`/api/math/grades/${gradeCode}/topics`);
	},

	async getMathTopic(topicId) {
		return request(`/api/math/topics/${topicId}`);
	},

	async getCmsContent() {
		return request('/api/cms/content');
	},

	async getBooks({ gradeId } = {}) {
		const query = gradeId ? `?grade_id=${gradeId}` : '';
		// Public endpoint, but pass the token when we have one so is_installed
		// reflects the current user instead of always reading as false.
		return request(`/api/books${query}`, { auth: true });
	},

	async getInstalledBooks() {
		return request('/api/books/installed', { auth: true });
	},

	async installBook(bookId) {
		return request(`/api/books/${bookId}/install`, { method: 'POST', auth: true });
	},

	async uninstallBook(bookId) {
		return request(`/api/books/${bookId}/install`, { method: 'DELETE', auth: true });
	},

	async getReviews(courseId) {
		return request(`/api/courses/${courseId}/reviews`);
	},

	async createReview(courseId, rating, comment) {
		return request(`/api/courses/${courseId}/reviews`, {
			method: 'POST',
			auth: true,
			body: { rating, comment }
		});
	}
};

export { ApiError };
