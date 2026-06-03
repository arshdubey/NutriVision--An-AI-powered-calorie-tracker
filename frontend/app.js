// DOM Elements
const actionContainer = document.getElementById('actionContainer');
const openCameraBtn = document.getElementById('openCameraBtn');
const fileInput = document.getElementById('fileInput');
const videoContainer = document.getElementById('videoContainer');
const cameraFeed = document.getElementById('cameraFeed');
const previewImage = document.getElementById('previewImage');
const captureBtn = document.getElementById('captureBtn');
const retakeBtn = document.getElementById('retakeBtn');
const analyzeBtn = document.getElementById('analyzeBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const resultsSection = document.getElementById('resultsSection');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');

// Data State
let currentImageBase64 = null;
let currentAnalysis = null;
let stream = null;

// Initialization
document.addEventListener('DOMContentLoaded', () => {
    updateDailyLogUI();
});

// Setup Camera
async function setupCamera() {
    try {
        stream = await navigator.mediaDevices.getUserMedia({ 
            video: { facingMode: 'environment' } 
        });
        cameraFeed.srcObject = stream;
        actionContainer.classList.add('hidden');
        videoContainer.classList.remove('hidden');
        captureBtn.classList.remove('hidden');
        captureBtn.classList.add('flex');
    } catch (err) {
        showError("Could not access camera. Please allow permissions or upload a file instead.");
        console.error(err);
    }
}

// Event Listeners
openCameraBtn.addEventListener('click', () => {
    setupCamera();
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files && e.target.files[0]) {
        handleFile(e.target.files[0]);
    }
});

// Prevent triggering setupCamera when clicking the input
fileInput.addEventListener('click', (e) => e.stopPropagation());

captureBtn.addEventListener('click', () => {
    const canvas = document.createElement('canvas');
    const MAX_DIM = 1200;
    let w = cameraFeed.videoWidth;
    let h = cameraFeed.videoHeight;
    if (w > h && w > MAX_DIM) { h *= MAX_DIM / w; w = MAX_DIM; }
    else if (h > MAX_DIM) { w *= MAX_DIM / h; h = MAX_DIM; }
    
    canvas.width = w;
    canvas.height = h;
    canvas.getContext('2d').drawImage(cameraFeed, 0, 0, w, h);
    
    currentImageBase64 = canvas.toDataURL('image/jpeg', 0.85);
    showPreview(currentImageBase64);
    
    // Stop camera
    if (stream) {
        stream.getTracks().forEach(track => track.stop());
    }
});

retakeBtn.addEventListener('click', () => {
    previewImage.classList.add('hidden');
    document.getElementById('optionalInputs').classList.add('hidden');
    document.getElementById('optionalInputs').classList.remove('flex');
    document.getElementById('itemCount').value = '';
    document.getElementById('itemWeight').value = '';
    retakeBtn.classList.add('hidden');
    retakeBtn.classList.remove('flex');
    analyzeBtn.classList.add('hidden');
    analyzeBtn.classList.remove('flex');
    resultsSection.classList.add('hidden');
    hideError();
    setupCamera();
});

analyzeBtn.addEventListener('click', async () => {
    if (!currentImageBase64) return;
    
    // Hide buttons and show loading
    captureBtn.classList.add('hidden');
    captureBtn.classList.remove('flex');
    retakeBtn.classList.add('hidden');
    retakeBtn.classList.remove('flex');
    analyzeBtn.classList.add('hidden');
    analyzeBtn.classList.remove('flex');
    
    loadingIndicator.classList.remove('hidden');
    loadingIndicator.classList.add('flex');
    resultsSection.classList.add('hidden');
    hideError();

    try {
        const response = await fetch('http://localhost:8000/api/analyze-food', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                image_base64: currentImageBase64,
                item_count: document.getElementById('itemCount').value ? parseInt(document.getElementById('itemCount').value) : null,
                item_weight_g: document.getElementById('itemWeight').value ? parseFloat(document.getElementById('itemWeight').value) : null
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(errorText || "Analysis failed");
        }

        const data = await response.json();
        currentAnalysis = data;
        displayResults(data);
    } catch (err) {
        showError(err.message || "Something went wrong communicating with the AI.");
        retakeBtn.classList.remove('hidden');
        retakeBtn.classList.add('flex');
        analyzeBtn.classList.remove('hidden');
        analyzeBtn.classList.add('flex');
    } finally {
        loadingIndicator.classList.add('hidden');
        loadingIndicator.classList.remove('flex');
    }
});

