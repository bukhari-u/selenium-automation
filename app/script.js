const VALID_USERNAME = "admin";
const VALID_PASSWORD = "password123";

const loginForm = document.getElementById("login-form");
const usernameInput = document.getElementById("username");
const passwordInput = document.getElementById("password");
const messageEl = document.getElementById("message");
const loginCard = document.getElementById("login-card");
const welcomeCard = document.getElementById("welcome-card");
const welcomeText = document.getElementById("welcome-text");
const logoutBtn = document.getElementById("logout-btn");

function showMessage(text, type) {
  messageEl.textContent = text;
  messageEl.className = "message " + type;
}

function clearValidation() {
  usernameInput.classList.remove("invalid");
  passwordInput.classList.remove("invalid");
}

function validateInputs(username, password) {
  clearValidation();

  if (!username && !password) {
    usernameInput.classList.add("invalid");
    passwordInput.classList.add("invalid");
    showMessage("Please enter username and password.", "error");
    return false;
  }

  if (!username) {
    usernameInput.classList.add("invalid");
    showMessage("Username cannot be empty.", "error");
    return false;
  }

  if (!password) {
    passwordInput.classList.add("invalid");
    showMessage("Password cannot be empty.", "error");
    return false;
  }

  return true;
}

loginForm.addEventListener("submit", function (event) {
  event.preventDefault();

  const username = usernameInput.value.trim();
  const password = passwordInput.value;

  if (!validateInputs(username, password)) {
    return;
  }

  if (username === VALID_USERNAME && password === VALID_PASSWORD) {
    showMessage("Login successful! Redirecting...", "success");
    setTimeout(function () {
      loginCard.classList.add("hidden");
      welcomeCard.classList.remove("hidden");
      welcomeText.textContent = "Welcome, " + username + "! You have successfully logged in.";
      showMessage("", "");
    }, 400);
    return;
  }

  showMessage("Invalid username or password. Please try again.", "error");
});

logoutBtn.addEventListener("click", function () {
  usernameInput.value = "";
  passwordInput.value = "";
  clearValidation();
  showMessage("", "");
  welcomeCard.classList.add("hidden");
  loginCard.classList.remove("hidden");
});
