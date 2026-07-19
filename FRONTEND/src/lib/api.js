import { auth } from './stores/auth.svelte.js';

const BASE_URL = import.meta.env.VITE_API_BASE_URL;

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

	async getAttempt(attemptId) {
		return request(`/api/attempts/${attemptId}`, { auth: true });
	}
};

export { ApiError };
