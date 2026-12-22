
async function checkBackend() {
    const statusElement = document.getElementById("backend-status");

    try {
        const response = await fetch("http://127.0.0.1:8000/health");

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const data = await response.json();

        statusElement.innerText = data.message;
        statusElement.style.color = "green";

    } catch (error) {
        statusElement.innerText = "Backend connection failed.";
        statusElement.style.color = "red";

        console.error(error);
    }
}


// Ask a question using the backend API

async function askQuestion() {

    const question = document.getElementById("question").value.trim();
    const responseElement = document.getElementById("response");

    if (question === "") {
        responseElement.innerText = "Please enter a question first.";
        return;
    }

    responseElement.innerText = "Processing your question...";

    try {

        const response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })
        });

        if (!response.ok) {
            throw new Error("Unable to process the question.");
        }

        const data = await response.json();

        let output = `
            <div class="answer-card">

                <h3>SheLegal AI Response</h3>

                <p>${escapeHTML(data.answer)}</p>
        `;

        // Display matching legal information

        if (data.legal_information &&
            data.legal_information.length > 0) {

            data.legal_information.forEach(topic => {

                const sourceURL = safeSourceURL(topic.source);

                output += `
                    <div class="legal-topic">

                        <h3>${escapeHTML(topic.title)}</h3>

                        <p><strong>Applicable Law:</strong></p>

                        <p>${escapeHTML(topic.law)}</p>

                        <p><strong>Description:</strong></p>

                        <p>${escapeHTML(topic.description)}</p>

                        <p>
                            <strong>Source:</strong>
                            ${
                                sourceURL
                                ? `<a href="${sourceURL}"
                                      target="_blank"
                                      rel="noopener noreferrer">
                                      View Official Source
                                   </a>`
                                : "Source link unavailable"
                            }
                        </p>

                    </div>
                `;

            });

        } else {

            output += `
                <p>No matching legal information was found
                in the current knowledge base.</p>
            `;

        }

        output += `
                <p class="disclaimer">
                    ${escapeHTML(
                        data.disclaimer ||
                        "This is general legal information, not professional legal advice."
                    )}
                </p>

            </div>
        `;

        responseElement.innerHTML = output;

    } catch (error) {

        responseElement.innerText =
            "Something went wrong. Please check the backend.";

        console.error(error);

    }
}


// Fill the question box when a legal-rights card is selected

function selectTopic(question) {

    document.getElementById("question").value = question;

    document.getElementById("ask").scrollIntoView({
        behavior: "smooth"
    });

    askQuestion();
}


// Prevent unsafe HTML from being inserted into the page

function escapeHTML(value) {

    return String(value ?? "").replace(/[&<>"']/g, character => ({

        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"

    })[character]);

}


// Validate source URLs before displaying links

function safeSourceURL(value) {

    try {

        const url = new URL(value);

        if (url.protocol === "https:" || url.protocol === "http:") {
            return escapeHTML(url.href);
        }

    } catch (error) {

        console.error("Invalid source URL", error);

    }

    return null;
}


// Check backend connection when the page loads

checkBackend();
