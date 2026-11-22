
document.addEventListener("DOMContentLoaded", () => {
    const fileInput = document.getElementById("fileInput");
    const browseButton = document.getElementById("browseButton");
    const dropZone = document.getElementById("dropZone");
    const uploadStatus = document.getElementById("uploadStatus");
    const documentList = document.getElementById("documentList");
    const documentCount = document.getElementById("documentCount");
    const sidebarDocuments = document.getElementById("sidebarDocuments");

    const chatForm = document.getElementById("chatForm");
    const questionInput = document.getElementById("questionInput");
    const chatMessages = document.getElementById("chatMessages");
    const sendButton = document.getElementById("sendButton");

    const dashboardDocumentCount = document.getElementById("dashDocumentCount");
    const dashboardQueryCount = document.getElementById("dashQueryCount");
    const dashboardDocuments = document.getElementById("dashboardDocuments");

    let uploadedDocuments = [];
    let totalQuestions = 0;

    // ==============================
    // FILE UPLOAD
    // ==============================

    if (browseButton && fileInput) {
        browseButton.addEventListener("click", () => {
            fileInput.click();
        });
    }

    if (fileInput) {
        fileInput.addEventListener("change", async (event) => {
            const files = Array.from(event.target.files);

            for (const file of files) {
                await uploadFile(file);
            }

            fileInput.value = "";
        });
    }

    // Drag and drop

    if (dropZone) {
        dropZone.addEventListener("dragover", (event) => {
            event.preventDefault();
            dropZone.classList.add("drag-over");
        });

        dropZone.addEventListener("dragleave", () => {
            dropZone.classList.remove("drag-over");
        });

        dropZone.addEventListener("drop", async (event) => {
            event.preventDefault();
            dropZone.classList.remove("drag-over");

            const files = Array.from(event.dataTransfer.files);

            for (const file of files) {
                await uploadFile(file);
            }
        });
    }

    async function uploadFile(file) {
        const allowedExtensions = ["pdf", "docx", "txt"];
        const extension = file.name.split(".").pop().toLowerCase();

        if (!allowedExtensions.includes(extension)) {
            showUploadStatus(
                `${file.name}: Unsupported file type.`,
                "error"
            );
            return;
        }

        if (file.size > 16 * 1024 * 1024) {
            showUploadStatus(
                `${file.name}: File exceeds 16 MB limit.`,
                "error"
            );
            return;
        }

        showUploadStatus(`Uploading ${file.name}...`, "info");

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Upload failed");
            }

            uploadedDocuments.unshift({
                filename: result.filename || file.name,
                fileType: extension,
                uploadedAt: new Date().toLocaleString(),
                status: "Uploaded"
            });

            renderDocuments();

            showUploadStatus(
                `${file.name} uploaded successfully.`,
                "success"
            );

        } catch (error) {
            showUploadStatus(
                `${file.name}: ${error.message}`,
                "error"
            );
        }
    }

    function showUploadStatus(message, type) {
        if (!uploadStatus) return;

        uploadStatus.textContent = message;
        uploadStatus.className = `upload-status status-${type}`;
    }

    // ==============================
    // DOCUMENT RENDERING
    // ==============================

    function renderDocuments() {
        if (documentCount) {
            documentCount.textContent =
                `${uploadedDocuments.length} document` +
                (uploadedDocuments.length !== 1 ? "s" : "");
        }

        if (documentList) {
            if (uploadedDocuments.length === 0) {
                documentList.innerHTML = `
                    <div class="empty-documents">
                        <div class="empty-icon">▤</div>
                        <p>No documents uploaded yet</p>
                        <span>Upload a document to get started.</span>
                    </div>
                `;
            } else {
                documentList.innerHTML = uploadedDocuments.map(doc => `
                    <div class="document-row">
                        <div class="document-icon">
                            ${getFileIcon(doc.fileType)}
                        </div>
                        <div class="document-info">
                            <strong>${escapeHTML(doc.filename)}</strong>
                            <span>${escapeHTML(doc.uploadedAt)}</span>
                        </div>
                        <span class="document-status">
                            ${escapeHTML(doc.status)}
                        </span>
                    </div>
                `).join("");
            }
        }

        if (sidebarDocuments) {
            if (uploadedDocuments.length === 0) {
                sidebarDocuments.innerHTML = `
                    <p class="empty-sidebar">
                        No documents uploaded yet
                    </p>
                `;
            } else {
                sidebarDocuments.innerHTML = uploadedDocuments
                    .slice(0, 5)
                    .map(doc => `
                        <div class="sidebar-document">
                            ${getFileIcon(doc.fileType)}
                            ${escapeHTML(doc.filename)}
                        </div>
                    `).join("");
            }
        }

        if (dashboardDocumentCount) {
            dashboardDocumentCount.textContent =
                uploadedDocuments.length;
        }

        if (dashboardDocuments) {
            dashboardDocuments.innerHTML =
                uploadedDocuments.length
                    ? uploadedDocuments.slice(0, 5).map(doc => `
                        <div class="document-row">
                            <div class="document-icon">
                                ${getFileIcon(doc.fileType)}
                            </div>
                            <div class="document-info">
                                <strong>${escapeHTML(doc.filename)}</strong>
                                <span>${escapeHTML(doc.uploadedAt)}</span>
                            </div>
                            <span class="document-status">Uploaded</span>
                        </div>
                    `).join("")
                    : `
                    <div class="empty-documents">
                        <p>No documents uploaded yet.</p>
                    </div>
                    `;
        }
    }

    function getFileIcon(extension) {
        const icons = {
            pdf: "PDF",
            docx: "DOC",
            txt: "TXT"
        };

        return icons[extension] || "FILE";
    }

    // ==============================
    // CHAT
    // ==============================

    if (chatForm) {
        chatForm.addEventListener("submit", async (event) => {
            event.preventDefault();

            const question = questionInput.value.trim();

            if (!question) return;

            addMessage(question, "user");

            questionInput.value = "";
            questionInput.style.height = "auto";

            totalQuestions++;

            if (dashboardQueryCount) {
                dashboardQueryCount.textContent = totalQuestions;
            }

            setChatLoading(true);

            try {
                const response = await fetch("/chat", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        question: question
                    })
                });

                const result = await response.json();

                if (!response.ok) {
                    throw new Error(result.error || "Chat request failed");
                }

                addMessage(
                    result.answer || "No answer was returned.",
                    "assistant",
                    result.sources || []
                );

            } catch (error) {
                addMessage(
                    `Sorry, something went wrong: ${error.message}`,
                    "assistant"
                );
            } finally {
                setChatLoading(false);
            }
        });
    }

    function addMessage(text, role, sources = []) {
        if (!chatMessages) return;

        const message = document.createElement("div");
        message.className = role === "user"
            ? "message user-message"
            : "message assistant-message";

        const avatar = document.createElement("div");
        avatar.className = "message-avatar";
        avatar.textContent = role === "user" ? "U" : "✦";

        const content = document.createElement("div");
        content.className = "message-content";

        const author = document.createElement("div");
        author.className = "message-author";
        author.textContent = role === "user"
            ? "You"
            : "Knowledge AI";

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";

        // Use textContent to prevent HTML injection.
        bubble.textContent = text;

        content.appendChild(author);
        content.appendChild(bubble);

        // Display source references if supplied by backend.
        if (sources.length > 0) {
            const sourceArea = document.createElement("div");
            sourceArea.className = "message-sources";
            sourceArea.textContent = "Sources: " +
                sources.map(source =>
                    typeof source === "string"
                        ? source
                        : source.filename || source.source || "Document"
                ).join(", ");

            content.appendChild(sourceArea);
        }

        message.appendChild(avatar);
        message.appendChild(content);

        chatMessages.appendChild(message);

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function setChatLoading(isLoading) {
        if (sendButton) {
            sendButton.disabled = isLoading;
        }

        if (questionInput) {
            questionInput.disabled = isLoading;
        }

        const existing = document.getElementById("typingIndicator");

        if (isLoading && !existing && chatMessages) {
            const indicator = document.createElement("div");
            indicator.id = "typingIndicator";
            indicator.className = "typing-indicator";
            indicator.textContent = "Knowledge AI is thinking...";

            chatMessages.appendChild(indicator);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        if (!isLoading && existing) {
            existing.remove();
        }
    }

    // ==============================
    // SUGGESTED QUESTIONS
    // ==============================

    document.querySelectorAll(".suggestion-chip").forEach(button => {
        button.addEventListener("click", () => {
            const question = button.dataset.question;

            if (!questionInput || !chatForm) return;

            questionInput.value = question;
            chatForm.requestSubmit();
        });
    });

    // ==============================
    // TEXTAREA AUTO RESIZE
    // ==============================

    if (questionInput) {
        questionInput.addEventListener("input", () => {
            questionInput.style.height = "auto";

            questionInput.style.height =
                Math.min(questionInput.scrollHeight, 120) + "px";
        });

        questionInput.addEventListener("keydown", (event) => {
            if (
                event.key === "Enter" &&
                !event.shiftKey
            ) {
                event.preventDefault();

                if (chatForm) {
                    chatForm.requestSubmit();
                }
            }
        });
    }

    // ==============================
    // HTML ESCAPING
    // ==============================

    function escapeHTML(value) {
        return String(value)
            .replaceAll("&", "&amp;")
            .replaceAll("<", "&lt;")
            .replaceAll(">", "&gt;")
            .replaceAll('"', "&quot;")
            .replaceAll("'", "&#039;");
    }

    // Initial rendering
    renderDocuments();
});
