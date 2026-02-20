document.getElementById("loginForm").addEventListener("submit", async function(e) {
  e.preventDefault();

  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  const message = document.getElementById("message");

  try {
    const response = await fetch("http://127.0.0.1:5000/api/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ email, password })
    });

    const data = await response.json();

    if (response.ok) {
      localStorage.setItem("token", data.token);
      message.style.color = "green";
      message.innerText = "Login Successful ✅";
    } else {
      message.style.color = "red";
      message.innerText = "Invalid Credentials ❌";
    }

  } catch (error) {
    message.style.color = "red";
    message.innerText = "Server Error ❌";
  }
});
