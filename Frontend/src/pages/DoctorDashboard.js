// DoctorDashboard.js
import { apiRequest } from '../api.js';
import { renderNavigation } from '../components/Navigation.js';
import { renderChatAssistant } from '../components/ChatAssistant.js';

export async function renderDoctorDashboard() {
    const container = document.createElement('div');
    container.className = 'app-layout animate-fade-in';
    container.style.flexDirection = 'column';

    // Top Navigation
    container.appendChild(renderNavigation('doctor', '/doctor'));

    const content = document.createElement('div');
    content.className = 'main-content';
    container.appendChild(content);

    // Initial load state
    content.innerHTML = `<div class="flex-between" style="justify-content: center; margin-top: 4rem;"><div class="loader"></div></div>`;

    let patients = [];

    async function loadData() {
        try {
            patients = await apiRequest('/doctor/patients');
            renderView();
        } catch (err) {
            content.innerHTML = `
                <div class="glass-panel p-4 text-center">
                    <h3 style="color: var(--danger)">Error loading patients</h3>
                    <p class="mt-1">${err.message}</p>
                </div>
            `;
        }
    }

    function renderView() {
        // Layout: Left column (Patients List), Right column (RAG Assistant + Quick Actions)
        
        let patientsHtml = '';
        if (patients.length === 0) {
            patientsHtml = `<p class="text-muted text-center" style="padding: 2rem 0;">No patients found. Add one above.</p>`;
        } else {
            patientsHtml = patients.map(p => `
                <div class="glass-panel mb-2" style="padding: 1rem; cursor: pointer; transition: background 0.2s; border-left: 4px solid var(--accent-cyan);">
                    <div class="flex-between">
                        <div>
                            <p style="font-weight: 500;">${p.name}</p>
                            <p class="text-muted" style="font-size: 0.8rem;">Email: ${p.email || 'N/A'}</p>
                        </div>
                        <div>
                            <button class="btn btn-primary" style="padding: 0.3rem 0.6rem; font-size: 0.8rem; margin-right: 0.5rem;" onclick="window.openAddVisit(${p.id}, '${p.name}')">+ Visit</button>
                            <button class="btn btn-outline" style="padding: 0.3rem 0.6rem; font-size: 0.8rem;" onclick="window.ingestRAG(${p.id})">Ingest RAG</button>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        content.innerHTML = `
            <div class="grid-2">
                <!-- Left: Patients Management -->
                <div style="display: flex; flex-direction: column; gap: 1.5rem;">
                    
                    <div class="glass-panel">
                        <div class="flex-between mb-4">
                            <h3 class="text-cyan">My Patients</h3>
                            <button id="add-patient-btn" class="btn btn-primary" style="padding: 0.5rem 1rem;">+ Add Patient</button>
                        </div>
                        
                        <!-- Add Patient Modal/Form (Hidden by default) -->
                        <div id="add-patient-form-container" style="display: none; margin-bottom: 2rem; background: rgba(15,23,42,0.03); padding: 1.5rem; border-radius: 8px;">
                            <h4 class="mb-2">Register New Patient Account</h4>
                            <form id="add-patient-form">
                                <div class="grid-2" style="gap: 1rem;">
                                    <div class="input-group">
                                        <label>Full Name</label>
                                        <input type="text" id="pat-name" class="input-field" required />
                                    </div>
                                    <div class="input-group">
                                        <label>Email</label>
                                        <input type="email" id="pat-email" class="input-field" required />
                                    </div>
                                    <div class="input-group">
                                        <label>Phone</label>
                                        <input type="text" id="pat-phone" class="input-field" required />
                                    </div>
                                    <div class="input-group">
                                        <label>Temporary Password</label>
                                        <input type="password" id="pat-password" class="input-field" required />
                                    </div>
                                </div>
                                <div class="input-group">
                                    <label>Address</label>
                                    <input type="text" id="pat-address" class="input-field" required />
                                </div>
                                
                                <div class="flex-between">
                                    <button type="button" id="cancel-add-patient" class="btn btn-outline">Cancel</button>
                                    <button type="submit" class="btn btn-primary">Create Patient</button>
                                </div>
                            </form>
                        </div>

                        <!-- Add Visit Modal (Hidden by default) -->
                        <div id="add-visit-form-container" style="display: none; margin-bottom: 2rem; background: rgba(15,23,42,0.03); padding: 1.5rem; border-radius: 8px; border-left: 4px solid var(--success);">
                            <h4 class="mb-2">Log Visit <span id="visit-patient-name" class="text-teal"></span></h4>
                            <form id="add-visit-form">
                                <input type="hidden" id="visit-patient-id" />
                                
                                <div class="grid-2" style="gap: 1rem;">
                                    <div class="input-group">
                                        <label>Date</label>
                                        <input type="date" id="visit-date" class="input-field" required />
                                    </div>
                                    <div class="input-group">
                                        <label>Diagnosis</label>
                                        <input type="text" id="visit-diagnosis" class="input-field" placeholder="e.g. Viral Fever" />
                                    </div>
                                </div>
                                <div class="input-group">
                                    <label>Symptoms</label>
                                    <input type="text" id="visit-symptoms" class="input-field" placeholder="e.g. Cough, sore throat" />
                                </div>
                                
                                <!-- Prescriptions Dynamic Form -->
                                <div class="flex-between mb-2 mt-2">
                                    <h5>Prescribe Medication</h5>
                                    <button type="button" id="add-rx-row" class="btn btn-outline" style="padding: 0.2rem 0.5rem; font-size: 0.8rem;">+ Add Medicine</button>
                                </div>
                                
                                <div id="prescription-container" style="display: flex; flex-direction: column; gap: 0.5rem;">
                                    <!-- First default row -->
                                    <div class="grid-3 rx-row" style="gap: 0.5rem; align-items: end;">
                                        <div class="input-group" style="margin-bottom: 0;">
                                            <label>Medicine</label>
                                            <input type="text" class="input-field rx-name" placeholder="Paracetamol" />
                                        </div>
                                        <div class="input-group" style="margin-bottom: 0;">
                                            <label>Dosage</label>
                                            <input type="text" class="input-field rx-dose" placeholder="500mg" />
                                        </div>
                                        <div class="input-group" style="margin-bottom: 0; position: relative;">
                                            <label>Frequency</label>
                                            <input type="text" class="input-field rx-freq" placeholder="1-0-1" />
                                        </div>
                                    </div>
                                </div>
                                <p class="text-muted" style="font-size: 0.8rem; margin-top: 0.5rem;">(Leave blank if no medication is prescribed)</p>

                                <div class="flex-between mt-4">
                                    <button type="button" id="cancel-add-visit" class="btn btn-outline">Cancel</button>
                                    <button type="submit" class="btn btn-primary" style="background: var(--success); color: white;">Save Visit</button>
                                </div>
                            </form>
                        </div>

                        <div class="patients-list" id="patients-scroll-list" style="max-height: 500px; overflow-y: auto; padding-right: 0.5rem;">
                            ${patientsHtml}
                        </div>
                    </div>
                </div>

                <!-- Right: Chat Assistant -->
                <div id="assistant-container">
                    <!-- ChatAssistant injected here -->
                </div>
            </div>
        `;

        // Inject Chat Assistant
        const assistantContainer = content.querySelector('#assistant-container');
        assistantContainer.appendChild(renderChatAssistant(patients));

        // Event Listeners for adding patient
        const addPatBtn = content.querySelector('#add-patient-btn');
        const patFormContainer = content.querySelector('#add-patient-form-container');
        const patForm = content.querySelector('#add-patient-form');
        const cancelPatBtn = content.querySelector('#cancel-add-patient');

        addPatBtn.addEventListener('click', () => {
            patFormContainer.style.display = 'block';
            addPatBtn.style.display = 'none';
        });

        cancelPatBtn.addEventListener('click', () => {
            patFormContainer.style.display = 'none';
            addPatBtn.style.display = 'inline-flex';
        });

        patForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const submitBtn = e.target.querySelector('button[type="submit"]');
            submitBtn.disabled = true;

            const name = content.querySelector('#pat-name').value;
            const email = content.querySelector('#pat-email').value;
            const phone = content.querySelector('#pat-phone').value;
            const address = content.querySelector('#pat-address').value;
            const password = content.querySelector('#pat-password').value;

            try {
                await apiRequest(`/doctor/patients/add`, { 
                    method: 'POST',
                    body: JSON.stringify({ name, email, phone, address, password })
                });
                await loadData();
            } catch (err) {
                alert('Add patient failed: ' + err.message);
            } finally {
                submitBtn.disabled = false;
            }
        });

        // Event Listeners for Adding Visit
        const visitFormContainer = content.querySelector('#add-visit-form-container');
        const visitForm = content.querySelector('#add-visit-form');
        const cancelVisitBtn = content.querySelector('#cancel-add-visit');
        
        // Handle Dynamic Prescription Rows
        const rxContainer = content.querySelector('#prescription-container');
        const addRxBtn = content.querySelector('#add-rx-row');
        
        addRxBtn.addEventListener('click', () => {
            const row = document.createElement('div');
            row.className = 'grid-3 rx-row animate-fade-in';
            row.style.gap = '0.5rem';
            row.style.alignItems = 'end';
            row.innerHTML = `
                <div class="input-group" style="margin-bottom: 0;">
                    <input type="text" class="input-field rx-name" placeholder="Medicine Name" />
                </div>
                <div class="input-group" style="margin-bottom: 0;">
                    <input type="text" class="input-field rx-dose" placeholder="Dosage" />
                </div>
                <div class="input-group" style="margin-bottom: 0; position: relative;">
                    <input type="text" class="input-field rx-freq" placeholder="Frequency" />
                    <button type="button" class="btn text-danger" onclick="this.closest('.rx-row').remove()" style="position: absolute; right: -40px; top: 5px; padding: 0.2rem; background: transparent; border: none; font-size: 1.2rem; cursor: pointer; color: var(--danger);">&times;</button>
                </div>
            `;
            rxContainer.appendChild(row);
        });

        window.openAddVisit = (patientId, patientName) => {
            visitFormContainer.style.display = 'block';
            content.querySelector('#visit-patient-name').textContent = `for ${patientName}`;
            content.querySelector('#visit-patient-id').value = patientId;
            content.querySelector('#visit-date').value = new Date().toISOString().split('T')[0]; // Current Date
            // hide Add Patient modal if open
            patFormContainer.style.display = 'none';
            addPatBtn.style.display = 'inline-flex';
            
            // Scroll to visit form
            visitFormContainer.scrollIntoView({ behavior: "smooth" });
        };

        cancelVisitBtn.addEventListener('click', () => {
            visitFormContainer.style.display = 'none';
        });

        visitForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const submitBtn = e.target.querySelector('button[type="submit"]');
            submitBtn.disabled = true;

            const patient_id = parseInt(content.querySelector('#visit-patient-id').value);
            const date = content.querySelector('#visit-date').value;
            const symptoms = content.querySelector('#visit-symptoms').value;
            const diagnosis = content.querySelector('#visit-diagnosis').value;
            
            // Build dynamic prescriptions array
            const prescriptions = [];
            const rxRows = content.querySelectorAll('.rx-row');
            
            rxRows.forEach(row => {
                const rxName = row.querySelector('.rx-name').value.trim();
                const rxDose = row.querySelector('.rx-dose').value.trim();
                const rxFreq = row.querySelector('.rx-freq').value.trim();
                
                // Only add if at least medicine name is provided
                if (rxName) {
                    prescriptions.push({
                        medicine_name: rxName,
                        dosage: rxDose || "",
                        frequency: rxFreq || "",
                        instructions: ""
                    });
                }
            });

            try {
                await apiRequest(`/doctor/visits/add`, { 
                    method: 'POST',
                    body: JSON.stringify({ patient_id, date, symptoms, diagnosis, notes: "", prescriptions })
                });
                alert('Visit saved successfully! Background ingestion started.');
                visitFormContainer.style.display = 'none';
                visitForm.reset();
            } catch (err) {
                alert('Add visit failed: ' + err.message);
            } finally {
                submitBtn.disabled = false;
            }
        });
    }

    // Global helper for Ingestion
    window.ingestRAG = async (patientId) => {
        try {
            await apiRequest(`/rag/ingest/${patientId}`, { method: 'POST' });
            alert('Ingestion complete. The assistant can now answer questions about this patient.');
        } catch(err) {
            alert('Ingest Failed: ' + err.message);
        }
    };

    loadData();
    return container;
}
