/**
 * OneShot Mobile UI - Enhanced with Real-time Usage & Refund
 * Sends events to PC server and updates UI state
 */

const API_BASE = '';

let selectedCream = null;
let sessionActive = false;
let paymentCompleted = false;
let currentUsage = { volume: 0, weight: 0 };
let usagePollInterval = null;

// Price per ml (€10 for estimated 100ml = €0.10 per ml - more reasonable!)
const PRICE_PER_ML = 0.10;
const INITIAL_AMOUNT = 10.00;
const MAX_VOLUME_ML = INITIAL_AMOUNT / PRICE_PER_ML;  // 100ml max

// DOM Elements
const creamCards = document.querySelectorAll('.cream-card');
const selectedText = document.getElementById('selectedText');
const selectedIndicator = document.getElementById('selectedCream');
const paymentSection = document.getElementById('paymentSection');
const paymentCream = document.getElementById('paymentCream');
const payBtn = document.getElementById('payBtn');
const usageSection = document.getElementById('usageSection');
const usageVolume = document.getElementById('usageVolume');
const usageWeight = document.getElementById('usageWeight');
const usageStatus = document.getElementById('usageStatus');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const endBtn = document.getElementById('endBtn');
const doneBtn = document.getElementById('doneBtn');
const nfcModal = document.getElementById('nfcModal');
const mimicCardBtn = document.getElementById('mimicCardBtn');
const paymentConfirmModal = document.getElementById('paymentConfirmModal');
const confirmOkBtn = document.getElementById('confirmOkBtn');
const summaryModal = document.getElementById('summaryModal');
const summaryOkBtn = document.getElementById('summaryOkBtn');
const summaryProduct = document.getElementById('summaryProduct');
const summaryVolume = document.getElementById('summaryVolume');
const summaryWeight = document.getElementById('summaryWeight');
const summaryConsumed = document.getElementById('summaryConsumed');
const summaryRefund = document.getElementById('summaryRefund');
const statusBanner = document.getElementById('statusBanner');
const statusText = document.getElementById('statusText');
const connectionDot = document.getElementById('connectionDot');
const connectionText = document.getElementById('connectionText');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupCreamSelection();
    setupPaymentFlow();
    setupModals();
    checkConnection();
});

// Cream Selection
function setupCreamSelection() {
    creamCards.forEach(card => {
        card.addEventListener('click', () => {
            // Remove previous selection
            creamCards.forEach(c => c.classList.remove('selected'));
            
            // Add selection to clicked card
            card.classList.add('selected');
            selectedCream = card.dataset.cream;
            
            // Update indicator
            selectedText.textContent = selectedCream;
            selectedIndicator.classList.add('has-selection');
            
            // Show payment section
            paymentSection.classList.remove('hidden');
            paymentCream.textContent = selectedCream;
        });
    });
}

// Payment Flow
function setupPaymentFlow() {
    payBtn.addEventListener('click', async () => {
        if (!selectedCream) return;
        
        // Show NFC modal
        nfcModal.classList.remove('hidden');
        
        // Send payment initiated event
        try {
            await sendEvent('payment_initiated', selectedCream);
        } catch (error) {
            console.error('Payment initiation error:', error);
        }
    });
}

