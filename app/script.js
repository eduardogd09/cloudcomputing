let products = [];
const cart = JSON.parse(localStorage.getItem("mercantisCart") || "[]");

const formatCurrency = (value) =>
  new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" }).format(Number(value));

const setMessage = (element, text, type) => {
  element.textContent = text;
  element.classList.remove("success", "error");
  if (type) {
    element.classList.add(type);
  }
};

const isEmail = (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);

const appendTextElement = (parent, tagName, text, className) => {
  const element = document.createElement(tagName);
  element.textContent = text;
  if (className) {
    element.className = className;
  }
  parent.appendChild(element);
  return element;
};

const apiRequest = async (url, options = {}) => {
  const response = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = new Error(data.detail || "Nao foi possivel processar a solicitacao");
    error.status = response.status;
    throw error;
  }
  return data;
};

const saveCart = () => {
  localStorage.setItem("mercantisCart", JSON.stringify(cart));
};

const renderProducts = (items = products) => {
  const list = document.querySelector("#productList");
  list.replaceChildren();

  if (items.length === 0) {
    appendTextElement(list, "p", "Nenhum produto encontrado para a busca informada.");
    return;
  }

  items.forEach((product) => {
    const card = document.createElement("article");
    card.className = "product-card";
    appendTextElement(card, "h3", product.name);
    appendTextElement(card, "p", product.description);
    appendTextElement(card, "p", formatCurrency(product.price), "price");

    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "Adicionar ao carrinho";
    button.addEventListener("click", () => {
      cart.push(product);
      saveCart();
      renderCart();
      setMessage(document.querySelector("#checkoutMessage"), "Produto adicionado ao carrinho.", "success");
    });
    card.appendChild(button);
    list.appendChild(card);
  });
};

const loadProducts = async () => {
  const list = document.querySelector("#productList");
  try {
    products = await apiRequest("/api/products");
    renderProducts();
  } catch {
    list.replaceChildren();
    appendTextElement(list, "p", "Nao foi possivel carregar os produtos no momento.");
  }
};

const searchProducts = async () => {
  const query = document.querySelector("#productSearch").value.trim().slice(0, 80);
  try {
    const result = query
      ? await apiRequest(`/api/products/search?q=${encodeURIComponent(query)}`)
      : await apiRequest("/api/products");
    renderProducts(result);
  } catch {
    renderProducts([]);
  }
};

const renderCart = () => {
  const items = document.querySelector("#cartItems");
  const total = document.querySelector("#cartTotal");
  items.replaceChildren();

  if (cart.length === 0) {
    appendTextElement(items, "li", "Carrinho vazio.");
  } else {
    cart.forEach((item) => {
      appendTextElement(items, "li", `${item.name} - ${formatCurrency(item.price)}`);
    });
  }

  const sum = cart.reduce((acc, item) => acc + Number(item.price), 0);
  total.textContent = formatCurrency(sum);
};

const setupSignup = () => {
  document.querySelector("#signupForm").addEventListener("submit", async (event) => {
    event.preventDefault();
    const name = document.querySelector("#signupName").value.trim();
    const email = document.querySelector("#signupEmail").value.trim();
    const password = document.querySelector("#signupPassword").value;
    const message = document.querySelector("#signupMessage");

    if (!name || !email || !password) {
      setMessage(message, "Preencha nome, e-mail e senha para continuar.", "error");
      return;
    }

    if (!isEmail(email)) {
      setMessage(message, "Informe um e-mail em formato valido.", "error");
      return;
    }

    try {
      const data = await apiRequest("/api/register", {
        method: "POST",
        body: JSON.stringify({ name, email, password })
      });
      setMessage(message, data.message, "success");
      event.currentTarget.reset();
    } catch (error) {
      setMessage(message, error.message, "error");
    }
  });
};

const setupLogin = () => {
  document.querySelector("#loginForm").addEventListener("submit", async (event) => {
    event.preventDefault();
    const email = document.querySelector("#loginEmail").value.trim();
    const password = document.querySelector("#loginPassword").value;
    const message = document.querySelector("#loginMessage");

    try {
      const data = await apiRequest("/api/login", {
        method: "POST",
        body: JSON.stringify({ email, password })
      });
      setMessage(message, data.message, "success");
    } catch (error) {
      if (error.status === 429) {
        setMessage(message, "Muitas tentativas. Aguarde um instante e tente novamente.", "error");
      } else {
        setMessage(message, "Credenciais invalidas", "error");
      }
    }
  });
};

const setupCheckout = () => {
  document.querySelector("#checkoutButton").addEventListener("click", () => {
    const address = document.querySelector("#shippingAddress").value.trim();
    const payment = document.querySelector("#paymentMethod").value;
    const message = document.querySelector("#checkoutMessage");

    if (cart.length === 0) {
      setMessage(message, "Adicione pelo menos um produto antes de finalizar.", "error");
      return;
    }

    if (!address) {
      setMessage(message, "Informe o endereco de entrega para finalizar.", "error");
      return;
    }

    const total = cart.reduce((acc, item) => acc + Number(item.price), 0);
    setMessage(message, `Pedido recebido: ${cart.length} item(ns), ${formatCurrency(total)}, pagamento via ${payment}.`, "success");
  });
};

document.addEventListener("DOMContentLoaded", () => {
  setupSignup();
  setupLogin();
  setupCheckout();
  document.querySelector("#productSearch").addEventListener("input", searchProducts);
  document.querySelector("#clearCartButton").addEventListener("click", () => {
    cart.length = 0;
    saveCart();
    renderCart();
    setMessage(document.querySelector("#checkoutMessage"), "Carrinho limpo.", "success");
  });
  loadProducts();
  renderCart();
});
