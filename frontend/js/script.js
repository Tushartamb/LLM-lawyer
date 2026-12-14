/* =================================
   1. HTML Elements
================================= */

const chatMessages = document.getElementById("chat-messages");

const userInput = document.getElementById("user-input");

const sendButton = document.getElementById("send-button");

const welcomeScreen = document.getElementById("welcome-screen");


// FastAPI backend URL
const API_URL = "http://127.0.0.1:8000/";


// =================================
// 2. Display Messages
// =================================

function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", sender);

    const messageContent = document.createElement("div");

    messageContent.classList.add("message-content");

    // Display message safely
    messageContent.textContent = message;

    messageDiv.appendChild(messageContent);

    chatMessages.appendChild(messageDiv);

    // Scroll to latest message
    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// =================================
// 3. Loading Indicator
// =================================

function showLoading() {

    const loadingDiv = document.createElement("div");

    loadingDiv.id = "loading-message";

    loadingDiv.classList.add("message", "assistant");

    const loadingContent = document.createElement("div");

    loadingContent.classList.add("message-content");

    loadingContent.textContent = "LegalMind AI is thinking...";

    loadingDiv.appendChild(loadingContent);

    chatMessages.appendChild(loadingDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


function removeLoading() {

    const loading = document.getElementById("loading-message");

    if (loading) {
        loading.remove();
    }
}


// =================================
// 4. Send Message to Backend
// =================================

async function sendMessage() {

    const question = userInput.value.trim();

    // Check empty input
    if (!question) {
        return;
    }

    // Hide welcome screen
    welcomeScreen.style.display = "none";

    // Display user question
    addMessage(question, "user");

    // Clear input
    userInput.value = "";

    // Reset textarea height
    userInput.style.height = "auto";

    // Disable button
    sendButton.disabled = true;

    // Show loading
    showLoading();


    try {

        // Send question to FastAPI
        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });


        // Read backend response
        const data = await response.json();


        // Check API error
        if (!response.ok) {

            throw new Error(
                data.detail || "Backend request failed."
            );

        }


        // Remove loading
        removeLoading();


        // Display actual AI response
        addMessage(
            typeof data.answer === "string"
                ? data.answer
                : JSON.stringify(data.answer, null, 2),
            "assistant"
        );

    }

    catch (error) {

        removeLoading();

        addMessage(
            "Unable to connect to LegalMind AI.\n\n" +
            error.message +
            "\n\nPlease check whether your FastAPI server is running.",
            "assistant"
        );

        console.error("Error:", error);

    }

    finally {

        sendButton.disabled = false;

        userInput.focus();

    }

}

// =================================
// 5. Send Button Click
// =================================

sendButton.addEventListener("click", sendMessage);

// =================================
// 6. Enter Key
// =================================

userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();

    }

});

// =================================
// 7. Auto Resize Textarea
// =================================

userInput.addEventListener("input", function() {

    userInput.style.height = "auto";

    userInput.style.height =
        Math.min(userInput.scrollHeight, 150) + "px";

});
