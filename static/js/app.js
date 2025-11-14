// AI Video Streaming Agent - JavaScript Application (No SocketIO)

class StreamingApp {
    constructor() {
        this.selectedStream = null;
        this.isStreaming = false;
        this.streamingItems = {};
        this.streamInterval = null;
        
        this.initializeElements();
        this.setupEventListeners();
        this.loadStreamingItems();
        this.updateConnectionStatus(true); // Set as online since we don't need SocketIO
    }
    
    initializeElements() {
        this.elements = {
            streamTree: document.getElementById('streamTree'),
            streamDisplay: document.getElementById('streamDisplay'),
            streamInfo: document.getElementById('streamInfo'),
            startBtn: document.getElementById('startBtn'),
            stopBtn: document.getElementById('stopBtn'),
            chatMessages: document.getElementById('chatMessages'),
            chatInput: document.getElementById('chatInput'),
            sendBtn: document.getElementById('sendBtn'),
            connectionStatus: document.getElementById('connection-status'),
            statusText: document.getElementById('status-text'),
            typingIndicator: document.getElementById('typingIndicator'),
            fps: document.getElementById('fps'),
            resolution: document.getElementById('resolution'),
            bitrate: document.getElementById('bitrate'),
            objects: document.getElementById('objects')
        };
    }
    
