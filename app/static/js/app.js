const dropzone = document.getElementById("dropzone");
const fileInput = document.getElementById("fileInput");
const button = document.getElementById("convertBtn");
const status = document.getElementById("status");

const ALLOWED_EXTENSIONS = [".pdf", ".docx", ".pptx", ".xlsx", ".html", ".csv"];

let selectedFile = null;

function formatFileSize(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function isAllowedFile(file) {
    const ext = file.name.slice(file.name.lastIndexOf(".")).toLowerCase();
    return ALLOWED_EXTENSIONS.includes(ext);
}

function setSelectedFile(file) {
    if (!file) return;

    if (!isAllowedFile(file)) {
        selectedFile = null;
        button.disabled = true;
        dropzone.classList.remove("has-file");
        status.textContent = `Unsupported file type. Allowed: ${ALLOWED_EXTENSIONS.join(", ")}`;
        status.classList.add("error");
        return;
    }

    selectedFile = file;
    button.disabled = false;
    dropzone.classList.add("has-file");
    status.classList.remove("error");
    status.textContent = `${file.name} (${formatFileSize(file.size)})`;
}

dropzone.onclick = () => fileInput.click();

fileInput.onchange = () => {
    if (fileInput.files[0]) setSelectedFile(fileInput.files[0]);
};

dropzone.ondragover = (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
};

dropzone.ondragleave = (e) => {
    if (!dropzone.contains(e.relatedTarget)) {
        dropzone.classList.remove("dragover");
    }
};

dropzone.ondrop = (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    if (e.dataTransfer.files[0]) setSelectedFile(e.dataTransfer.files[0]);
};

button.onclick = async () => {
    if (!selectedFile) return;

    button.disabled = true;
    status.classList.remove("error");
    status.textContent = "Converting...";

    try {
        const form = new FormData();
        form.append("upload", selectedFile);

        const response = await fetch("/convert", {
            method: "POST",
            body: form,
        });

        if (!response.ok) {
            const detail = await response.text();
            throw new Error(detail || `Conversion failed (${response.status})`);
        }

        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = selectedFile.name.replace(/\.[^.]+$/, ".md");
        a.click();
        URL.revokeObjectURL(url);
        status.textContent = "Done.";
    } catch (err) {
        status.textContent = err.message || "Conversion failed.";
        status.classList.add("error");
    } finally {
        button.disabled = !selectedFile;
    }
};

let sessionClosed = false;

function notifySessionClose() {
    if (sessionClosed) return;
    sessionClosed = true;
    navigator.sendBeacon("/session/close");
}

fetch("/session/open", { method: "POST" });
window.addEventListener("pagehide", notifySessionClose);
