const API_BASE = "http://127.0.0.1:5000";

function logout() {
  localStorage.removeItem("token");
  window.location.href = "login.html";
}

function protectPage() {
  if (!localStorage.getItem("token")) {
    window.location.href = "login.html";
  }
}