function handleFile(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        const img = new Image();
        img.onload = () => {
            const canvas = document.createElement('canvas');
            const MAX_DIM = 1200;
            let w = img.width;
            let h = img.height;
            if (w > h && w > MAX_DIM) { h *= MAX_DIM / w; w = MAX_DIM; }
            else if (h > MAX_DIM) { w *= MAX_DIM / h; h = MAX_DIM; }
            
            canvas.width = w;
            canvas.height = h;
            canvas.getContext('2d').drawImage(img, 0, 0, w, h);
            
            currentImageBase64 = canvas.toDataURL('image/jpeg', 0.85);
            showPreview(currentImageBase64);
        };
        img.src = e.target.result;
    };
    reader.readAsDataURL(file);
}

function showPreview(src) {
    actionContainer.classList.add('hidden');
    videoContainer.classList.add('hidden');
    
    previewImage.src = src;
    previewImage.classList.remove('hidden');
    
    document.getElementById('optionalInputs').classList.remove('hidden');
    document.getElementById('optionalInputs').classList.add('flex');
    
    captureBtn.classList.add('hidden');
    captureBtn.classList.remove('flex');
    
    retakeBtn.classList.remove('hidden');
    retakeBtn.classList.add('flex');
    
    analyzeBtn.classList.remove('hidden');
    analyzeBtn.classList.add('flex');
}

function showError(msg) {
    errorMessage.textContent = msg;
    errorAlert.classList.remove('hidden');
}

function hideError() {
    errorAlert.classList.add('hidden');
}

// Display Results
function displayResults(data) {
    resultsSection.classList.remove('hidden');
    
    document.getElementById('foodName').textContent = data.food_identified || "Unknown Food";
    document.getElementById('foodWeight').textContent = `Estimated: ${data.estimated_weight_g || 0}g`;
    document.getElementById('totalCalories').textContent = data.calories || 0;

    // Macros
    const carbs = data.macros?.carbs_g || 0;
    const protein = data.macros?.protein_g || 0;
    const fats = data.macros?.fats_g || 0;
    const totalMacros = carbs + protein + fats || 1; // prevent div 0

    document.getElementById('carbsVal').textContent = `${carbs}g`;
    document.getElementById('proteinVal').textContent = `${protein}g`;
    document.getElementById('fatsVal').textContent = `${fats}g`;

    // Calculate ring percentages (out of 100 dasharray)
    // Formula: (value / max_expected) * 100. Let's just use percentage of total macros for display, or fixed maxes.
    // Let's use percentage of 100g for visualization, max out at 100.
    const getRingVal = (val) => Math.min(100, Math.max(0, (val / 100) * 100));
    
    document.getElementById('carbsRing').style.strokeDasharray = `${getRingVal(carbs)}, 100`;
    document.getElementById('proteinRing').style.strokeDasharray = `${getRingVal(protein)}, 100`;
    document.getElementById('fatsRing').style.strokeDasharray = `${getRingVal(fats)}, 100`;

    // Detailed Micronutrients
    const microList = document.getElementById('micronutrientsList');
    microList.innerHTML = '';
    
    const details = [
        { label: 'Sodium', value: `${data.micronutrients?.sodium_mg || 0} mg` },
        { label: 'Potassium', value: `${data.micronutrients?.potassium_mg || 0} mg` },
        { label: 'Fiber', value: `${data.micronutrients?.fiber_g || 0} g` },
        { label: 'Sugar', value: `${data.micronutrients?.sugar_g || 0} g` },
        { label: 'Saturated Fat', value: `${data.macros?.saturated_fats_g || 0} g` },
        { label: 'Vitamin C', value: `${data.vitamins_minerals?.vitamin_c_pct || 0}%` },
        { label: 'Vitamin A', value: `${data.vitamins_minerals?.vitamin_a_pct || 0}%` },
        { label: 'Iron', value: `${data.vitamins_minerals?.iron_pct || 0}%` },
        { label: 'Calcium', value: `${data.vitamins_minerals?.calcium_pct || 0}%` },
    ];

    details.forEach(item => {
        const div = document.createElement('div');
        div.className = 'flex justify-between py-1 border-b border-slate-700 last:border-0';
        div.innerHTML = `<span class="text-gray-400">${item.label}</span><span class="font-medium text-gray-200">${item.value}</span>`;
        microList.appendChild(div);
    });

    retakeBtn.classList.remove('hidden');
    retakeBtn.classList.add('flex');
}