    setupEventListeners() {
        // Stream controls
        this.elements.startBtn.addEventListener('click', () => this.startStream());
        this.elements.stopBtn.addEventListener('click', () => this.stopStream());
        
        // Chat functionality
        this.elements.sendBtn.addEventListener('click', () => this.sendMessage());
        this.elements.chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });
        
        // Search functionality
        const searchInput = document.getElementById('streamSearch');
        if (searchInput) {
            searchInput.addEventListener('input', (e) => this.filterStreamTree(e.target.value));
        }
    }
    
    updateConnectionStatus(connected) {
        const statusDot = this.elements.connectionStatus;
        const statusText = this.elements.statusText;
        
        if (connected) {
            statusDot.className = 'status-dot online';
            statusText.textContent = 'Online';
        } else {
            statusDot.className = 'status-dot offline';
            statusText.textContent = 'Offline';
        }
    }
    
    async loadStreamingItems() {
        try {
            const response = await fetch('/api/streaming_items');
            this.streamingItems = await response.json();
            this.renderStreamTree();
        } catch (error) {
            console.error('Failed to load streaming items:', error);
        }
    }
    
    renderStreamTree() {
        const tree = this.elements.streamTree;
        tree.innerHTML = '';
        
        Object.entries(this.streamingItems).forEach(([category, subcategories]) => {
            const categoryDiv = document.createElement('div');
            categoryDiv.className = 'tree-category';
            
            const categoryHeader = document.createElement('div');
            categoryHeader.className = 'category-header';
            categoryHeader.innerHTML = `
                <i class="fas fa-folder"></i>
                <span>${category}</span>
                <i class="fas fa-chevron-down" style="margin-left: auto;"></i>
            `;
            
            const subcategoryContainer = document.createElement('div');
            subcategoryContainer.className = 'subcategory-container';
            
            Object.entries(subcategories).forEach(([subcat, items]) => {
                const subcatDiv = document.createElement('div');
                subcatDiv.className = 'subcategory';
                
                const subcatHeader = document.createElement('div');
                subcatHeader.className = 'subcategory-header';
                subcatHeader.innerHTML = `
                    <i class="fas fa-folder-open"></i>
                    <span>${subcat}</span>
                `;
                
                subcatDiv.appendChild(subcatHeader);
                
                if (Array.isArray(items)) {
                    items.forEach(item => {
                        const itemDiv = document.createElement('div');
                        itemDiv.className = 'stream-item';
                        itemDiv.innerHTML = `<i class="fas fa-play-circle"></i> ${item}`;
                        itemDiv.addEventListener('click', () => this.selectStream(`${category} > ${subcat} > ${item}`));
                        subcatDiv.appendChild(itemDiv);
                    });
                } else {
                    Object.entries(items).forEach(([subsubcat, subitems]) => {
                        const subsubcatDiv = document.createElement('div');
                        subsubcatDiv.className = 'subcategory';
                        subsubcatDiv.style.marginLeft = '1rem';
                        
                        const subsubcatHeader = document.createElement('div');
                        subsubcatHeader.className = 'subcategory-header';
                        subsubcatHeader.innerHTML = `
                            <i class="fas fa-folder"></i>
                            <span>${subsubcat}</span>
                        `;
                        
                        subsubcatDiv.appendChild(subsubcatHeader);
                        
                        subitems.forEach(item => {
                            const itemDiv = document.createElement('div');
                            itemDiv.className = 'stream-item';
                            itemDiv.innerHTML = `<i class="fas fa-play-circle"></i> ${item}`;
                            itemDiv.addEventListener('click', () => this.selectStream(`${category} > ${subcat} > ${subsubcat} > ${item}`));
                            subsubcatDiv.appendChild(itemDiv);
                        });
                        
                        subcatDiv.appendChild(subsubcatDiv);
                    });
                }
                
                subcategoryContainer.appendChild(subcatDiv);
            });
            
            categoryDiv.appendChild(categoryHeader);
            categoryDiv.appendChild(subcategoryContainer);
            tree.appendChild(categoryDiv);
            
            // Toggle functionality
            categoryHeader.addEventListener('click', () => {
                const isExpanded = subcategoryContainer.style.display !== 'none';
                subcategoryContainer.style.display = isExpanded ? 'none' : 'block';
                const chevron = categoryHeader.querySelector('.fa-chevron-down');
                chevron.style.transform = isExpanded ? 'rotate(-90deg)' : 'rotate(0deg)';
            });
        });
    }
    
    selectStream(streamPath) {
        // Remove previous selection
        document.querySelectorAll('.stream-item.selected').forEach(item => {
            item.classList.remove('selected');
        });
        
        // Add selection to clicked item
        event.target.classList.add('selected');
        this.selectedStream = streamPath;
        
        // Enable start button
        this.elements.startBtn.disabled = false;
    }
    
    startStream() {
        if (!this.selectedStream) {
            this.addChatMessage('ai', 'Please select a stream source first.');
            return;
        }
        
        this.isStreaming = true;
        this.elements.startBtn.disabled = true;
        this.elements.stopBtn.disabled = false;
        
        // Update display
        this.elements.streamDisplay.innerHTML = `
            <div class="stream-active">
                <div style="color: #00ff00; margin-bottom: 1rem;">
                    <i class="fas fa-broadcast-tower"></i> LIVE STREAM ACTIVE
                </div>
                <div>Source: ${this.selectedStream}</div>
                <div>Status: Streaming...</div>
                <div id="streamLog" style="margin-top: 1rem; font-size: 0.9rem;"></div>
            </div>
        `;
        
        // Start simulated streaming data
        this.startStreamSimulation();
        
        this.addChatMessage('ai', `Started streaming: ${this.selectedStream}`);
    }
    
    stopStream() {
        this.isStreaming = false;
        this.elements.startBtn.disabled = false;
        this.elements.stopBtn.disabled = true;
        
        // Stop simulation
        if (this.streamInterval) {
            clearInterval(this.streamInterval);
            this.streamInterval = null;
        }
        
        // Reset display
        this.elements.streamDisplay.innerHTML = `
            <div class="stream-placeholder">
                <i class="fas fa-video-slash"></i>
                <p>Stream stopped</p>
                <small>Select a source and click Start to begin streaming</small>
            </div>
        `;
        
        // Reset info
        this.elements.fps.textContent = '--';
        this.elements.resolution.textContent = '--';
        this.elements.bitrate.textContent = '--';
        this.elements.objects.textContent = '--';
        
        this.addChatMessage('ai', 'Stream stopped.');
    }
    
    startStreamSimulation() {
        let frameCount = 0;
        
        this.streamInterval = setInterval(() => {
            if (!this.isStreaming) return;
            
            // Generate simulated stream data
            const data = {
                frame_id: frameCount++,
                timestamp: new Date().toISOString(),
                fps: 30,
                resolution: '1920x1080',
                bitrate: `${Math.floor(Math.random() * 6000) + 2000} kbps`,
                ai_analysis: {
                    objects_detected: Math.floor(Math.random() * 15),
                    confidence_score: (Math.random() * 0.3 + 0.7).toFixed(3)
                },
                processing_time: `${Math.floor(Math.random() * 40) + 10} ms`
            };
            
            this.handleStreamData(data);
        }, 1000); // Update every second
    }
    
    handleStreamData(data) {
        if (!this.isStreaming) return;
        
        // Update stream info
        this.elements.fps.textContent = data.fps;
        this.elements.resolution.textContent = data.resolution;
        this.elements.bitrate.textContent = data.bitrate;
        this.elements.objects.textContent = data.ai_analysis.objects_detected;
        
        // Update stream log
        const streamLog = document.getElementById('streamLog');
        if (streamLog) {
            const logEntry = document.createElement('div');
            logEntry.innerHTML = `
                [${new Date(data.timestamp).toLocaleTimeString()}] 
                Frame ${data.frame_id} | 
                Objects: ${data.ai_analysis.objects_detected} | 
                Confidence: ${data.ai_analysis.confidence_score} | 
                Processing: ${data.processing_time}
            `;
            streamLog.appendChild(logEntry);
            
            // Keep only last 10 entries
            while (streamLog.children.length > 10) {
                streamLog.removeChild(streamLog.firstChild);
            }
            
            // Auto scroll
            streamLog.scrollTop = streamLog.scrollHeight;
        }
    }
    
    async sendMessage() {
        const message = this.elements.chatInput.value.trim();
        if (!message) return;
        
        // Add user message
        this.addChatMessage('user', message);
        this.elements.chatInput.value = '';
        
        // Show typing indicator
        this.elements.typingIndicator.style.display = 'block';
        
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message })
            });
            
            const data = await response.json();
            
            // Hide typing indicator
            this.elements.typingIndicator.style.display = 'none';
            
            if (data.success) {
                this.addChatMessage('ai', data.response);
            } else {
                this.addChatMessage('ai', 'Sorry, I encountered an error. Please try again.');
            }
        } catch (error) {
            this.elements.typingIndicator.style.display = 'none';
            this.addChatMessage('ai', 'Sorry, I\'m having trouble connecting. Please check your connection.');
        }
    }
    
    addChatMessage(sender, message) {
        const messagesContainer = this.elements.chatMessages;
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const icon = sender === 'ai' ? 'fas fa-robot' : 'fas fa-user';
        
        messageDiv.innerHTML = `
            <div class="message-content">
                <i class="${icon}"></i>
                <p>${message}</p>
            </div>
            <div class="message-time">${new Date().toLocaleTimeString()}</div>
        `;
        
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }
    
    filterStreamTree(searchTerm) {
        const tree = this.elements.streamTree;
        const items = tree.querySelectorAll('.stream-item, .subcategory-header, .category-header');
        
        if (!searchTerm.trim()) {
            // Show all items if search is empty
            items.forEach(item => {
                item.style.display = '';
                const parent = item.closest('.tree-category, .subcategory');
                if (parent) parent.style.display = '';
            });
            return;
        }
        
        const searchLower = searchTerm.toLowerCase();
        
        items.forEach(item => {
            const text = item.textContent.toLowerCase();
            const matches = text.includes(searchLower);
            
            if (matches) {
                item.style.display = '';
                // Show parent containers
                const parent = item.closest('.tree-category, .subcategory');
                if (parent) parent.style.display = '';
            } else {
                item.style.display = 'none';
            }
        });
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new StreamingApp();
});
