// main.js

import { renderAuthPage } from './pages/Auth.js';
import { renderDoctorDashboard } from './pages/DoctorDashboard.js';
import { renderPatientDashboard } from './pages/PatientDashboard.js';

const appConfig = {
    user: null, // Will hold user obj: { email, role, id }
};

// Extremely simple hash router
async function route() {
    const hash = window.location.hash.slice(1) || '/';
    const appContainer = document.getElementById('app');
    
    // Check Auth State
    const token = localStorage.getItem('token');
    const role = localStorage.getItem('role');

    // If no token and not already on auth, redirect to Auth
    if (!token && hash !== '/auth') {
        window.location.hash = '/auth';
        return;
    }

    // If authenticated and on root or auth, redirect to respective dashboard
    if (token && (hash === '/' || hash === '/auth')) {
        if (role === 'doctor') {
            window.location.hash = '/doctor';
        } else if (role === 'patient') {
            window.location.hash = '/patient';
        } else {
            console.warn("Unknown role", role);
        }
        return;
    }

    // Render Routes
    appContainer.innerHTML = ''; // Clear current view
    
    try {
        if (hash === '/auth') {
            appContainer.appendChild(renderAuthPage());
        } else if (hash === '/doctor' && role === 'doctor') {
            appContainer.appendChild(await renderDoctorDashboard());
        } else if (hash === '/patient' && role === 'patient') {
            appContainer.appendChild(await renderPatientDashboard());
        } else {
            appContainer.innerHTML = `<div class="glass-panel" style="margin: 2rem auto; max-width: 400px; text-align: center;">
                <h2>404 - Not Found</h2>
                <button class="btn btn-primary mt-4" onclick="window.location.hash='/'">Go Home</button>
            </div>`;
        }
    } catch (e) {
        console.error("Routing error:", e);
        appContainer.innerHTML = `<div class="glass-panel" style="margin: 2rem auto; max-width: 400px; text-align: center;">
            <p style="color: var(--danger)">An error occurred rendering the page.</p>
            <button class="btn btn-outline mt-2" onclick="localStorage.clear(); window.location.hash='/auth'">Logout</button>
        </div>`;
    }
}

// Global auth helper
window.logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('role');
    localStorage.removeItem('user_id');
    window.location.hash = '/auth';
};

window.addEventListener('hashchange', route);
window.addEventListener('DOMContentLoaded', route);