// --- Daily Log Logic ---

const toggleLogBtn = document.getElementById('toggleLogBtn');
const closeLogBtn = document.getElementById('closeLogBtn');
const dailyLogOverlay = document.getElementById('dailyLogOverlay');
const saveEntryBtn = document.getElementById('saveEntryBtn');

toggleLogBtn.addEventListener('click', () => {
    updateDailyLogUI();
    dailyLogOverlay.classList.remove('hidden');
    dailyLogOverlay.classList.add('flex');
});

closeLogBtn.addEventListener('click', () => {
    dailyLogOverlay.classList.add('hidden');
    dailyLogOverlay.classList.remove('flex');
});

saveEntryBtn.addEventListener('click', () => {
    if (!currentAnalysis) return;
    
    const entry = {
        id: Date.now(),
        date: new Date().toISOString().split('T')[0],
        foodName: currentAnalysis.food_identified,
        calories: currentAnalysis.calories || 0,
        carbs: currentAnalysis.macros?.carbs_g || 0,
        protein: currentAnalysis.macros?.protein_g || 0,
        fats: currentAnalysis.macros?.fats_g || 0,
    };

    let history = JSON.parse(localStorage.getItem('calorieHistory')) || [];
    history.push(entry);
    localStorage.setItem('calorieHistory', JSON.stringify(history));
    
    // Reset view
    alert("Saved to daily log!");
    previewImage.classList.add('hidden');
    document.getElementById('optionalInputs').classList.add('hidden');
    document.getElementById('optionalInputs').classList.remove('flex');
    document.getElementById('itemCount').value = '';
    document.getElementById('itemWeight').value = '';
    resultsSection.classList.add('hidden');
    actionContainer.classList.remove('hidden');
    retakeBtn.classList.add('hidden');
    retakeBtn.classList.remove('flex');
    currentImageBase64 = null;
    currentAnalysis = null;
    
    updateDailyLogUI();
});

function updateDailyLogUI() {
    const history = JSON.parse(localStorage.getItem('calorieHistory')) || [];
    const today = new Date().toISOString().split('T')[0];
    
    const todaysEntries = history.filter(e => e.date === today);
    
    let tCal = 0, tCarbs = 0, tPro = 0, tFat = 0;
    
    const logList = document.getElementById('logEntries');
    logList.innerHTML = '';
    
    if (todaysEntries.length === 0) {
        logList.innerHTML = '<p class="text-gray-400 text-center mt-8 text-sm">No entries today yet.</p>';
    } else {
        todaysEntries.forEach(entry => {
            tCal += entry.calories;
            tCarbs += entry.carbs;
            tPro += entry.protein;
            tFat += entry.fats;
            
            const div = document.createElement('div');
            div.className = 'flex justify-between items-center p-3 mb-2 bg-slate-800 rounded-lg shadow-sm border border-slate-700';
            div.innerHTML = `
                <div>
                    <div class="font-medium text-sm text-white capitalize">${entry.foodName}</div>
                    <div class="text-xs text-gray-400">C: ${entry.carbs}g • P: ${entry.protein}g • F: ${entry.fats}g</div>
                </div>
                <div class="font-bold text-primary">${entry.calories} <span class="text-[10px] font-normal text-gray-400">kcal</span></div>
            `;
            logList.appendChild(div);
        });
    }
    
    document.getElementById('dailyTotalKcal').textContent = tCal;
    document.getElementById('dailyCarbs').textContent = tCarbs;
    document.getElementById('dailyProtein').textContent = tPro;
    document.getElementById('dailyFats').textContent = tFat;
    
    const pct = Math.min(100, (tCal / 2000) * 100);
    document.getElementById('dailyKcalBar').style.width = `${pct}%`;
    if (pct >= 100) {
        document.getElementById('dailyKcalBar').classList.replace('bg-primary', 'bg-red-500');
    }
}
