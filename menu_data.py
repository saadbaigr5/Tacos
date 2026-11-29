"""GRANDES Tacos menu — prices in USD. Images served from static/images/menu."""

CATEGORIES = [
    {"id": "specials", "name": "Specials", "icon": "🔥"},
    {"id": "street-tacos", "name": "Street Tacos", "icon": "🌮"},
    {"id": "burritos", "name": "Burritos", "icon": "🌯"},
    {"id": "tortas-burgers", "name": "Tortas & Burgers", "icon": "🍔"},
    {"id": "platters", "name": "Platters", "icon": "🍽️"},
    {"id": "desserts", "name": "Desserts", "icon": "🍮"},
    {"id": "weekend", "name": "Weekend", "icon": "⭐"},
]


def img(name: str) -> str:
    """Filename under static/images/menu/."""
    return name


MENU = [
    # —— Specials ——
    {
        "id": "sp-10-trompo",
        "name": "10 Trompo Tacos",
        "description": "Ten juicy trompo street tacos stacked and ready to share.",
        "price": 14.99,
        "category": "specials",
        "badge": "Deal",
        "image": img("tacos1.jpg"),
    },
    {
        "id": "sp-20-trompo",
        "name": "20 Trompo Tacos",
        "description": "Twenty trompo tacos — party-size al pastor perfection.",
        "price": 26.99,
        "category": "specials",
        "badge": "Deal",
        "image": img("tacos2.jpg"),
    },
    {
        "id": "sp-25-tacos",
        "name": "25 Tacos (5 Free)",
        "description": "Buy 20, get 5 free. Choice of chicken, trompo, or carnitas.",
        "price": 29.99,
        "category": "specials",
        "badge": "Best Value",
        "image": img("tacos3.jpg"),
    },
    {
        "id": "sp-20-tacos-wings",
        "name": "20 Trompo Tacos & 20 Wings",
        "description": "The ultimate combo — trompo tacos plus crispy chicken wings.",
        "price": 39.99,
        "category": "specials",
        "badge": "Combo",
        "image": img("wings.jpg"),
    },
    # —— Street Tacos ——
    {
        "id": "st-queso-birria",
        "name": "Queso Birria Taco",
        "description": "Cheese-crisped tortilla stuffed with birria, served with consomé.",
        "price": 4.49,
        "category": "street-tacos",
        "badge": "Popular",
        "image": img("tacos4.jpg"),
    },
    {
        "id": "st-crispy",
        "name": "Crispy Taco",
        "description": "Golden hard-shell taco with your choice of meat, onion & cilantro.",
        "price": 3.99,
        "category": "street-tacos",
        "image": img("crispy_taco.jpg"),
    },
    {
        "id": "st-3-plate",
        "name": "3 Tacos Plate",
        "description": "Three street tacos with choice of meat and a side.",
        "price": 9.99,
        "category": "street-tacos",
        "badge": "Popular",
        "image": img("tacos5.jpg"),
    },
    {
        "id": "st-5-plate",
        "name": "5 Tacos Plate",
        "description": "Five street tacos with choice of meat and a side.",
        "price": 14.99,
        "category": "street-tacos",
        "image": img("tacos1.jpg"),
    },
    {
        "id": "st-birria-plate",
        "name": "Queso Birria Taco Plate",
        "description": "Plate of queso birria tacos with consomé for dipping.",
        "price": 12.99,
        "category": "street-tacos",
        "image": img("tacos4.jpg"),
    },
    # —— Burritos ——
    {
        "id": "bu-breakfast",
        "name": "Big Breakfast Burrito",
        "description": "Chorizo, ham, bacon, sausage & potato wrapped big.",
        "price": 12.99,
        "category": "burritos",
        "badge": "Hearty",
        "image": img("burrito1.jpg"),
    },
    {
        "id": "bu-grande",
        "name": "Grande Burrito",
        "description": "Oversized burrito with fries and your choice of meat.",
        "price": 11.99,
        "category": "burritos",
        "badge": "Popular",
        "image": img("burrito2.jpg"),
    },
    {
        "id": "bu-bowl",
        "name": "Burrito Bowl",
        "description": "All the burrito fillings in a bowl — choice of meat.",
        "price": 10.99,
        "category": "burritos",
        "image": img("bowl.jpg"),
    },
    {
        "id": "bu-salad",
        "name": "Taco Salad",
        "description": "Crisp greens, seasoned meat, pico, cheese & crunchy shell.",
        "price": 9.99,
        "category": "burritos",
        "image": img("salad.jpg"),
    },
    # —— Tortas & Burgers ——
    {
        "id": "tb-torta",
        "name": "Torta",
        "description": "Mexican sandwich with fries and choice of meat.",
        "price": 10.99,
        "category": "tortas-burgers",
        "image": img("sandwich2.jpg"),
    },
    {
        "id": "tb-cubana",
        "name": "Torta Cubana",
        "description": "Loaded Cubana-style torta served with fries.",
        "price": 12.99,
        "category": "tortas-burgers",
        "image": img("sandwich.jpg"),
    },
    {
        "id": "tb-cheese",
        "name": "Cheese Burger",
        "description": "Classic cheeseburger with a side of fries.",
        "price": 9.99,
        "category": "tortas-burgers",
        "image": img("burger1.jpg"),
    },
    {
        "id": "tb-double",
        "name": "Double Cheese Burger",
        "description": "Two patties, double cheese, fries on the side.",
        "price": 11.99,
        "category": "tortas-burgers",
        "image": img("burger2.jpg"),
    },
    {
        "id": "tb-bacon",
        "name": "Bacon Cheese Burger",
        "description": "Crispy bacon, melted cheese, and fries.",
        "price": 12.99,
        "category": "tortas-burgers",
        "badge": "Popular",
        "image": img("burger3.jpg"),
    },
    {
        "id": "tb-texmex",
        "name": "Tex Mex Burger",
        "description": "Southwest-seasoned burger with fries.",
        "price": 11.99,
        "category": "tortas-burgers",
        "image": img("burger4.jpg"),
    },
    {
        "id": "tb-trompo",
        "name": "Trompo Burger",
        "description": "Al pastor trompo meat on a bun, fries included.",
        "price": 11.49,
        "category": "tortas-burgers",
        "image": img("burger5.jpg"),
    },
    {
        "id": "tb-chicken",
        "name": "Chicken Burger",
        "description": "Crispy or grilled chicken burger with fries.",
        "price": 9.99,
        "category": "tortas-burgers",
        "image": img("chicken_burger.jpg"),
    },
    # —— Platters ——
    {
        "id": "pl-quesadilla",
        "name": "Quesadilla with Fries",
        "description": "Cheese-filled tortilla wedges with a side of fries.",
        "price": 9.99,
        "category": "platters",
        "image": img("quesadilla.jpg"),
    },
    {
        "id": "pl-nacho",
        "name": "Loaded Nacho",
        "description": "Chips piled high with cheese, meat, jalapeños & pico.",
        "price": 8.99,
        "category": "platters",
        "badge": "Popular",
        "image": img("nachos.jpg"),
    },
    {
        "id": "pl-fries",
        "name": "Loaded Fries",
        "description": "Crispy fries topped with cheese, meat & sauces.",
        "price": 7.99,
        "category": "platters",
        "image": img("fries.jpg"),
    },
    {
        "id": "pl-gordita",
        "name": "Gordita Plate",
        "description": "Thick masa gorditas with filling and sides.",
        "price": 10.99,
        "category": "platters",
        "image": img("tacos2.jpg"),
    },
    {
        "id": "pl-carne",
        "name": "Carne Asada",
        "description": "Grilled steak plate with classic Mexican sides.",
        "price": 14.99,
        "category": "platters",
        "image": img("steak.jpg"),
    },
    {
        "id": "pl-pound",
        "name": "Pound of Meat",
        "description": "A full pound of your favorite grilled meat.",
        "price": 16.99,
        "category": "platters",
        "image": img("meat.jpg"),
    },
    {
        "id": "pl-fish",
        "name": "Fish Platter",
        "description": "Crispy or grilled fish with sides.",
        "price": 13.99,
        "category": "platters",
        "image": img("fish.jpg"),
    },
    {
        "id": "pl-wings",
        "name": "Chicken Wings",
        "description": "Crispy wings tossed in your pick of sauce.",
        "price": 9.99,
        "category": "platters",
        "image": img("wings2.jpg"),
    },
    {
        "id": "pl-nuggets",
        "name": "Chicken Nuggets",
        "description": "Golden crispy chicken nuggets.",
        "price": 6.99,
        "category": "platters",
        "image": img("nuggets.jpg"),
    },
    # —— Desserts ——
    {
        "id": "ds-elote",
        "name": "Elote",
        "description": "Mexican street corn with mayo, cheese, chili & lime.",
        "price": 4.99,
        "category": "desserts",
        "image": img("corn.jpg"),
    },
    {
        "id": "ds-churro",
        "name": "Churro",
        "description": "Crispy cinnamon-sugar churro, warm from the fryer.",
        "price": 3.99,
        "category": "desserts",
        "image": img("churro.jpg"),
    },
    # —— Weekend ——
    {
        "id": "wk-menudo",
        "name": "Menudo Weekend Special",
        "description": "Traditional menudo — available weekends only.",
        "price": 11.99,
        "category": "weekend",
        "badge": "Weekend",
        "image": img("soup.jpg"),
    },
]


def get_item(item_id: str):
    for item in MENU:
        if item["id"] == item_id:
            return item
    return None


def items_by_category():
    grouped = {c["id"]: [] for c in CATEGORIES}
    for item in MENU:
        grouped.setdefault(item["category"], []).append(item)
    return grouped
