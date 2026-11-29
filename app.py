"""GRANDES Tacos — Flask ordering app (Burger O'Clock style)."""

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    jsonify,
    flash,
)
from menu_data import MENU, CATEGORIES, get_item, items_by_category

app = Flask(__name__)
app.secret_key = "grandes-tacos-dev-secret-change-in-prod"


def _cart():
    return session.setdefault("cart", {})


def cart_details():
    details = []
    total = 0.0
    count = 0
    for item_id, qty in _cart().items():
        item = get_item(item_id)
        if not item:
            continue
        line = qty * item["price"]
        total += line
        count += qty
        details.append({**item, "qty": qty, "line_total": round(line, 2)})
    return details, round(total, 2), count


@app.context_processor
def inject_globals():
    _, total, count = cart_details()
    return {
        "cart_count": count,
        "cart_total": total,
        "categories": CATEGORIES,
    }


@app.route("/")
def index():
    return render_template(
        "index.html",
        menu=MENU,
        grouped=items_by_category(),
    )


@app.route("/cart")
def cart_page():
    items, total, count = cart_details()
    return render_template("cart.html", items=items, total=total, count=count)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items, total, count = cart_details()
    if count == 0:
        flash("Your cart is empty.", "warn")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()
        order_type = request.form.get("order_type", "delivery")
        if not name or not phone:
            flash("Name and phone are required.", "warn")
            return render_template(
                "checkout.html", items=items, total=total, count=count
            )
        order = {
            "name": name,
            "phone": phone,
            "address": address,
            "order_type": order_type,
            "items": items,
            "total": total,
        }
        session.pop("cart", None)
        return render_template("order_success.html", order=order)

    return render_template("checkout.html", items=items, total=total, count=count)


@app.route("/api/cart/add", methods=["POST"])
def api_add():
    data = request.get_json(silent=True) or {}
    item_id = data.get("id") or request.form.get("id")
    qty = int(data.get("qty") or request.form.get("qty") or 1)
    item = get_item(item_id)
    if not item:
        return jsonify({"ok": False, "error": "Item not found"}), 404
    cart = _cart()
    cart[item_id] = cart.get(item_id, 0) + max(1, qty)
    session.modified = True
    _, total, count = cart_details()
    return jsonify(
        {
            "ok": True,
            "count": count,
            "total": total,
            "name": item["name"],
        }
    )


@app.route("/api/cart/update", methods=["POST"])
def api_update():
    data = request.get_json(silent=True) or {}
    item_id = data.get("id")
    qty = int(data.get("qty", 0))
    cart = _cart()
    if item_id not in cart:
        return jsonify({"ok": False, "error": "Not in cart"}), 404
    if qty <= 0:
        cart.pop(item_id, None)
    else:
        cart[item_id] = qty
    session.modified = True
    items, total, count = cart_details()
    return jsonify({"ok": True, "count": count, "total": total, "items": len(items)})


@app.route("/api/cart/remove", methods=["POST"])
def api_remove():
    data = request.get_json(silent=True) or {}
    item_id = data.get("id")
    cart = _cart()
    cart.pop(item_id, None)
    session.modified = True
    _, total, count = cart_details()
    return jsonify({"ok": True, "count": count, "total": total})


@app.route("/api/cart")
def api_cart():
    items, total, count = cart_details()
    return jsonify({"items": items, "total": total, "count": count})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
