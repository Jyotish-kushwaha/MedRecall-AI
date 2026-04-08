// PatientDashboard.js
import { apiRequest } from '../api.js';
import { renderNavigation } from '../components/Navigation.js';

export async function renderPatientDashboard() {
    const container = document.createElement('div');
    container.className = 'app-layout animate-fade-in';
    container.style.flexDirection = 'column';

    // Top Navigation
    container.appendChild(renderNavigation('patient', '/patient'));

    const content = document.createElement('div');
    content.className = 'main-content';

    // Show Loader initially
    content.innerHTML = `<div class="flex-between" style="justify-content: center; margin-top: 4rem;"><div class="loader"></div></div>`;
    container.appendChild(content);

    try {
        // Fetch patient profile, doctor, and prescriptions in parallel
        const [me, myDoctor, myPrescriptions] = await Promise.all([
            apiRequest('/patients/me'),
            apiRequest('/patients/my-doctor').catch(() => null), // might not have a doctor
            apiRequest('/patients/my-prescriptions').catch(() => [])
        ]);

        let prescriptionsHtml = '';
        if (myPrescriptions && myPrescriptions.length > 0) {
            prescriptionsHtml = myPrescriptions.map(p => `
                <div class="glass-panel mb-2" style="padding: 1rem 1.5rem; border-left: 4px solid var(--accent-cyan);">
                    <div class="flex-between">
                        <strong>${p.medicine_name}</strong>
                        <span class="text-muted" style="font-size: 0.8rem;">Dosage: ${p.dosage} | Freq: ${p.frequency}</span>
                    </div>
                </div>
            `).join('');
        } else {
            prescriptionsHtml = `<p class="text-muted">No prescriptions found.</p>`;
        }

        content.innerHTML = `
            <div class="grid-2">
                <!-- Profile & Doctor Info -->
                <div style="display: flex; flex-direction: column; gap: 1.5rem;">
                    <div class="glass-panel">
                        <h3 class="mb-2 text-cyan">My Health Profile</h3>
                        <div class="grid-2 mt-2">
                            <div>
                                <p class="text-muted" style="font-size: 0.9rem;">Email</p>
                                <p>${me.email}</p>
                            </div>
                            <div>
                                <p class="text-muted" style="font-size: 0.9rem;">Status</p>
                                <p class="text-success" style="color: var(--success)">Active</p>
                            </div>
                        </div>
                    </div>

                    ${myDoctor ? `
                    <div class="glass-panel">
                        <h3 class="mb-2 text-teal">My Assigned Doctor</h3>
                        <div class="flex-between">
                            <div>
                                <p><strong>Dr. ${myDoctor.name || myDoctor.email}</strong></p>
                                <p class="text-muted" style="font-size: 0.9rem;">Primary Care Physician</p>
                            </div>
                            <button class="btn btn-outline" style="padding: 0.5rem 1rem;">Contact</button>
                        </div>
                    </div>
                    ` : `
                    <div class="glass-panel">
                        <h3 class="mb-2 text-muted">My Assigned Doctor</h3>
                        <p class="text-muted">No primary care physician assigned yet.</p>
                    </div>
                    `}
                </div>

                <!-- Prescriptions Vertical Timeline -->
                <div class="glass-panel">
                    <h3 class="mb-4 text-cyan">Active Prescriptions</h3>
                    <div class="prescriptions-list">
                        ${prescriptionsHtml}
                    </div>
                </div>
            </div>
        `;
    } catch (err) {
        content.innerHTML = `
            <div class="glass-panel p-4 text-center">
                <h3 style="color: var(--danger)">Error loading dashboard</h3>
                <p class="mt-1">${err.message}</p>
            </div>
        `;
    }

    return container;
}
