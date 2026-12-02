document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("register-form");
  const nameInput = document.getElementById("full-name");
  const emailInput = document.getElementById("email");
  const passwordInput = document.getElementById("password");
  const confirmPasswordInput = document.getElementById("confirm-password");

  const nameError = document.getElementById("name-error");
  const emailError = document.getElementById("email-error");
  const passwordError = document.getElementById("password-error");
  const confirmPasswordError = document.getElementById("confirm-password-error");
  const formStatus = document.getElementById("form-status");

  const togglePasswordBtn = document.getElementById("toggle-password");
  const submitBtn = document.getElementById("submit-btn");

  togglePasswordBtn.addEventListener("click", () => {
    const isPassword = passwordInput.type === "password";
    passwordInput.type = isPassword ? "text" : "password";
    togglePasswordBtn.textContent = isPassword ? "Ocultar" : "Mostrar";
    togglePasswordBtn.setAttribute("aria-pressed", String(isPassword));
    togglePasswordBtn.setAttribute(
      "aria-label",
      isPassword ? "Ocultar contraseña" : "Mostrar contraseña"
    );
  });

  function clearErrors() {
    nameError.textContent = "";
    emailError.textContent = "";
    passwordError.textContent = "";
    confirmPasswordError.textContent = "";
    formStatus.textContent = "";
    formStatus.className = "form-status";
  }

  function validateForm() {
    let isValid = true;
    clearErrors();

    if (!nameInput.value.trim()) {
      nameError.textContent = "Ingresa tu nombre completo.";
      isValid = false;
    }

    const emailValue = emailInput.value.trim();
    if (!emailValue) {
      emailError.textContent = "Ingresa tu correo electrónico.";
      isValid = false;
    } else if (!emailInput.checkValidity()) {
      emailError.textContent = "Ingresa un correo electrónico válido.";
      isValid = false;
    }

    const passwordValue = passwordInput.value;
    if (!passwordValue) {
      passwordError.textContent = "Ingresa una contraseña.";
      isValid = false;
    } else if (passwordValue.length < 8) {
      passwordError.textContent = "La contraseña debe tener al menos 8 caracteres.";
      isValid = false;
    }

    const confirmValue = confirmPasswordInput.value;
    if (!confirmValue) {
      confirmPasswordError.textContent = "Confirma tu contraseña.";
      isValid = false;
    } else if (confirmValue !== passwordValue) {
      confirmPasswordError.textContent = "Las contraseñas no coinciden.";
      isValid = false;
    }

    return isValid;
  }

  async function registerUser(userData) {
    return new Promise((resolve) => {
      setTimeout(() => resolve({ ok: true, email: userData.email }), 800);
    });
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!validateForm()) return;

    submitBtn.disabled = true;
    submitBtn.textContent = "Creando cuenta...";

    try {
      await registerUser({
        name: nameInput.value.trim(),
        email: emailInput.value.trim(),
        password: passwordInput.value,
      });
      formStatus.textContent = "Cuenta creada correctamente. Redirigiendo...";
      formStatus.className = "form-status success";
      setTimeout(() => {
        window.location.href = "index.html";
      }, 1000);
    } catch (error) {
      formStatus.textContent = error.message || "No se pudo crear la cuenta.";
      formStatus.className = "form-status error";
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Crear cuenta";
    }
  });
});
