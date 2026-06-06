# 🍳 PantryChef — Turn What You Have Into What You Crave

**Ever stared into your fridge wondering "what can I actually make?" — PantryChef answers that in seconds.**

A beautifully themed CLI recipe suggestion engine that matches recipes to the ingredients you already have at home. No more food waste, no more "ugh what's for dinner" moments. Just type what you've got, and PantryChef serves up delicious ideas with full step-by-step instructions.

---

## ✨ Features

- **🍽️ 20 built-in recipes** spanning breakfast, lunch, dinner, snacks, and dessert
- **🔍 Smart fuzzy ingredient matching** — handles typos, partial names, and synonyms
- **🚫 Allergen filters** — exclude ingredients you don't want or can't eat
- **📊 Match scoring** — see exactly which recipes best fit your pantry
- **🎨 Beautiful terminal output** — color-coded, emoji-rich, and easy to read
- **📋 Step-by-step instructions** — full cooking directions for every recipe
- **💾 JSON output mode** — pipe results into scripts or other tools
- **🧩 Zero dependencies** — just Python 3.10+, no pip installs needed
- **🌈 Interactive & CLI modes** — use it conversationally or in one-liners

---

## 🚀 Installation

### Quick Start (no install)

```bash
git clone https://github.com/IndraTensei/pantrychef.git
cd pantrychef
./pantrychef.py
```

### Install to PATH

```bash
git clone https://github.com/IndraTensei/pantrychef.git
cd pantrychef
chmod +x pantrychef.py
sudo cp pantrychef.py /usr/local/bin/pantrychef

# Now use it anywhere!
pantrychef
```

### Requirements

- Python 3.10 or higher (for `|` type syntax)
- That's it! No pip packages, no virtual environments, no headaches.

---

## 🎮 Usage

### Interactive Mode (just run it!)

```bash
$ pantrychef

    ╔══════════════════════════════════════════╗
    ║   🍳  P A N T R Y   C H E F  🍳         ║
    ║   What's in your kitchen? Let's cook!    ║
    ╚══════════════════════════════════════════╝

  📂 Categories: Breakfast, Dessert, Dinner, Lunch, Snack
  🏷️  Tags: asian, baking, breakfast, cheese, chocolate, ...

  🥕 Your ingredients: chicken,rice,soy sauce
```

### Quick CLI Search

```bash
# One-line recipe search
$ pantrychef chicken,rice,garlic

# Exclude ingredients (great for allergies!)
$ pantrychef tomato,cheese --exclude onion

# Show full recipe details
$ pantrychef --detail "Garlic Butter Shrimp"

# List all available recipes
$ pantrychef --list

# JSON output for scripting
$ pantrychef --json chicken,eggs,rice | jq '.[0].name'
```

### Example Output

```
  ═══ 🎉 TOP RECIPE SUGGESTIONS ═══

  🍳  Chicken Stir-Fry
  ──────────────────────────────────────────────────
  Category: Dinner   Time: 25 min   Difficulty: Medium
  Match: [████████████░░░░░░░░] 62%  (5/8 ingredients)
  ✅ Have: chicken breast, rice, garlic, soy sauce, onion
  🛒 Need: ginger, bell pepper, sesame oil
  🏷️  Tags: asian, protein, quick, healthy

  🍚  Egg Fried Rice
  ──────────────────────────────────────────────────
  Category: Dinner   Time: 10 min   Difficulty: Easy
  Match: [████████████████░░░░] 75%  (6/8 ingredients)
  ✅ Have: rice, egg, soy sauce, garlic, green onion, carrot
  🛒 Need: sesame oil, frozen peas
  🏷️  Tags: asian, quick, comfort food, leftover-friendly
```

---

## 📖 Recipe Categories

| Category  | Count | Examples |
|-----------|-------|---------|
| 🍳 Breakfast | 4 | Pancakes, Avocado Toast, Smoothie Bowl, Berry Parfait |
| 🥪 Lunch | 4 | Greek Salad, Tomato Soup, Caprese Sandwich, Quesadilla |
| 🍝 Dinner | 8 | Carbonara, Stir-Fry, Shrimp, Pizza, Tacos, Risotto, Salmon, Noodles |
| 🍫 Dessert | 1 | Chocolate Mug Cake |
| 🥑 Snack | 3 | Guacamole, PB Banana Wrap, Quesadilla |

---

## 🛠️ How It Works

PantryChef uses a **fuzzy matching engine** to compare your ingredients against its recipe database:

1. **Substring matching** — `"chicken"` matches `"chicken breast"`
2. **Fuzzy similarity** — handles typos like `"spagetti"` → `"spaghetti"`
3. **Word overlap** — `"bell pepper"` matches `"pepper"`
4. **Match scoring** — recipes ranked by percentage of ingredients you have
5. **Exclusion filtering** — recipes containing excluded ingredients are flagged

---

## 🤝 Contributing

Contributions are welcome! Here's how to help:

- **Add recipes** — the more recipes, the better the suggestions. See the recipe format in `pantrychef.py`.
- **Improve matching** — better fuzzy logic, ingredient synonyms, unit conversions.
- **Add features** — meal planning, shopping lists, nutritional info, web scraping.
- **Fix bugs** — open an issue first, then a PR.

### Adding a Recipe

Each recipe follows this structure:

```python
{
    "name": "Recipe Name",
    "category": "Dinner",
    "time": "20 min",
    "difficulty": "Easy",
    "ingredients": ["ingredient1", "ingredient2"],
    "steps": ["Step 1...", "Step 2..."],
    "tags": ["tag1", "tag2"],
    "emoji": "🍳",
}
```

---

## 📜 License

MIT License — use it, modify it, share it. Just be awesome.

---

## 🙏 Acknowledgments

- Built with ❤️ and an empty fridge
- Inspired by the eternal question: *"What's for dinner?"*
- No food was wasted in the making of this tool (we used the recipes!)
