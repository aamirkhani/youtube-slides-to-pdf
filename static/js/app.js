// AI Video Streaming Agent - JavaScript Application

class StreamingApp {
    constructor() {
        this.socket = io();
        this.selectedStream = null;
        this.isStreaming = false;
        this.streamingItems = {};
        
        this.initializeElements();
        this.setupEventListeners();
        this.loadStreamingItems();
        this.connectSocket();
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
        
        // Auto-resize chat input
        this.elements.chatInput.addEventListener('input', (e) => {
            e.target.style.height = 'auto';
            e.target.style.height = e.target.scrollHeight + 'px';
        });
    }
    
    connectSocket() {
        this.socket.on('connect', () => {
            this.updateConnectionStatus(true);
        });
        
        this.socket.on('disconnect', () => {
            this.updateConnectionStatus(false);
        });
        
        this.socket.on('stream_status', (data) => {
            this.handleStreamStatus(data);
        });
        
        this.socket.on('stream_data', (data) => {
            this.handleStreamData(data);
        });
    }
    
    updateConnectionStatus(connected) {
        const statusDot = this.elements.connectionStatus;
        const statusText = this.elements.statusText;
        
        if (connected) {
            statusDot.className = 'status-dot online';
            statusText.textContent = 'Connected';
        } else {
            statusDot.className = 'status-dot offline';
            statusText.textContent = 'Disconnected';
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
                <div>Status: Initializing...</div>
                <div id="streamLog" style="margin-top: 1rem; font-size: 0.9rem;"></div>
            </div>
        `;
        
        // Emit start stream event
        this.socket.emit('start_stream', { item: this.selectedStream });
        
        this.addChatMessage('ai', `Started streaming: ${this.selectedStream}`);
    }
    
    stopStream() {
        this.isStreaming = false;
        this.elements.startBtn.disabled = false;
        this.elements.stopBtn.disabled = true;
        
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
        
        // Emit stop stream event
        this.socket.emit('stop_stream');
        
        this.addChatMessage('ai', 'Stream stopped.');
    }
    
    handleStreamStatus(data) {
        console.log('Stream status:', data);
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
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new StreamingApp();
});
