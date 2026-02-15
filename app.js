document.addEventListener('DOMContentLoaded', () => {
    const stepFetch = document.getElementById('step-fetch');
    const stepConfigure = document.getElementById('step-configure');
    const stepResult = document.getElementById('step-result');

    const btnFetch = document.getElementById('btn-fetch');
    const btnSubmit = document.getElementById('btn-submit');
    const btnBack = document.getElementById('btn-back');
    const btnRestart = document.getElementById('btn-restart');

    const epicInput = document.getElementById('epic-id');
    const loadedEpicId = document.getElementById('loaded-epic-id');
    const strategyResult = document.getElementById('strategy-result');

    // --- Transitions ---

    let currentEpicData = null;

    btnFetch.addEventListener('click', async () => {
        const id = epicInput.value.trim();
        if (!id || id === 'Scrum-') {
            alert('Please enter a valid Epic ID (e.g., Scrum-123)');
            return;
        }

        btnFetch.textContent = 'Fetching...';
        btnFetch.disabled = true;

        try {
            const response = await fetch('http://localhost:8000/api/fetch', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ epic_id: id })
            });

            if (!response.ok) throw new Error(await response.text());

            currentEpicData = await response.json();
            loadedEpicId.textContent = id;
            stepFetch.classList.add('hidden');
            stepConfigure.classList.remove('hidden');
            stepConfigure.classList.add('fade-in');
        } catch (error) {
            alert('Error fetching epic: ' + error.message);
        } finally {
            btnFetch.textContent = 'Fetch Details';
            btnFetch.disabled = false;
        }
    });

    const templateSelect = document.getElementById('template-select');
    const customUploadGroup = document.getElementById('custom-upload-group');
    const customPdfInput = document.getElementById('custom-pdf');

    templateSelect.addEventListener('change', () => {
        if (templateSelect.value === 'custom') {
            customUploadGroup.classList.remove('hidden');
        } else {
            customUploadGroup.classList.add('hidden');
        }
    });

    const btnCopy = document.getElementById('btn-copy');

    btnSubmit.addEventListener('click', async () => {
        const template = templateSelect.value;
        let customTemplateBase64 = null;

        if (template === 'custom' && customPdfInput.files.length > 0) {
            const file = customPdfInput.files[0];
            customTemplateBase64 = await toBase64(file);
        }

        stepConfigure.classList.add('hidden');
        stepResult.classList.remove('hidden');
        stepResult.classList.add('fade-in');

        // Initial loading state
        strategyResult.innerHTML = `
            <div class="loading-container">
                <div class="spinner"></div>
                <p>Strategy is getting generated, please wait...</p>
            </div>
        `;

        try {
            const response = await fetch('http://localhost:8000/api/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    epic_data: currentEpicData,
                    template: template,
                    custom_template_base64: customTemplateBase64
                })
            });

            if (!response.ok) throw new Error(await response.text());

            const data = await response.json();

            // Render beautiful markdown with compatibility check
            if (typeof marked !== 'undefined') {
                const htmlContent = marked.parse ? marked.parse(data.strategy) : marked(data.strategy);
                strategyResult.innerHTML = htmlContent;
            } else {
                // Fallback to pre-formatted text if library failed to load
                strategyResult.innerHTML = `<pre style="white-space: pre-wrap; font-family: inherit;">${data.strategy}</pre>`;
                console.error('Marked library not found');
            }

            btnCopy.onclick = () => {
                navigator.clipboard.writeText(data.strategy);
                btnCopy.textContent = 'Copied!';
                setTimeout(() => btnCopy.textContent = 'Copy to Clipboard', 2000);
            };
        } catch (error) {
            strategyResult.innerHTML = `<p style="color: #ef4444; text-align: center;">Error generating strategy: ${error.message}</p>`;
        }
    });

    const toBase64 = file => new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.readAsDataURL(file);
        reader.onload = () => resolve(reader.result.split(',')[1]);
        reader.onerror = error => reject(error);
    });

    btnBack.addEventListener('click', () => {
        stepConfigure.classList.add('hidden');
        stepFetch.classList.remove('hidden');
        stepFetch.classList.add('fade-in');
    });

    btnRestart.addEventListener('click', () => {
        stepResult.classList.add('hidden');
        stepFetch.classList.remove('hidden');
        stepFetch.classList.add('fade-in');
        epicInput.value = 'Scrum-';
    });
});
