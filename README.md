# 🍳 PantryChef — Turn What You Have Into What You Crave

**Ever stared into your fridge wondering "what can I actually make?" — PantryChef answers that in seconds.**

A beautifully themed CLI recipe suggestion engine that matches recipes to the ingredients you already have at home. No more food waste, no more "ugh what's for dinner" moments. Just type what you've got, and PantryChef serves up delicious ideas with full step-by-step instructions.

---

## ✨ Features

- **25 built-in recipes** spanning breakfast, lunch, dinner, snacks, and dessert
- **🔍 Smart fuzzy ingredient matching** — handles typos, partial names, and synonyms
- **🚫 Allergen filters** — exclude ingredients you don't want or can't eat
- **📊 Match scoring** — see exactly which recipes best fit your pantry
- **🎨 Beautiful terminal output** — color-coded, emoji-rich, and easy to read
- **📋 Step-by-step instructions** — full cooking directions for every recipe
- **💾 JSON output mode** — pipe results into scripts or other tools
- **🧩 Zero dependencies** — just Python 3.10+, no pip installs needed
- **🌈 Interactive & CLI modes** — use it conversationally or in one-liners
- **🛒 Shopping List Generator** — auto-generate consolidated shopping lists from what you're missing
- **👥 Recipe Scaling** — scale any recipe to N servings with `--serves`
- **🔥 Calorie Estimates** — per-serving calorie info and `--max-calories`/`--min-calories` filters
- **📅 Recipe of the Day** — deterministic daily pick with `--daily`
- **⚡ Config Profiles** — save your staples & exclusions in `~/.pantrychef.json`
- **📆 Weekly Meal Planner** — `--meal-plan` generates a 7-day plan with variety and a consolidated shopping list
- **🥗 Nutrition Summary** — `--nutrition` shows protein, carbs, fat, and fiber breakdowns in a table
- **📂 Category Filter** — `--category Breakfast|Lunch|Dinner|Snack|Dessert` narrows results by meal type
- **🏷️ v3.0.0** — latest version
- **🍽️ Personal Cookbook** — save your favorite recipes with `--save` and list them with `--favorites` (persisted in your config)
- **🔎 Free-Text Search** — `--search <keyword>` finds recipes by name, tag, or ingredient
- **🏷️ v3.2.0** — latest version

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

# Scale recipe to 6 servings
$ pantrychef chicken,rice --serves 6

# Filter by calorie range
$ pantrychef --max-calories 400 chicken
$ pantrychef --min-calories 300 --max-calories 500 rice

# Generate a shopping list
$ pantrychef --shopping-list chicken,rice,garlic

# Recipe of the day
$ pantrychef --daily

# Recipe of the day, scaled
$ pantrychef --daily --serves 6

# Filter by category
$ pantrychef --category Dinner chicken,rice

# Nutrition breakdown
$ pantrychef --nutrition chicken,rice,garlic

# Personal cookbook (favorites)
$ pantrychef --save "Shakshuka"
$ pantrychef --favorites
$ pantrychef --remove-favorite "Shakshuka"

# Free-text search across names, tags, and ingredients
$ pantrychef --search curry
$ pantrychef --search korean
```

# Weekly meal plan
$ pantrychef --meal-plan chicken,rice,garlic,onion,tomato,bread,cheese

# Weekly meal plan, scaled
$ pantrychef --meal-plan --serves 6 chicken,rice,garlic
```

### Shopping List Mode

```bash
$ pantrychef --shopping-list chicken,rice

  🛒 SHOPPING LIST
  ──────────────────────────────────
  (Missing ingredients from top 5 recipe matches)

  ☐ ginger  ●● (2 recipes)
  ☐ sesame oil  ●●● (3 recipes)
  ☐ bell pepper  ●● (2 recipes)
  ☐ onion  ● (1 recipe)
```

### Calorie Filtering

```bash
# Only show recipes under 400 calories per serving
$ pantrychef --max-calories 400 chicken,rice

# Calorie range: 300-500 per serving
$ pantrychef --min-calories 300 --max-calories 500
```

### Recipe of the Day

```bash
$ pantrychef --daily

  📅 RECIPE OF THE DAY
  Saturday, June 06, 2026
  ──────────────────────────────────────────────────────

  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🍝  Classic Spaghetti Carbonara
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  🕐 Time: 20 min  |  📊 Difficulty: Easy  |  📂 Category: Dinner
  🔥 Cal: ~650/serving

  👥 Servings: 4
  ...
```

### Pantry Profile (Config)

Set up your default pantry staples and exclusions:

```bash
$ pantrychef --config

  🛠️  PantryChef Config Setup
  Config will be saved to: /home/user/.pantrychef.json

  🚫 Ingredients to always exclude (comma-separated, or Enter to skip): cilantro,olives
  ⭐ Favorite/pantry staples (comma-separated, or Enter to skip): garlic,olive oil,salt,pepper
  🥗 Dietary preference (vegetarian/vegan/none): none
  👥 Default servings (number, or Enter for 4):

  ✅ Config saved to /home/user/.pantrychef.json
```

