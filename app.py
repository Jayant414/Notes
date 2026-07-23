import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Stored Notes — Academic Directory",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

custom_html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <style>
    :root {
      --bg: #000000;
      --card-bg: #080808;
      --card-hover: #121212;
      --border: #1a1a1a;
      --border-accent: #2a2a2a;
      --accent: #8b5cf6;
      --accent-glow: rgba(139, 92, 246, 0.4);
      --text: #ffffff;
      --muted: #888888;
      --error: #ef4444;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }

    body {
      background-color: var(--bg);
      color: var(--text);
      width: 100vw;
      height: 100vh;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }

    /* LOGIN SCREEN STYLES */
    .login-overlay {
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background-color: var(--bg);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 999999;
      transition: opacity 0.3s ease, visibility 0.3s ease;
    }

    .login-overlay.hidden {
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
    }

    .login-box {
      background: var(--card-bg);
      border: 1px solid var(--border-accent);
      padding: 2.5rem 2rem;
      border-radius: 16px;
      width: 100%;
      max-width: 380px;
      text-align: center;
      box-shadow: 0 20px 40px rgba(0,0,0,0.9), 0 0 20px var(--accent-glow);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 1.25rem;
    }

    .login-logo {
      width: 50px;
      height: 50px;
      border-radius: 12px;
      background: #050505;
      border: 1px solid var(--border-accent);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 0 15px var(--accent-glow);
    }

    .login-logo svg {
      width: 28px;
      height: 28px;
      fill: none;
      stroke: var(--accent);
      stroke-width: 2;
    }

    .login-title {
      font-size: 1.3rem;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: #ffffff;
    }

    .login-subtitle {
      font-size: 0.85rem;
      color: var(--muted);
      margin-top: -8px;
    }

    .input-group {
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .login-input {
      width: 100%;
      padding: 12px 16px;
      background: #000000;
      border: 1px solid var(--border-accent);
      border-radius: 8px;
      color: #ffffff;
      font-size: 0.95rem;
      outline: none;
      text-align: center;
      letter-spacing: 2px;
      transition: border-color 0.2s ease;
    }

    .login-input:focus {
      border-color: var(--accent);
    }

    .login-btn {
      width: 100%;
      padding: 12px;
      background: var(--accent);
      border: none;
      border-radius: 8px;
      color: #ffffff;
      font-size: 0.95rem;
      font-weight: 600;
      cursor: pointer;
      transition: opacity 0.2s ease;
    }

    .login-btn:hover {
      opacity: 0.9;
    }

    .error-msg {
      color: var(--error);
      font-size: 0.8rem;
      display: none;
    }

    /* HEADER */
    header {
      width: 100%;
      height: 55px;
      background-color: #000000;
      padding: 0 1.5rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .logo-box {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      background: #050505;
      border: 1px solid var(--border-accent);
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 0 10px var(--accent-glow);
    }

    .logo-svg {
      width: 18px;
      height: 18px;
      fill: none;
      stroke: var(--accent);
      stroke-width: 2;
    }

    .brand h1 {
      font-size: 1rem;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: #ffffff;
    }

    .badge {
      font-size: 0.7rem;
      background-color: #111111;
      color: var(--accent);
      padding: 4px 10px;
      border-radius: 20px;
      border: 1px solid var(--border-accent);
    }

    main {
      flex: 1;
      width: 100%;
      height: calc(100vh - 55px);
      padding: 1.5rem;
      overflow-y: auto;
    }

    .section-title {
      font-size: 1.1rem;
      font-weight: 600;
      color: #ffffff;
      margin-bottom: 1rem;
      max-width: 1400px;
      margin-left: auto;
      margin-right: auto;
    }

    .grid-container {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
      gap: 1.25rem;
      max-width: 1400px;
      margin: 0 auto 2rem auto;
    }

    .card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1.25rem;
      cursor: pointer;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .card:hover {
      background: var(--card-hover);
      border-color: var(--accent);
      transform: translateY(-3px);
      box-shadow: 0 8px 20px -5px var(--accent-glow);
    }

    .card-icon {
      font-size: 1.8rem;
    }

    .card-title {
      font-size: 1.05rem;
      font-weight: 600;
      color: #ffffff;
    }

    .card-meta {
      font-size: 0.8rem;
      color: var(--muted);
    }

    /* MODAL OVERLAY FOR PREVIEWING IN-WEBSITE */
    .modal-overlay {
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(0, 0, 0, 0.95);
      backdrop-filter: blur(12px);
      display: flex;
      flex-direction: column;
      z-index: 99999;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.25s ease-in-out;
    }

    .modal-overlay.active {
      opacity: 1;
      pointer-events: all;
    }

    .modal-header {
      height: 55px;
      padding: 0 1.5rem;
      background: #000000;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .close-btn {
      background: #111;
      border: 1px solid var(--border);
      color: #fff;
      font-size: 1.3rem;
      width: 36px;
      height: 36px;
      border-radius: 8px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .close-btn:hover {
      background: var(--accent);
    }

    .modal-body {
      flex: 1;
      width: 100%;
      height: calc(100vh - 55px);
    }

    .modal-body iframe {
      width: 100%;
      height: 100%;
      border: none;
    }
  </style>
</head>
<body>

  <!-- LOGIN SCREEN -->
  <div class="login-overlay" id="loginScreen">
    <div class="login-box">
      <div class="login-logo">
        <!-- Open Book Icon -->
        <svg viewBox="0 0 24 24">
          <path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"></path>
          <path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"></path>
        </svg>
      </div>
      <div>
        <div class="login-title">Stored Notes</div>
        <div class="login-subtitle">Enter key to access vault</div>
      </div>
      <div class="input-group">
        <input type="password" id="keyInput" class="login-input" placeholder="Master Key" onkeydown="handleKeyPress(event)" />
        <span class="error-msg" id="errorMsg">Incorrect Key. Access Denied.</span>
      </div>
      <button class="login-btn" onclick="checkMasterKey()">Unlock Vault</button>
    </div>
  </div>

  <!-- MAIN APP NAVBAR -->
  <header>
    <div class="brand">
      <div class="logo-box">
        <!-- Open Book Icon -->
        <svg class="logo-svg" viewBox="0 0 24 24">
          <path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"></path>
          <path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"></path>
        </svg>
      </div>
      <h1>Stored Notes</h1>
    </div>
    <span class="badge">SECURED VAULT</span>
  </header>

  <main>
    <div class="section-title">📂 ACADEMIC DIRECTORY</div>
    <div class="grid-container">
      <!-- English -->
      <div class="card" onclick="openFolder('1V0C8g5BHxj_RW8sYnizGwxFclqLUDgik', 'English Notes & Papers')">
        <div class="card-icon">📖</div>
        <div class="card-title">English</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Exam Time table's -->
      <div class="card" onclick="openFolder('1bHOH4oSlLGrN41lWtzqVnqWLN2eOhlvU', 'Exam Timetable')">
        <div class="card-icon">📅</div>
        <div class="card-title">Exam Time table's</div>
        <div class="card-meta">Modified: 5:02 PM • Jayanth Kini</div>
      </div>

      <!-- Hindi -->
      <div class="card" onclick="openFolder('1CwefOF0Vi7Boht_99jS86Ut53vbZPOCG', 'Hindi Notes')">
        <div class="card-icon">📝</div>
        <div class="card-title">Hindi</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Kannada -->
      <div class="card" onclick="openFolder('1l0eX0xKV9jQnISccUTYcQcOE7LYrt3Wo', 'Kannada Notes')">
        <div class="card-icon">📚</div>
        <div class="card-title">Kannada</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Mathematics -->
      <div class="card" onclick="openFolder('14wnWX-p_tAXNvX6k2NWiiPeozU6rT5sK', 'Mathematics Notes')">
        <div class="card-icon">📐</div>
        <div class="card-title">Mathematics</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Science -->
      <div class="card" onclick="openFolder('1CdgzgXakzypdQCkBG0ZfiOhYYKWPFp7f', 'Science Notes')">
        <div class="card-icon">🔬</div>
        <div class="card-title">Science</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Social -->
      <div class="card" onclick="openFolder('1qOGvCvmlKxxgdGtz0A-fdv7WJlPQdEIN', 'Social Studies')">
        <div class="card-icon">🌍</div>
        <div class="card-title">Social</div>
        <div class="card-meta">Modified: 5:03 PM • Jayanth Kini</div>
      </div>

      <!-- Question Papers (OPENS DIRECTLY IN GOOGLE DRIVE) -->
      <div class="card" onclick="openInGoogleDrive('1asRHkS7rG61e0fagT4WEFZjuTmiZEkMw')">
        <div class="card-icon">📄</div>
        <div class="card-title">Question Papers ↗</div>
        <div class="card-meta">Opens in Google Drive</div>
      </div>
    </div>
  </main>

  <!-- MODAL FOR IN-WEBSITE PREVIEWING -->
  <div class="modal-overlay" id="viewerModal">
    <div class="modal-header">
      <span class="modal-title" id="modalTitle">Stored Notes • In-Site Preview</span>
      <button class="close-btn" onclick="closePreview()">&times;</button>
    </div>
    <div class="modal-body" id="modalBody"></div>
  </div>

  <script>
    // AUTHENTICATION LOGIC
    function checkMasterKey() {
      const input = document.getElementById('keyInput').value;
      const errorMsg = document.getElementById('errorMsg');
      const loginScreen = document.getElementById('loginScreen');

      if (input === 'notes') {
        loginScreen.classList.add('hidden');
      } else {
        errorMsg.style.display = 'block';
        document.getElementById('keyInput').value = '';
      }
    }

    function handleKeyPress(e) {
      if (e.key === 'Enter') {
        checkMasterKey();
      }
    }

    // Opens Subject Folders In-Website Modal
    function openFolder(folderId, title) {
      const modal = document.getElementById('viewerModal');
      const modalBody = document.getElementById('modalBody');
      const modalTitle = document.getElementById('modalTitle');

      modalTitle.innerText = `Stored Notes • ${title}`;
      modalBody.innerHTML = `
        <iframe 
          src="https://drive.google.com/embeddedfolderview?id=${folderId}#grid" 
          loading="lazy" 
          style="width: 100%; height: 100%; border: none; filter: invert(0.92) hue-rotate(180deg) contrast(1.1);">
        </iframe>
      `;
      modal.classList.add('active');
    }

    // Opens Question Papers Directly in Google Drive
    function openInGoogleDrive(folderId) {
      window.open(`https://drive.google.com/drive/folders/${folderId}`, '_blank');
    }

    function closePreview() {
      const modal = document.getElementById('viewerModal');
      const modalBody = document.getElementById('modalBody');
      modal.classList.remove('active');
      modalBody.innerHTML = '';
    }

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closePreview();
    });
  </script>

</body>
</html>
"""

components.html(custom_html, height=850, scrolling=False)