// Modals
function setupModals() {
    // Mimic card button - simulates NFC payment
    mimicCardBtn.addEventListener('click', async () => {
        // Simulate payment processing delay
        mimicCardBtn.disabled = true;
        mimicCardBtn.textContent = 'Processing...';
        
        // Send payment event
        try {
            await sendEvent('payment_completed', selectedCream);
            
            // Wait a moment for effect
            setTimeout(() => {
                // Hide NFC modal
                nfcModal.classList.add('hidden');
                
                // Show payment confirmation
                paymentConfirmModal.classList.remove('hidden');
                
                // Reset mimic button
                mimicCardBtn.disabled = false;
                mimicCardBtn.textContent = 'Mimic Credit Card Behavior';
            }, 800);
        } catch (error) {
            console.error('Payment error:', error);
            mimicCardBtn.disabled = false;
            mimicCardBtn.textContent = 'Mimic Credit Card Behavior';
            showStatus('Payment failed', 'error');
        }
    });
    
    // Confirm OK button - starts session
    confirmOkBtn.addEventListener('click', async () => {
        // Hide confirmation modal
        paymentConfirmModal.classList.add('hidden');
        
        // Hide payment section, show usage section
        paymentSection.classList.add('hidden');
        usageSection.classList.remove('hidden');
        
        // Start session
        try {
            await sendEvent('start_session', selectedCream);
            sessionActive = true;
            paymentCompleted = true;
            endBtn.disabled = false;
            
            // Start polling for usage data
            startUsagePolling();
            
            showStatus('Session started - Press button to dispense', 'success');
        } catch (error) {
            showStatus('Failed to start session', 'error');
            console.error('Start session error:', error);
        }
    });
    
    // End button - ends session and shows summary
    endBtn.addEventListener('click', async () => {
        endBtn.disabled = true;
        showStatus('Ending session...', 'info');
        
        // Stop usage polling
        stopUsagePolling();
        
        try {
            await sendEvent('end_session', selectedCream);
            
            // Calculate refund
            const consumed = calculateConsumedAmount();
            const refund = INITIAL_AMOUNT - consumed;
            
            // Update summary
            summaryProduct.textContent = selectedCream;
            summaryVolume.textContent = `${currentUsage.volume.toFixed(1)} ml`;
            summaryWeight.textContent = `${currentUsage.weight.toFixed(1)} g`;
            summaryConsumed.textContent = `€${consumed.toFixed(2)}`;
            summaryRefund.textContent = `€${refund.toFixed(2)}`;
            
            // Hide usage section, show summary
            usageSection.classList.add('hidden');
            summaryModal.classList.remove('hidden');
            
            sessionActive = false;
        } catch (error) {
            showStatus('Failed to end session', 'error');
            endBtn.disabled = false;
            console.error('End session error:', error);
        }
    });
    
    // Summary OK button - resets UI
    summaryOkBtn.addEventListener('click', () => {
        summaryModal.classList.add('hidden');
        resetUI();
    });
    
    // Done button (legacy)
    doneBtn.addEventListener('click', async () => {
        await endBtn.click();
    });
}

// Start polling for Arduino usage data
function startUsagePolling() {
    if (usagePollInterval) return;
    
    usagePollInterval = setInterval(async () => {
        try {
            const response = await fetch(`${API_BASE}/api/arduino`);
            if (response.ok) {
                const data = await response.json();
                if (data.status === 'success' && data.data) {
                    updateUsageDisplay(data.data);
                }
            }
        } catch (error) {
            console.error('Usage polling error:', error);
        }
    }, 500); // Poll every 500ms
}

// Stop polling
function stopUsagePolling() {
    if (usagePollInterval) {
        clearInterval(usagePollInterval);
        usagePollInterval = null;
    }
}

