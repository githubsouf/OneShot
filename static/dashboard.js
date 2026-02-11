/**
 * OneShot Dashboard - Real-time Event Monitoring
 * Polls server for events and displays them on PC dashboard
 */

const API_BASE = '';
const POLL_INTERVAL = 800; // milliseconds

let lastEventCount = 0;
let events = [];

// DOM Elements
const eventsContainer = document.getElementById('eventsContainer');
const totalEventsSpan = document.getElementById('totalEvents');
const lastUpdateSpan = document.getElementById('lastUpdate');
const clearBtn = document.getElementById('clearBtn');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupClearButton();
    startPolling();
    updateLastUpdateTime();
});

// Setup clear button
function setupClearButton() {
    clearBtn.addEventListener('click', () => {
        if (confirm('Clear all events from display?')) {
            eventsContainer.innerHTML = '<div class="empty-state"><p>Waiting for events from mobile device...</p></div>';
            events = [];
            lastEventCount = 0;
            updateStats();
        }
    });
}

// Start polling for events
function startPolling() {
    fetchEvents();
    setInterval(fetchEvents, POLL_INTERVAL);
}

// Fetch events from server
async function fetchEvents() {
    try {
        const response = await fetch(`${API_BASE}/api/events?limit=50`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.status === 'success') {
            const newEvents = data.events;
            
            // Check for new events
            if (newEvents.length > lastEventCount) {
                const newEventCount = newEvents.length - lastEventCount;
                const latestEvents = newEvents.slice(-newEventCount);
                
                // Add new events to display
                latestEvents.forEach(event => {
                    addEventToDisplay(event);
                });
                
                events = newEvents;
                lastEventCount = newEvents.length;
                updateStats();
                updateLastUpdateTime();
            }
        }
    } catch (error) {
        console.error('Error fetching events:', error);
        // Show error in UI
        if (eventsContainer.children.length === 0 || 
            eventsContainer.querySelector('.empty-state')) {
            eventsContainer.innerHTML = '<div class="empty-state"><p style="color: #DC3545;">Error connecting to server. Check console.</p></div>';
        }
    }
}

// Add event to display
function addEventToDisplay(event) {
    // Remove empty state if present
    const emptyState = eventsContainer.querySelector('.empty-state');
    if (emptyState) {
        emptyState.remove();
    }
    
    // Create event card
    const eventCard = document.createElement('div');
    eventCard.className = 'event-card';
    
    // Format timestamp
    const timestamp = new Date(event.timestamp);
    const timeStr = timestamp.toLocaleTimeString('en-US', { 
        hour12: false,
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        fractionalSecondDigits: 3
    });
    
    // Format event type for display
    const typeDisplay = event.type.replace(/_/g, ' ');
    
    eventCard.innerHTML = `
        <div class="event-header">
            <span class="event-type">${typeDisplay}</span>
            <span class="event-time">${timeStr}</span>
        </div>
        <div class="event-details">
            <div class="event-detail">
                <strong>Source:</strong> ${event.source || 'mobile'}
            </div>
            ${event.cream ? `
                <div class="event-detail">
                    <strong>Cream:</strong> ${event.cream}
                </div>
            ` : ''}
            <div class="event-detail">
                <strong>Timestamp:</strong> ${timestamp.toLocaleString()}
            </div>
        </div>
    `;
    
    // Insert at top
    eventsContainer.insertBefore(eventCard, eventsContainer.firstChild);
    
    // Limit displayed events (keep last 50)
    const displayedEvents = eventsContainer.querySelectorAll('.event-card');
    if (displayedEvents.length > 50) {
        displayedEvents[displayedEvents.length - 1].remove();
    }
}

// Update statistics
function updateStats() {
    totalEventsSpan.textContent = lastEventCount;
}

// Update last update time
function updateLastUpdateTime() {
    const now = new Date();
    lastUpdateSpan.textContent = now.toLocaleTimeString('en-US', {
        hour12: false,
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
}

// Update last update time periodically
setInterval(updateLastUpdateTime, 1000);
