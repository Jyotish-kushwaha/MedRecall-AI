// Auth.js
import { apiRequest } from '../api.js';

export function renderAuthPage() {
    const container = document.createElement('div');
    container.className = 'app-layout flex-between animate-fade-in';
    container.style.justifyContent = 'center';
    container.style.alignItems = 'center';
    
    let isLogin = true;

    function renderForm() {
        container.innerHTML = `
            <div class="glass-panel" style="width: 100%; max-width: 480px;">
                <div class="text-center mb-4">
                    <h1 class="text-cyan">MediRecall AI</h1>
                    <p class="text-muted mt-1">${isLogin ? 'Welcome back. Sign in to your account.' : 'Create your account'}</p>
                </div>
                
                <form id="auth-form">
                    ${!isLogin ? `
                        <div class="input-group">
                            <label>Role</label>
                            <select id="role" class="input-field" required>
                                <option value="patient">Patient</option>
                                <option value="doctor">Doctor</option>
                            </select>
                        </div>
                        <div class="input-group">
                            <label>Full Name</label>
                            <input type="text" id="name" class="input-field" placeholder="John Doe" required />
                        </div>
                    ` : ''}
                    
                    <div class="input-group">
                        <label>Email Address</label>
                        <input type="email" id="email" class="input-field" placeholder="you@example.com" required />
                    </div>
                    
                    <div class="input-group">
                        <label>Password</label>
                        <input type="password" id="password" class="input-field" placeholder="••••••••" required />
                    </div>

                    <div id="error-msg" class="text-danger mt-1 mb-2" style="color: var(--danger); font-size: 0.9rem; text-align: center;"></div>

                    <button type="submit" class="btn btn-primary" style="width: 100%;">
                        ${isLogin ? 'Sign In' : 'Create Account'}
                    </button>
                    
                    <div class="text-center mt-4">
                        <a href="javascript:void(0)" id="switch-mode" class="text-muted" style="font-size: 0.9rem;">
                            ${isLogin ? "Don't have an account? Sign up" : "Already have an account? Sign in"}
                        </a>
                    </div>
                </form>
            </div>
        `;

        // Attach events
        container.querySelector('#switch-mode').addEventListener('click', () => {
            isLogin = !isLogin;
            renderForm();
        });

        container.querySelector('#auth-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const email = container.querySelector('#email').value;
            const password = container.querySelector('#password').value;
            const errorDiv = container.querySelector('#error-msg');
            const submitBtn = e.target.querySelector('button[type="submit"]');
            
            errorDiv.textContent = '';
            submitBtn.disabled = true;
            submitBtn.textContent = 'Processing...';

            try {
                if (isLogin) {
                    const data = await apiRequest('/auth/login', {
                        method: 'POST',
                        body: JSON.stringify({ email, password })
                    });
                    
                    // store token and role
                    localStorage.setItem('token', data.access_token);
                    
                    try {
                        const payload = JSON.parse(atob(data.access_token.split('.')[1]));
                        localStorage.setItem('role', payload.role || 'patient'); // fallback
                    } catch (e) {
                         // Default if payload not decipherable
                         localStorage.setItem('role', 'patient');
                    }
                    
                    window.location.hash = '/';
                } else {
                    // Registration
                    const role = container.querySelector('#role').value;
                    const name = container.querySelector('#name').value;
                    
                    await apiRequest('/auth/register', {
                        method: 'POST',
                        body: JSON.stringify({ name, email, password, role })
                    });
                    
                    // Auto switch to login
                    isLogin = true;
                    renderForm();
                    container.querySelector('#error-msg').style.color = 'var(--success)';
                    container.querySelector('#error-msg').textContent = 'Registration successful! Please login.';
                }
            } catch (err) {
                errorDiv.textContent = err.message;
                errorDiv.style.color = 'var(--danger)';
            } finally {
                if (submitBtn) {
                    submitBtn.disabled = false;
                    submitBtn.textContent = isLogin ? 'Sign In' : 'Create Account';
                }
            }
        });
    }

    renderForm();
    return container;
}
