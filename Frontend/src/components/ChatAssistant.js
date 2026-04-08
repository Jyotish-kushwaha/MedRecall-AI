// ChatAssistant.js
import { apiRequest } from '../api.js';

export function renderChatAssistant(patients = []) {
    const container = document.createElement('div');
    container.className = 'glass-panel';
    container.style.display = 'flex';
    container.style.flexDirection = 'column';
    container.style.height = '600px';
    container.style.padding = '1rem';

    let optionsHtml = patients.length > 0
        ? patients.map(p => `<option value="${p.id}">${p.name} (ID: ${p.id})</option>`).join('')
        : `<option value="" disabled selected>No patients available</option>`;

    container.innerHTML = `
        <h3 class="mb-2 text-cyan" style="padding-bottom: 1rem; border-bottom: 1px solid var(--glass-border);">MediRecall AI Assistant</h3>
        
        <div class="input-group" style="margin-bottom: 1rem;">
            <label>Select Patient to Discuss:</label>
            <select id="chat-patient-select" class="input-field" ${patients.length === 0 ? 'disabled' : ''}>
                ${optionsHtml}
            </select>
        </div>

        <div id="chat-messages" style="flex: 1; overflow-y: auto; display: flex; flex-direction: column; gap: 1rem; padding-right: 0.5rem; margin-bottom: 1rem;">
            <div class="chat-bubble ai">
                <p>Hello, Doctor. I am MediRecall AI. Ask me anything about your patients' histories, visits, or prescriptions to retrieve aggregated insights.</p>
            </div>
        </div>

        <form id="chat-form" style="display: flex; gap: 0.5rem; align-items: flex-end;">
            <div class="input-group" style="flex: 1; margin-bottom: 0;">
                <input type="text" id="chat-input" class="input-field" placeholder="E.g., What are John's current prescriptions?" required autocomplete="off" />
            </div>
            <button type="submit" class="btn btn-primary" ${patients.length === 0 ? 'disabled' : ''}>Send</button>
        </form>
        
        <style>
            .chat-bubble {
                max-width: 80%;
                padding: 1rem;
                border-radius: 12px;
                font-size: 0.95rem;
                line-height: 1.4;
            }
            .chat-bubble.ai {
                background: rgba(14, 165, 233, 0.1);
                border: 1px solid rgba(14, 165, 233, 0.2);
                align-self: flex-start;
                border-bottom-left-radius: 2px;
            }
            .chat-bubble.user {
                background: rgba(15, 23, 42, 0.05); /* Slightly darker slate for light mode */
                border: 1px solid var(--glass-border);
                align-self: flex-end;
                border-bottom-right-radius: 2px;
            }
            .chat-bubble .sources {
                margin-top: 0.5rem;
                padding-top: 0.5rem;
                border-top: 1px solid rgba(15, 23, 42, 0.1);
                font-size: 0.8rem;
                color: var(--accent-teal);
            }
        </style>
    `;

    const form = container.querySelector('#chat-form');
    const input = container.querySelector('#chat-input');
    const messagesDiv = container.querySelector('#chat-messages');
    const patientSelect = container.querySelector('#chat-patient-select');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const query = input.value.trim();
        const patientId = patientSelect.value;
        
        if (!query || !patientId) return;

        // Add user message
        const userMsg = document.createElement('div');
        userMsg.className = 'chat-bubble user animate-fade-in';
        userMsg.innerHTML = `<p>${query}</p>`;
        messagesDiv.appendChild(userMsg);
        input.value = '';
        input.disabled = true;

        // Add AI typing loader
        const loadingMsg = document.createElement('div');
        loadingMsg.className = 'chat-bubble ai animate-fade-in';
        loadingMsg.innerHTML = `<div class="loader" style="width: 16px; height: 16px; border-width: 2px;"></div>`;
        messagesDiv.appendChild(loadingMsg);
        messagesDiv.scrollTop = messagesDiv.scrollHeight;

        try {
            // Send patient_id and question to schema
            const res = await apiRequest('/rag/ask', {
                method: 'POST',
                body: JSON.stringify({ patient_id: parseInt(patientId), question: query })
            });

            messagesDiv.removeChild(loadingMsg);

            // Add AI Response
            const aiMsg = document.createElement('div');
            aiMsg.className = 'chat-bubble ai animate-fade-in';
            
            let htmlContent = `<p>${res.answer}</p>`;
            
            // Render sources if any
            if (res.chunks_used > 0) {
                htmlContent += `<div class="sources"><span>Sources used: ${res.chunks_used} visit record chunk(s)</span></div>`;
            }

            aiMsg.innerHTML = htmlContent;
            messagesDiv.appendChild(aiMsg);

        } catch (err) {
            messagesDiv.removeChild(loadingMsg);
            const errMsg = document.createElement('div');
            errMsg.className = 'chat-bubble ai animate-fade-in';
            errMsg.innerHTML = `<p style="color: var(--danger)">Unable to connect to AI server. ${err.message}</p>`;
            messagesDiv.appendChild(errMsg);
        } finally {
            input.disabled = false;
            input.focus();
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
    });

    return container;
}
