async function sendQuery() {
    const input = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const question = input.value;
    
    if(!question) return;

    // 1. Show your message immediately
    chatBox.innerHTML += `<div class="user-msg"><strong>You:</strong> ${question}</div>`;
    chatBox.innerHTML += `<div id="loading"><em>AI is thinking...</em></div>`;
    input.value = '';
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        // 2. Try to fetch from Flask
        const response = await fetch(`/query?q=${encodeURIComponent(question)}`);
        
        if (!response.ok) {
            throw new Error(`Server returned ${response.status}`);
        }

        const data = await response.json();
        
        // 3. Remove loading and show answer
        document.getElementById('loading').remove();
        chatBox.innerHTML += `<div class="ai-msg"><strong>AI:</strong> ${data.answer}</div>`;
        
    } catch (error) {
        // 4. Show the error in the chat so you can see it!
        if(document.getElementById('loading')) document.getElementById('loading').remove();
        chatBox.innerHTML += `<p style="color:red"><strong>Error:</strong> ${error.message}. Is app.py running?</p>`;
    }
    
    chatBox.scrollTop = chatBox.scrollHeight;
}