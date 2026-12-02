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

  const loginSection = document.getElementById("login-section");
  const comparisonsSection = document.getElementById("comparisons-section");
  const userEmailDisplay = document.getElementById("user-email-display");
  const logoutBtn = document.getElementById("logout-btn");
  const vehicleASelect = document.getElementById("vehicle-a");
  const vehicleBSelect = document.getElementById("vehicle-b");
  const comparisonResult = document.getElementById("comparison-result");

  const VEHICLES = [
    {
      id: "corolla",
      name: "Toyota Corolla 2025",
      type: "Sedán compacto",
      price: "$24,500 USD",
      engine: "2.0L 4 cilindros",
      power: "169 HP",
      consumption: "16.5 km/L",
      transmission: "CVT automática",
      safety: "5 estrellas",
    },
    {
      id: "crv",
      name: "Honda CR-V 2025",
      type: "SUV compacta",
      price: "$31,200 USD",
      engine: "1.5L Turbo",
      power: "190 HP",
      consumption: "13.8 km/L",
      transmission: "CVT automática",
      safety: "5 estrellas",
    },
    {
      id: "f150",
      name: "Ford F-150 2025",
      type: "Pick-up",
      price: "$38,900 USD",
      engine: "2.7L V6 EcoBoost",
      power: "325 HP",
      consumption: "9.4 km/L",
      transmission: "Automática 10 vel.",
      safety: "5 estrellas",
    },
    {
      id: "model3",
      name: "Tesla Model 3 2025",
      type: "Sedán eléctrico",
      price: "$40,600 USD",
      engine: "Eléctrico (RWD)",
      power: "271 HP",
      consumption: "548 km autonomía",
      transmission: "1 velocidad directa",
      safety: "5 estrellas",
    },
    {
      id: "mazda3",
      name: "Mazda 3 2025",
      type: "Sedán / Hatchback",
      price: "$25,900 USD",
      engine: "2.5L 4 cilindros",
      power: "191 HP",
      consumption: "14.9 km/L",
      transmission: "Automática 6 vel.",
      safety: "5 estrellas",
    },
  ];

  const SPEC_ROWS = [
    { key: "type", label: "Categoría" },
    { key: "price", label: "Precio estimado" },
    { key: "engine", label: "Motor" },
    { key: "power", label: "Potencia" },
    { key: "consumption", label: "Consumo / Autonomía" },
    { key: "transmission", label: "Transmisión" },
    { key: "safety", label: "Seguridad" },
  ];

  function populateVehicleSelectors() {
    vehicleASelect.innerHTML = "";
    vehicleBSelect.innerHTML = "";

    VEHICLES.forEach((vehicle) => {
      const optionA = new Option(vehicle.name, vehicle.id);
      const optionB = new Option(vehicle.name, vehicle.id);
      vehicleASelect.add(optionA);
      vehicleBSelect.add(optionB);
    });

    vehicleASelect.value = VEHICLES[0].id;
    vehicleBSelect.value = VEHICLES[1].id;
  }

  function renderComparison() {
    const vehicleA = VEHICLES.find((v) => v.id === vehicleASelect.value);
    const vehicleB = VEHICLES.find((v) => v.id === vehicleBSelect.value);

    if (!vehicleA || !vehicleB) return;

    if (vehicleA.id === vehicleB.id) {
      comparisonResult.innerHTML =
        '<p class="comparison-notice">Selecciona dos vehículos diferentes para compararlos entre sí.</p>';
      return;
    }

    const rowsHtml = SPEC_ROWS.map(
      ({ key, label }) => `
        <tr>
          <th scope="row">${label}</th>
          <td>${vehicleA[key]}</td>
          <td>${vehicleB[key]}</td>
        </tr>
      `
    ).join("");

    comparisonResult.innerHTML = `
      <table class="comparison-table">
        <thead>
          <tr>
            <th>Especificación</th>
            <th>${vehicleA.name}</th>
            <th>${vehicleB.name}</th>
          </tr>
        </thead>
        <tbody>
          ${rowsHtml}
        </tbody>
      </table>
    `;
  }

  function showComparisons(email) {
    userEmailDisplay.textContent = email;
    loginSection.hidden = true;
    comparisonsSection.hidden = false;
    document.title = "Comparaciones de vehículos";
    populateVehicleSelectors();
    renderComparison();
  }

  function showLogin() {
    comparisonsSection.hidden = true;
    loginSection.hidden = false;
    document.title = "Iniciar Sesión";
    form.reset();
    clearErrors();
  }

  function getSavedSession() {
    const raw =
      localStorage.getItem("loggedInUser") ||
      sessionStorage.getItem("loggedInUser");
    if (!raw) return null;
    try {
      return JSON.parse(raw);
    } catch {
      return null;
    }
  }

  vehicleASelect.addEventListener("change", renderComparison);
  vehicleBSelect.addEventListener("change", renderComparison);

  logoutBtn.addEventListener("click", () => {
    localStorage.removeItem("loggedInUser");
    sessionStorage.removeItem("loggedInUser");
    showLogin();
  });

  const existingSession = getSavedSession();
  if (existingSession && existingSession.email) {
    showComparisons(existingSession.email);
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
      const sessionData = JSON.stringify({ email: credentials.email });
      if (credentials.remember) {
        localStorage.setItem("loggedInUser", sessionData);
      } else {
        sessionStorage.setItem("loggedInUser", sessionData);
      }

      formStatus.textContent = "Sesión iniciada correctamente.";
      formStatus.classList.add("is-success");
      showComparisons(credentials.email);
    } catch (error) {
      formStatus.textContent =
        error.message || "No se pudo iniciar sesión. Intenta nuevamente.";
      formStatus.classList.add("is-error");
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Entrar";
    }
  });

  // Submenú Iniciar sesión / Crear cuenta
  const loginHeading = document.getElementById("login-heading");
  const authSubtitle = document.getElementById("auth-subtitle");
  const tabLogin = document.getElementById("tab-login");
  const tabRegister = document.getElementById("tab-register");
  const goToRegisterBtn = document.getElementById("go-to-register");
  const goToLoginBtn = document.getElementById("go-to-login");
  const registerForm = document.getElementById("register-form");

  const regNameInput = document.getElementById("reg-name");
  const regEmailInput = document.getElementById("reg-email");
  const regPasswordInput = document.getElementById("reg-password");
  const regConfirmPasswordInput = document.getElementById("reg-confirm-password");
  const regNameError = document.getElementById("reg-name-error");
  const regEmailError = document.getElementById("reg-email-error");
  const regPasswordError = document.getElementById("reg-password-error");
  const regConfirmPasswordError = document.getElementById("reg-confirm-password-error");
  const regFormStatus = document.getElementById("reg-form-status");
  const regTogglePasswordBtn = document.getElementById("reg-toggle-password");
  const regSubmitBtn = document.getElementById("reg-submit-btn");

  function switchAuthMode(mode) {
    const isRegister = mode === "register";
    form.hidden = isRegister;
    registerForm.hidden = !isRegister;

    tabLogin.classList.toggle("is-active", !isRegister);
    tabLogin.setAttribute("aria-selected", String(!isRegister));
    tabRegister.classList.toggle("is-active", isRegister);
    tabRegister.setAttribute("aria-selected", String(isRegister));

    loginHeading.textContent = "Iniciar sesión o crear cuenta";
    authSubtitle.textContent = isRegister
      ? "Regístrate para acceder a tu cuenta"
      : "Accede a tu cuenta para continuar";

    clearErrors();
    clearRegisterErrors();
  }

  function clearRegisterErrors() {
    regNameError.textContent = "";
    regEmailError.textContent = "";
    regPasswordError.textContent = "";
    regConfirmPasswordError.textContent = "";
    regFormStatus.textContent = "";
    regFormStatus.className = "form-status";
  }

  tabLogin.addEventListener("click", () => switchAuthMode("login"));
  tabRegister.addEventListener("click", () => switchAuthMode("register"));
  goToRegisterBtn.addEventListener("click", () => switchAuthMode("register"));
  goToLoginBtn.addEventListener("click", () => switchAuthMode("login"));

  regTogglePasswordBtn.addEventListener("click", () => {
    const isPassword = regPasswordInput.type === "password";
    regPasswordInput.type = isPassword ? "text" : "password";
    regTogglePasswordBtn.textContent = isPassword ? "Ocultar" : "Mostrar";
    regTogglePasswordBtn.setAttribute("aria-pressed", String(isPassword));
    regTogglePasswordBtn.setAttribute(
      "aria-label",
      isPassword ? "Ocultar contraseña" : "Mostrar contraseña"
    );
  });

  function getRegisteredUsers() {
    try {
      return JSON.parse(localStorage.getItem("registeredUsers") || "[]");
    } catch {
      return [];
    }
  }

  function validateRegisterForm() {
    let isValid = true;
    clearRegisterErrors();

    if (!regNameInput.value.trim()) {
      regNameError.textContent = "Ingresa tu nombre completo.";
      isValid = false;
    }

    const emailValue = regEmailInput.value.trim();
    if (!emailValue) {
      regEmailError.textContent = "Ingresa tu correo electrónico.";
      isValid = false;
    } else if (!regEmailInput.checkValidity()) {
      regEmailError.textContent = "Ingresa un correo electrónico válido.";
      isValid = false;
    }

    const passwordValue = regPasswordInput.value;
    if (!passwordValue) {
      regPasswordError.textContent = "Ingresa una contraseña.";
      isValid = false;
    } else if (passwordValue.length < 8) {
      regPasswordError.textContent = "La contraseña debe tener al menos 8 caracteres.";
      isValid = false;
    }

    const confirmValue = regConfirmPasswordInput.value;
    if (!confirmValue) {
      regConfirmPasswordError.textContent = "Confirma tu contraseña.";
      isValid = false;
    } else if (confirmValue !== passwordValue) {
      regConfirmPasswordError.textContent = "Las contraseñas no coinciden.";
      isValid = false;
    }

    return isValid;
  }

  registerForm.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!validateRegisterForm()) return;

    const emailValue = regEmailInput.value.trim().toLowerCase();
    const users = getRegisteredUsers();
    if (users.some((u) => u.email.toLowerCase() === emailValue)) {
      regEmailError.textContent = "Este correo ya está registrado.";
      return;
    }

    regSubmitBtn.disabled = true;
    regSubmitBtn.textContent = "Creando cuenta...";

    users.push({
      name: regNameInput.value.trim(),
      email: emailValue,
      password: regPasswordInput.value,
    });
    localStorage.setItem("registeredUsers", JSON.stringify(users));

    regFormStatus.textContent = "Cuenta creada. Ya puedes iniciar sesión.";
    regFormStatus.classList.add("is-success");

    setTimeout(() => {
      registerForm.reset();
      regSubmitBtn.disabled = false;
      regSubmitBtn.textContent = "Crear cuenta";
      switchAuthMode("login");
      emailInput.value = emailValue;
      passwordInput.focus();
    }, 800);
  });
});