In interactive mode, type `config` at any time to reconfigure.

### Example Output

```
  ═══ 🎉 TOP RECIPE SUGGESTIONS ═══

  🍳  Chicken Stir-Fry
  ──────────────────────────────────────────────────
  Category: Dinner   Time: 25 min   Difficulty: Medium
  Match: [████████████░░░░░░░░] 62%  (5/8 ingredients)
  👥 Servings: 4
  🔥 Calories: ~480/serving
  ✅ Have: chicken breast, rice, garlic, soy sauce, onion
  🛒 Need: ginger, bell pepper, sesame oil
  🏷️  Tags: asian, protein, quick, healthy

  🍚  Egg Fried Rice
  ──────────────────────────────────────────────────
  Category: Dinner   Time: 10 min   Difficulty: Easy
  Match: [████████████████░░░░] 75%  (6/8 ingredients)
  👥 Servings: 4
  🔥 Calories: ~420/serving
  ✅ Have: rice, egg, soy sauce, garlic, green onion, carrot
  🛒 Need: sesame oil, frozen peas
  🏷️  Tags: asian, quick, comfort food, leftover-friendly
```

---

## 📖 Recipe Categories

| Category  | Count | Examples |
|-----------|-------|---------|
| Breakfast | 6 | Pancakes, Avocado Toast, Smoothie Bowl, Berry Parfait, Banana Oat Muffins, ... |
| Lunch | 6 | Greek Salad, Tomato Soup, Caprese Sandwich, Quesadilla, Chickpea Bowl, Minestrone |
| Dinner | 9 | Carbonara, Stir-Fry, Shrimp, Pizza, Tacos, Risotto, Salmon, Noodles, Curry, ... |
| Dessert | 1 | Chocolate Mug Cake |
| Snack | 3 | Guacamole, PB Banana Wrap, Quesadilla |

---

## 🛠️ How It Works

PantryChef uses a **fuzzy matching engine** to compare your ingredients against its recipe database:

1. **Substring matching** — `"chicken"` matches `"chicken breast"`
2. **Fuzzy similarity** — handles typos like `"spagetti"` → `"spaghetti"`
3. **Word overlap** — `"bell pepper"` matches `"pepper"`
4. **Match scoring** — recipes ranked by percentage of ingredients you have
5. **Exclusion filtering** — recipes containing excluded ingredients are flagged
6. **Calorie filtering** — optionally filter by calorie range
7. **Recipe scaling** — automatically adjusts servings and time estimates
8. **Shopping list** — consolidates missing ingredients across top matches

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
    "servings": 4,
    "calories_per_serving": 450,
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

---

## 📋 Changelog

### v3.2.0
- **Personal Cookbook** -- `--save <name>`, `--favorites`, and `--remove-favorite <name>` let you persist a list of favorite recipes in your config and recall them anytime
- **Free-Text Search** -- `--search <keyword>` finds recipes across names, tags, and ingredients with relevance ranking
- **5 new recipes** -- Korean Beef Bowl, Chickpea Coconut Curry, Shakshuka, Pad Thai, and Lentil Vegetable Soup (33 total)
- **Bug fix** -- recipe name resolution now picks the best fuzzy match instead of the first over a low threshold, so 'Korean Beef Bowl' no longer mismatched to an earlier recipe
- Bumped version to 3.2.0

### v3.0.0
- **5 new recipes** -- Thai Green Curry, Mediterranean Chickpea Bowl, Banana Oat Muffins, Black Bean Tacos, Minestrone Soup (25 total)
- **Weekly Meal Planner** -- `--meal-plan` generates a 7-day meal plan with category variety and a consolidated shopping list
- **Nutrition Summary** -- `--nutrition` displays protein, carbs, fat, and fiber in a comparison table with averages
- **Category Filter** -- `--category Breakfast|Lunch|Dinner|Snack|Dessert` filters results by meal type
- **Nutritional data** -- new recipes include protein_g, carbs_g, fat_g, and fiber_g per serving
- Bumped version to 3.0.0

### v2.0.0
- ✨ **Shopping List Generator** — `--shopping-list` flag consolidates missing ingredients
- ✨ **Recipe Scaling** — `--serves N` scales recipes to any number of servings
- ✨ **Calorie Info** — per-serving calorie estimates + `--max-calories`/`--min-calories` filters
- ✨ **Recipe of the Day** — `--daily` shows a deterministic recipe based on today's date
- ✨ **Config Profiles** — `--config` saves staples/exclusions to `~/.pantrychef.json`
- ✨ **Version flag** — `--version` shows current version
- 📝 Updated README with all new features

### v1.0.0
- Initial release with 20 recipes, fuzzy matching, interactive/CLI modes, JSON output
