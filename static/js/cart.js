(() => {
  const toast = document.getElementById("toast");
  const countEl = document.getElementById("cart-count");

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.hidden = false;
    toast.classList.add("show");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => {
      toast.classList.remove("show");
    }, 1800);
  }

  function setCount(n) {
    if (countEl) countEl.textContent = String(n);
  }

  async function postJSON(url, body) {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    return res.json();
  }

  document.querySelectorAll("[data-add]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-add");
      btn.disabled = true;
      try {
        const data = await postJSON("/api/cart/add", { id, qty: 1 });
        if (data.ok) {
          setCount(data.count);
          btn.classList.add("added");
          btn.textContent = "Added ✓";
          showToast(`${data.name} added to cart`);
          setTimeout(() => {
            btn.classList.remove("added");
            btn.textContent = "Add to Cart";
          }, 1200);
        }
      } catch (_) {
        showToast("Could not add item");
      } finally {
        btn.disabled = false;
      }
    });
  });

  document.querySelectorAll(".cart-row").forEach((row) => {
    const id = row.getAttribute("data-id");
    const qtyVal = row.querySelector(".qty-val");
    const lineEl = row.querySelector(".cart-line");

    row.querySelectorAll(".qty-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const delta = Number(btn.getAttribute("data-delta"));
        const next = Math.max(0, Number(qtyVal.textContent) + delta);
        const data = await postJSON("/api/cart/update", { id, qty: next });
        if (!data.ok) return;
        setCount(data.count);
        if (next === 0) {
          row.remove();
          if (data.count === 0) location.reload();
          return;
        }
        qtyVal.textContent = String(next);
        const priceEach = parseFloat(
          row.querySelector(".muted").textContent.replace(/[^0-9.]/g, "")
        );
        if (lineEl && !Number.isNaN(priceEach)) {
          lineEl.textContent = `$${(priceEach * next).toFixed(2)}`;
        }
        const summary = document.getElementById("summary-total");
        if (summary) summary.textContent = `$${Number(data.total).toFixed(2)}`;
      });
    });
  });

  document.querySelectorAll("[data-remove]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-remove");
      const data = await postJSON("/api/cart/remove", { id });
      if (data.ok) {
        setCount(data.count);
        const row = btn.closest(".cart-row");
        if (row) row.remove();
        const summary = document.getElementById("summary-total");
        if (summary) summary.textContent = `$${Number(data.total).toFixed(2)}`;
        if (data.count === 0) location.reload();
      }
    });
  });
})();
