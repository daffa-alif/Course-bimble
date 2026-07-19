const STORAGE_KEY = 'course_auth';

let token = $state(null);
let user = $state(null);

function persist() {
	if (token) {
		localStorage.setItem(STORAGE_KEY, JSON.stringify({ token, user }));
	} else {
		localStorage.removeItem(STORAGE_KEY);
	}
}

export const auth = {
	get token() {
		return token;
	},
	get user() {
		return user;
	},
	get isAuthenticated() {
		return !!token;
	},
	init() {
		const raw = localStorage.getItem(STORAGE_KEY);
		if (!raw) return;
		try {
			const parsed = JSON.parse(raw);
			token = parsed.token;
			user = parsed.user;
		} catch {
			localStorage.removeItem(STORAGE_KEY);
		}
	},
	login(newToken, newUser) {
		token = newToken;
		user = newUser;
		persist();
	},
	updateUser(newUser) {
		user = newUser;
		persist();
	},
	logout() {
		token = null;
		user = null;
		persist();
	}
};
