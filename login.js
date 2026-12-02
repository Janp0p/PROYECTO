document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("login-form");
  const emailInput = document.getElementById("email");
  const passwordInput = document.getElementById("password");
  const emailError = document.getElementById("email-error");
  const passwordError = document.getElementById("password-error");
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
    emailError.textContent = "";
    passwordError.textContent = "";
    formStatus.textContent = "";
    formStatus.className = "form-status";
  }

  function validateForm() {
    let isValid = true;
    clearErrors();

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
      passwordError.textContent = "Ingresa tu contraseña.";
      isValid = false;
    } else if (passwordValue.length < 8) {
      passwordError.textContent = "La contraseña debe tener al menos 8 caracteres.";
      isValid = false;
    }

    return isValid;
  }

  async function authenticateUser(credentials) {
    // Reemplazar esta simulación con una llamada real a tu API:
    // const response = await fetch("/api/auth/login", {
    //   method: "POST",
    //   headers: { "Content-Type": "application/json" },
    //   body: JSON.stringify(credentials),
    // });
    // if (!response.ok) throw new Error("Credenciales incorrectas.");
    // return response.json();

    return new Promise((resolve) => {
      setTimeout(() => resolve({ ok: true, email: credentials.email }), 800);
    });
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (!validateForm()) {
      return;
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Iniciando sesión...";

    try {
      const credentials = {
        email: emailInput.value.trim(),
        password: passwordInput.value,
        remember: document.getElementById("remember").checked,
      };

      await authenticateUser(credentials);
      formStatus.textContent = "Sesión iniciada correctamente.";
      formStatus.classList.add("is-success");
    } catch (error) {
      formStatus.textContent =
        error.message || "No se pudo iniciar sesión. Intenta nuevamente.";
      formStatus.classList.add("is-error");
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Entrar";
    }
  });
});