// Update usage display
function updateUsageDisplay(data) {
    // Update volume and weight
    if (data.volume !== undefined) {
        currentUsage.volume = data.volume;
        usageVolume.textContent = `${data.volume.toFixed(1)} ml`;
    }
    
    if (data.weight !== undefined) {
        currentUsage.weight = data.weight;
        usageWeight.textContent = `${data.weight.toFixed(1)} g`;
    }
    
    // Check if limit reached
    const consumed = calculateConsumedAmount();
    const isLimitReached = consumed >= INITIAL_AMOUNT || currentUsage.volume >= MAX_VOLUME_ML;
    
    // Update status
    if (data.status) {
        if (data.status === 'limit_reached' || isLimitReached) {
            usageStatus.textContent = 'Limit Reached';
            usageStatus.className = 'usage-status status-limit';
            // Auto-end session if limit reached
            if (sessionActive && !endBtn.disabled) {
                setTimeout(() => {
                    endBtn.click();
                }, 1500);
            }
        } else if (data.status === 'pumping') {
            usageStatus.textContent = 'Dispensing...';
            usageStatus.className = 'usage-status status-pumping';
        } else if (data.status === 'stopped') {
            usageStatus.textContent = 'Stopped';
            usageStatus.className = 'usage-status status-stopped';
        } else {
            usageStatus.textContent = 'Ready';
            usageStatus.className = 'usage-status';
        }
    }
    
    // Update progress bar
    const percentage = Math.min((consumed / INITIAL_AMOUNT) * 100, 100);
    progressFill.style.width = `${percentage}%`;
    
    // Show warning when near limit
    if (percentage >= 90) {
        progressFill.style.background = 'linear-gradient(90deg, #FFC107 0%, #FF9800 100%)';
    } else if (percentage >= 100) {
        progressFill.style.background = 'linear-gradient(90deg, #DC3545 0%, #C82333 100%)';
    } else {
        progressFill.style.background = 'linear-gradient(90deg, var(--primary-teal) 0%, var(--primary-teal-light) 100%)';
    }
    
    progressText.textContent = `€${Math.min(consumed, INITIAL_AMOUNT).toFixed(2)} / €${INITIAL_AMOUNT.toFixed(2)}`;
    
    // Disable button if limit reached
    if (isLimitReached && sessionActive) {
        endBtn.disabled = false;
        showStatus('Limit reached - Session will end automatically', 'warning');
    }
}

// Calculate consumed amount
function calculateConsumedAmount() {
    return Math.min(currentUsage.volume * PRICE_PER_ML, INITIAL_AMOUNT);
}

// Send event to server
async function sendEvent(type, cream) {
    const response = await fetch(`${API_BASE}/api/event`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            type: type,
            cream: cream
        })
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data;
}

// Show status banner
function showStatus(message, type = 'info') {
    statusText.textContent = message;
    
    // Update banner color based on type
    statusBanner.className = 'status-banner';
    if (type === 'success') {
        statusBanner.style.background = '#28A745';
    } else if (type === 'error') {
        statusBanner.style.background = '#DC3545';
    } else {
        statusBanner.style.background = 'var(--primary-teal)';
    }
    
    // Show banner
    statusBanner.classList.remove('status-banner-hidden');
    
    // Auto-hide after 3 seconds (unless it's an error)
    if (type !== 'error') {
        setTimeout(() => {
            statusBanner.classList.add('status-banner-hidden');
        }, 3000);
    }
}

// Reset UI
function resetUI() {
    selectedCream = null;
    sessionActive = false;
    paymentCompleted = false;
    currentUsage = { volume: 0, weight: 0 };
    stopUsagePolling();
    
    creamCards.forEach(c => c.classList.remove('selected'));
    selectedText.textContent = 'No selection';
    selectedIndicator.classList.remove('has-selection');
    paymentSection.classList.add('hidden');
    usageSection.classList.add('hidden');
    nfcModal.classList.add('hidden');
    paymentConfirmModal.classList.add('hidden');
    summaryModal.classList.add('hidden');
    endBtn.disabled = true;
    doneBtn.disabled = true;
    statusBanner.classList.add('status-banner-hidden');
    
    // Reset usage display
    usageVolume.textContent = '0.0 ml';
    usageWeight.textContent = '0.0 g';
    usageStatus.textContent = 'Ready';
    usageStatus.className = 'usage-status';
    progressFill.style.width = '0%';
    progressText.textContent = '€0.00 / €10.00';
}

// Check connection
async function checkConnection() {
    try {
        const response = await fetch(`${API_BASE}/api/status`);
        if (response.ok) {
            connectionDot.style.background = '#28A745';
            connectionText.textContent = 'Connected';
        } else {
            throw new Error('Connection check failed');
        }
    } catch (error) {
        connectionDot.style.background = '#DC3545';
        connectionText.textContent = 'Disconnected';
        console.error('Connection check error:', error);
    }
}

// Periodic connection check
setInterval(checkConnection, 5000);
