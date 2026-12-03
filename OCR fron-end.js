const API_BASE = "http://127.0.0.1:8000/api/v1";

// 1. LOGIN: Obtain and store the access token
async function login(email, password) {
  // OAuth2 expects form-urlencoded data for /token
  const formData = new URLSearchParams();
  formData.append("username", email);
  formData.append("password", password);

  const response = await fetch(`${API_BASE}/token`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: formData,
  });

  if (!response.ok) throw new Error("Login failed");

  const data = await response.json();
  // Save token locally in the browser
  localStorage.setItem("access_token", data.access_token);
}

// 2. UPLOAD: Send an authenticated file upload request
async function uploadReceipt(fileInput) {
  const token = localStorage.getItem("access_token");
  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  const response = await fetch(`${API_BASE}/upload-receipt`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`, // Pass the JWT token here
    },
    body: formData,
  });

  const result = await response.json();
  return result;
}

// 3. GET: Retrieve user's receipts
async function fetchReceipts() {
  const token = localStorage.getItem("access_token");

  const response = await fetch(`${API_BASE}/receipts`, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  const receipts = await response.json();
  return receipts;
}