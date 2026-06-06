#!/usr/bin/env python3
"""
PantryChef — Turn what you have into what you crave.
A CLI recipe suggestion engine based on pantry ingredients.
"""

import json
import random
import sys
import os
from pathlib import Path
from difflib import SequenceMatcher

# ---------------------------------------------------------------------------
# Built-in recipe database
# ---------------------------------------------------------------------------

RECIPES = [
    {
        "name": "Classic Spaghetti Carbonara",
        "category": "Dinner",
        "time": "20 min",
        "difficulty": "Easy",
        "ingredients": ["spaghetti", "eggs", "bacon", "parmesan", "garlic", "black pepper"],
        "steps": [
            "Boil salted water and cook spaghetti according to package directions.",
            "Dice bacon and cook in a skillet until crispy.",
            "Whisk eggs with grated parmesan and black pepper in a bowl.",
            "Drain pasta, reserving 1 cup pasta water.",
            "Toss hot pasta with bacon, then quickly stir in egg mixture off heat.",
            "Add pasta water a splash at a time until creamy. Serve immediately.",
        ],
        "tags": ["italian", "pasta", "quick", "comfort food"],
        "emoji": "🍝",
    },
    {
        "name": "Fluffy Pancakes",
        "category": "Breakfast",
        "time": "15 min",
        "difficulty": "Easy",
        "ingredients": ["flour", "eggs", "milk", "sugar", "butter", "baking powder", "vanilla"],
        "steps": [
            "Mix flour, sugar, baking powder in a bowl.",
            "In another bowl, whisk eggs, milk, melted butter, and vanilla.",
            "Combine wet and dry ingredients until just mixed (lumps are ok!).",
            "Heat a buttered pan over medium heat.",
            "Pour ¼ cup batter per pancake. Flip when bubbles form on top.",
            "Cook until golden on both sides. Serve with maple syrup and berries.",
        ],
        "tags": ["breakfast", "sweet", "family", "quick"],
        "emoji": "🥞",
    },
    {
        "name": "Chicken Stir-Fry",
        "category": "Dinner",
        "time": "25 min",
        "difficulty": "Medium",
        "ingredients": ["chicken breast", "soy sauce", "garlic", "ginger", "bell pepper", "onion", "rice", "sesame oil"],
        "steps": [
            "Slice chicken into thin strips. Marinate in soy sauce for 10 min.",
            "Cook rice according to package directions.",
            "Heat sesame oil in a wok or large pan over high heat.",
            "Stir-fry chicken until golden, then set aside.",
            "Add garlic and ginger, stir for 30 seconds.",
            "Add veggies and stir-fry 3-4 minutes until crisp-tender.",
            "Return chicken to pan, toss everything together. Serve over rice.",
        ],
        "tags": ["asian", "protein", "quick", "healthy"],
        "emoji": "🍳",
    },
    {
        "name": "Classic Greek Salad",
        "category": "Lunch",
        "time": "10 min",
        "difficulty": "Easy",
        "ingredients": ["cucumber", "tomato", "red onion", "feta cheese", "olive oil", "lemon", "olives"],
        "steps": [
            "Chop cucumber, tomato, and red onion into bite-sized chunks.",
            "Toss veggies together in a large bowl.",
            "Add olives and crumble feta cheese on top.",
            "Drizzle generously with olive oil and squeeze lemon over everything.",
            "Season with salt and pepper. No cooking required — enjoy fresh!",
        ],
        "tags": ["salad", "healthy", "quick", "mediterranean", "no-cook"],
        "emoji": "🥗",
    },
    {
        "name": "Tomato Basil Soup",
        "category": "Lunch",
        "time": "30 min",
        "difficulty": "Easy",
        "ingredients": ["tomato", "garlic", "onion", "basil", "olive oil", "vegetable broth", "butter", "cream"],
        "steps": [
            "Dice onion and mince garlic. Sauté in olive oil until soft.",
            "Add chopped tomatoes and cook 5 minutes.",
            "Pour in vegetable broth, bring to a boil, then simmer 15 min.",
            "Blend until smooth (immersion blender works great).",
            "Stir in cream and fresh basil. Season with salt and pepper.",
            "Serve with crusty bread or a grilled cheese sandwich.",
        ],
        "tags": ["soup", "comfort food", "vegetarian", "cozy"],
        "emoji": "🍅",
    },
    {
        "name": "Banana Smoothie Bowl",
        "category": "Breakfast",
        "time": "5 min",
        "difficulty": "Easy",
        "ingredients": ["banana", "yogurt", "honey", "berries", "granola", "peanut butter"],
        "steps": [
            "Blend frozen banana, yogurt, and a drizzle of honey until thick and smooth.",
            "Pour into a bowl.",
            "Top with fresh berries, granola, and a swirl of peanut butter.",
            "Add any other toppings you like — coconut flakes, chia seeds, nuts.",
            "Eat with a spoon and feel amazing about your life choices.",
        ],
        "tags": ["breakfast", "healthy", "quick", "no-cook", "vegetarian"],
        "emoji": "🍌",
    },
    {
        "name": "Garlic Butter Shrimp",
        "category": "Dinner",
        "time": "15 min",
        "difficulty": "Easy",
        "ingredients": ["shrimp", "butter", "garlic", "lemon", "parsley", "olive oil", "red pepper flakes"],
        "steps": [
            "Peel and devein shrimp if needed. Pat dry.",
            "Melt butter in a large skillet over medium-high heat.",
            "Add minced garlic and red pepper flakes, cook 30 seconds.",
            "Add shrimp in a single layer. Cook 2 min per side until pink.",
            "Squeeze lemon juice over shrimp and toss with fresh parsley.",
            "Serve over pasta, rice, or with crusty bread to soak up the garlic butter.",
        ],
        "tags": ["seafood", "quick", "protein", "date-night"],
        "emoji": "🦐",
    },
    {
        "name": "Guacamole",
        "category": "Snack",
        "time": "10 min",
        "difficulty": "Easy",
        "ingredients": ["avocado", "lime", "red onion", "cilantro", "jalapeno", "tomato", "garlic", "salt"],
        "steps": [
            "Halve avocados, remove pits, and scoop flesh into a bowl.",
            "Mash with a fork to your desired consistency.",
            "Fold in diced onion, tomato, minced garlic, and chopped jalapeno.",
            "Squeeze in lime juice and add salt to taste.",
            "Top with fresh cilantro.",
            "Serve with tortilla chips, tacos, or literally anything.",
        ],
        "tags": ["mexican", "snack", "no-cook", "party", "quick", "vegetarian"],
        "emoji": "🥑",
    },
    {
        "name": "Egg Fried Rice",
        "category": "Dinner",
        "time": "10 min",
        "difficulty": "Easy",
        "ingredients": ["rice", "eggs", "soy sauce", "garlic", "green onion", "sesame oil", "frozen peas", "carrot"],
        "steps": [
            "Best with day-old cold rice! If fresh, spread on a tray and chill first.",
            "Beat eggs with a pinch of salt. Scramble in a hot oiled wok, then set aside.",
            "Add sesame oil, sauté garlic for 30 seconds.",
            "Add diced carrot and peas, stir-fry 2 minutes.",
            "Add rice, break up clumps, stir-fry 3-4 minutes until slightly crispy.",
            "Pour soy sauce over rice, return eggs to pan, toss with green onions.",
            "Season with white pepper. Serve hot.",
        ],
        "tags": ["asian", "quick", "comfort food", "leftover-friendly"],
        "emoji": "🍚",
    },
    {
        "name": "Caprese Sandwich",
        "category": "Lunch",
        "time": "5 min",
        "difficulty": "Easy",
        "ingredients": ["bread", "mozzarella", "tomato", "basil", "olive oil", "balsamic vinegar", "salt", "black pepper"],
        "steps": [
            "Slice mozzarella and tomato into even rounds.",
            "Layer mozzarella and tomato slices on bread, alternating.",
            "Tuck fresh basil leaves between slices.",
            "Drizzle with olive oil and balsamic vinegar.",
            "Season with salt and pepper. Slice and enjoy!",
        ],
        "tags": ["italian", "no-cook", "lunch", "quick", "vegetarian"],
        "emoji": "🥪",
    },
    {
        "name": "Homemade Pizza Margherita",
        "category": "Dinner",
        "time": "45 min",
        "difficulty": "Medium",
        "ingredients": ["flour", "yeast", "olive oil", "tomato", "mozzarella", "basil", "garlic", "salt"],
        "steps": [
            "Make dough: dissolve yeast in warm water, mix with flour, olive oil, salt. Knead 8 min.",
            "Let dough rise covered for 30 min (or overnight in fridge for best results).",
            "Preheat oven to highest setting (500°F/260°C) with a baking stone or sheet inside.",
            "Roll out dough thin, spread crushed tomatoes, add garlic.",
            "Tear mozzarella over the top. Bake 8-10 min until crust is golden.",
            "Top with fresh basil and a drizzle of olive oil. Slice and devour!",
        ],
        "tags": ["italian", "baking", "family", "weekend", "vegetarian"],
        "emoji": "🍕",
    },
    {
        "name": "Avocado Toast with Egg",
        "category": "Breakfast",
        "time": "10 min",
        "difficulty": "Easy",
        "ingredients": ["bread", "avocado", "eggs", "lemon", "red pepper flakes", "salt", "olive oil"],
        "steps": [
            "Toast bread to your desired crunch level.",
            "Mash avocado with a fork, add lemon juice, salt.",
            "Fry or poach an egg to your liking.",
            "Spread avocado generously on toast.",
            "Top with the egg and sprinkle red pepper flakes on top.",
            "Drizzle with olive oil. Instagram it before eating (optional but recommended).",
        ],
        "tags": ["breakfast", "trendy", "healthy", "quick", "vegetarian"],
        "emoji": "🥑",
    },
    {
        "name": "Chicken Quesadilla",
        "category": "Lunch",
        "time": "15 min",
        "difficulty": "Easy",
        "ingredients": ["chicken breast", "tortilla", "cheese", "bell pepper", "onion", "sour cream", "salsa", "garlic"],
        "steps": [
            "Season and cook chicken breast, then shred or slice thin.",
            "Sauté sliced bell pepper and onion until soft.",
            "Place a tortilla in a hot skillet, sprinkle cheese on half.",
            "Add chicken, veggies, and more cheese. Fold tortilla in half.",
            "Cook until golden and crispy on both sides, about 3 min per side.",
            "Serve with sour cream, salsa, and guacamole on the side.",
        ],
        "tags": ["mexican", "quick", "kid-friendly", "comfort food"],
        "emoji": "🫔",
    },
    {
        "name": "Chocolate Mug Cake",
        "category": "Dessert",
        "time": "5 min",
        "difficulty": "Easy",
        "ingredients": ["flour", "cocoa powder", "sugar", "egg", "milk", "butter", "vanilla", "chocolate chips"],
        "steps": [
            "In a large microwave-safe mug, mix flour, cocoa powder, and sugar.",
            "Add egg, milk, melted butter, and vanilla. Stir until smooth.",
            "Fold in chocolate chips (this is the most important step).",
            "Microwave on high for 90 seconds to 2 minutes (depends on your microwave).",
            "The cake should be set but still slightly gooey in the center.",
            "Top with whipped cream or ice cream. Eat right from the mug!",
        ],
        "tags": ["dessert", "quick", "single-serving", "chocolate", "comfort"],
        "emoji": "🍫",
    },
    {
        "name": "Garlic Noodles",
        "category": "Dinner",
        "time": "15 min",
        "difficulty": "Easy",
        "ingredients": ["spaghetti", "butter", "garlic", "soy sauce", "oyster sauce", "parmesan", "green onion"],
        "steps": [
            "Cook spaghetti according to package directions. Drain.",
            "Melt butter in a large pan. Add a LOT of minced garlic, cook until fragrant.",
            "Add soy sauce and oyster sauce, stir to combine.",
            "Toss in the cooked noodles and coat evenly.",
            "Sprinkle with parmesan and chopped green onions.",
            "These will be the best noodles you've ever had. No exaggeration.",
        ],
        "tags": ["asian-fusion", "pasta", "quick", "comfort food", "vegetarian"],
        "emoji": "🍜",
    },
    {
        "name": "Berry Parfait",
        "category": "Breakfast",
        "time": "5 min",
        "difficulty": "Easy",
        "ingredients": ["yogurt", "granola", "berries", "honey", "vanilla"],
        "steps": [
            "In a glass or bowl, layer a spoonful of yogurt.",
            "Add a layer of granola.",
            "Add a layer of mixed berries.",
            "Repeat layers until the glass is full.",
            "Drizzle honey on top and add a drop of vanilla.",
            "Grab a spoon and enjoy your Instagram-worthy breakfast!",
        ],
        "tags": ["breakfast", "healthy", "no-cook", "layered", "vegetarian"],
        "emoji": "🫐",
    },
    {
        "name": "Beef Tacos",
        "category": "Dinner",
        "time": "20 min",
        "difficulty": "Easy",
        "ingredients": ["ground beef", "tortilla", "cheese", "lettuce", "tomato", "onion", "sour cream", "cumin", "chili powder", "garlic"],
        "steps": [
            "Brown ground beef in a skillet. Drain excess fat.",
            "Add cumin, chili powder, and minced garlic. Cook 2 more minutes.",
            "Warm tortillas in a dry pan or directly over a gas flame.",
            "Dice lettuce, tomato, and onion for toppings.",
            "Assemble: fill tortillas with beef, cheese, and all the toppings.",
            "Add sour cream and hot sauce. Taco Tuesday just leveled up!",
        ],
        "tags": ["mexican", "family", "quick", "protein", "party"],
        "emoji": "🌮",
    },
    {
        "name": "Mushroom Risotto",
        "category": "Dinner",
        "time": "35 min",
        "difficulty": "Medium",
        "ingredients": ["rice", "mushrooms", "onion", "garlic", "butter", "parmesan", "vegetable broth", "white wine", "olive oil"],
        "steps": [
            "Heat vegetable broth in a pot and keep it warm on low.",
            "Sauté sliced mushrooms in butter until golden. Set aside.",
            "In the same pan, cook diced onion and garlic until soft.",
            "Add rice and stir 1 minute until edges are translucent.",
            "Pour in white wine and stir until absorbed.",
            "Add warm broth one ladle at a time, stirring constantly. Wait until absorbed before adding more.",
            "After about 18 minutes, stir in mushrooms, butter, and parmesan.",
            "Season to taste. Garnish with extra parmesan and parsley.",
        ],
        "tags": ["italian", "comfort food", "vegetarian", "cozy", "weekend"],
        "emoji": "🍄",
    },
    {
        "name": "Peanut Butter Banana Wrap",
        "category": "Snack",
        "time": "5 min",
        "difficulty": "Easy",
        "ingredients": ["tortilla", "peanut butter", "banana", "honey", "granola", "cinnamon"],
        "steps": [
            "Spread peanut butter evenly over a tortilla.",
            "Place a whole banana along one edge.",
            "Drizzle honey, sprinkle granola and cinnamon on top.",
            "Roll up the tortilla tightly around the banana.",
            "Slice in half at an angle for maximum presentation points.",
            "A perfect on-the-go snack or midnight fuel!",
        ],
        "tags": ["snack", "no-cook", "quick", "kid-friendly", "vegetarian"],
        "emoji": "🌯",
    },
    {
        "name": "Lemon Herb Salmon",
        "category": "Dinner",
        "time": "20 min",
        "difficulty": "Medium",
        "ingredients": ["salmon", "lemon", "garlic", "butter", "dill", "olive oil", "salt", "black pepper"],
        "steps": [
            "Preheat oven to 400°F (200°C).",
            "Place salmon fillets on a lined baking sheet.",
            "Drizzle with olive oil, season with salt, pepper, and minced garlic.",
            "Top each fillet with thin lemon slices, butter pats, and fresh dill.",
            "Bake 12-15 minutes until salmon flakes easily with a fork.",
            "Serve with roasted vegetables or a fresh salad.",
        ],
        "tags": ["seafood", "healthy", "protein", "elegant", "omega-3"],
        "emoji": "🐟",
    },
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def similarity(a: str, b: str) -> float:
    """Simple fuzzy match ratio between two strings."""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def find_ingredient_match(user_ingredient: str, recipe_ingredient: str) -> bool:
    """Check if user ingredient matches a recipe ingredient fuzzily."""
    # Direct substring check
    if user_ingredient in recipe_ingredient or recipe_ingredient in user_ingredient:
        return True
    # Fuzzy similarity
    if similarity(user_ingredient, recipe_ingredient) >= 0.7:
        return True
    # Word overlap
    user_words = set(user_ingredient.split())
    recipe_words = set(recipe_ingredient.split())
    if user_words & recipe_words:
        return True
    return False


def match_recipes(user_ingredients: list[str], exclude: list[str] | None = None) -> list[dict]:
    """Return recipes sorted by best ingredient match."""
    results = []
    exclusions = [e.lower() for e in (exclude or [])]

    for recipe in RECIPES:
        matched = []
        missing = []
        exclude_hit = []

        for ri in recipe["ingredients"]:
            is_matched = any(find_ingredient_match(ui, ri) for ui in user_ingredients)
            if is_matched:
                matched.append(ri)
            else:
                missing.append(ri)

            # Check exclusions
            is_excluded = any(
                find_ingredient_match(ex, ri) for ex in exclusions
            )
            if is_excluded and is_matched:
                exclude_hit.append(ri)

        excluded = len(exclude_hit) > 0

        results.append({
            "recipe": recipe,
            "matched": matched,
            "missing": missing,
            "match_ratio": len(matched) / len(recipe["ingredients"]),
            "excluded": excluded,
        })

    # Sort: non-excluded first, then by match ratio descending
    results.sort(key=lambda r: (-int(not r["excluded"]), r["match_ratio"]), reverse=True)
    return results


# ---------------------------------------------------------------------------
# Terminal output helpers
# ---------------------------------------------------------------------------

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BG_BLUE = "\033[44m"


def supports_color() -> bool:
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


def c(text: str, *codes: str) -> str:
    if not supports_color():
        return text
    return "".join(codes) + text + RESET


def print_banner():
    banner = r"""
    ╔══════════════════════════════════════════╗
    ║   🍳  P A N T R Y   C H E F  🍳         ║
    ║   What's in your kitchen? Let's cook!    ║
    ╚══════════════════════════════════════════╝"""
    print(c(banner, CYAN, BOLD))


def print_recipe_card(result: dict, index: int):
    recipe = result["recipe"]
    matched = result["matched"]
    missing = result["missing"]
    ratio = result["match_ratio"]
    excluded = result["excluded"]

    # Match percentage bar
    pct = int(ratio * 100)
    bar_filled = int(pct / 5)
    bar = "█" * bar_filled + "░" * (20 - bar_filled)

    if pct >= 80:
        bar_color = GREEN
    elif pct >= 50:
        bar_color = YELLOW
    else:
        bar_color = RED

    excl_tag = c(" ⚠️ EXCLUDED BY FILTER", YELLOW, BOLD) if excluded else ""

    print(f"\n  {recipe['emoji']}  {c(recipe['name'], BOLD, WHITE)}{excl_tag}")
    print(f"  {'─' * 50}")
    print(f"  {c('Category:', DIM)} {recipe['category']}   {c('Time:', DIM)} {recipe['time']}   {c('Difficulty:', DIM)} {recipe['difficulty']}")
    print(f"  {c('Match:', DIM)} [{c(bar, bar_color)}] {c(f'{pct}%', bar_color, BOLD)}  ({len(matched)}/{len(recipe['ingredients'])} ingredients)")

    print(f"  {c('✅ Have:', GREEN)} {', '.join(matched)}")
    if missing:
        print(f"  {c('🛒 Need:', RED)} {', '.join(missing)}")
    print(f"  {c('🏷️  Tags:', DIM)} {', '.join(recipe['tags'])}")


def print_recipe_detail(recipe: dict):
    print(f"\n  {c('━' * 52, CYAN)}")
    print(f"  {c(recipe['emoji'] + '  ' + recipe['name'], BOLD, CYAN, BG_BLUE)}")
    print(f"  {c('━' * 52, CYAN)}")
    print(f"\n  {c('🕐 Time:', BOLD)} {recipe['time']}  |  {c('📊 Difficulty:', BOLD)} {recipe['difficulty']}  |  {c('📂 Category:', BOLD)} {recipe['category']}")
    print(f"\n  {c('📋 INGREDIENTS:', BOLD, YELLOW)}")
    for i, ing in enumerate(recipe["ingredients"], 1):
        print(f"     {c(str(i) + '.', DIM)} {ing}")

    print(f"\n  {c('👨‍🍳 STEPS:', BOLD, GREEN)}")
    for i, step in enumerate(recipe["steps"], 1):
        print(f"     {c(str(i) + '.', BOLD, WHITE)} {step}")

    print(f"\n  {c('🏷️  Tags:', DIM)} {', '.join(recipe['tags'])}")
    print(f"  {c('━' * 52, CYAN)}\n")


# ---------------------------------------------------------------------------
# Interactive mode
# ---------------------------------------------------------------------------

def run_interactive():
    print_banner()

    available_categories = sorted(set(r["category"] for r in RECIPES))
    available_tags = sorted(set(tag for r in RECIPES for tag in r["tags"]))

    print(f"\n  {c('📂 Categories:', BOLD)} {', '.join(available_categories)}")
    print(f"  {c('🏷️  Tags:', BOLD)} {', '.join(available_tags[:15])}")
    if len(available_tags) > 15:
        print(f"     {c(', '.join(available_tags[15:]), DIM)}")

    print(f"\n  {c('─' * 52, DIM)}")
    print(f"  {c('💡 Tip:', BOLD)} Enter ingredients you have, separated by commas.")
    print(f"        You can also add --exclude <ingredient> to filter out allergens.")
    print()

    while True:
        try:
            raw = input(c("  🥕 Your ingredients: ", BOLD, GREEN)).strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n\n  {c('👋 Happy cooking! Bye!', CYAN)}\n")
            break

        if not raw:
            continue

        if raw.lower() in ("quit", "exit", "q"):
            print(f"\n  {c('👋 Happy cooking! Bye!', CYAN)}\n")
            break

        # Parse --exclude
        parts = raw.split(" --exclude ")
        ingredients_str = parts[0]
        exclude_strs = parts[1:] if len(parts) > 1 else []

        ingredients = [i.strip().lower() for i in ingredients_str.split(",") if i.strip()]
        excludes = []
        for ex_str in exclude_strs:
            excludes.extend([e.strip().lower() for e in ex_str.split(",") if e.strip()])

        if not ingredients:
            print(c("  ⚠️  Please enter at least one ingredient.\n", YELLOW))
            continue

        results = match_recipes(ingredients, exclude=excludes)

        # Filter: show recipes with at least 30% match, push excluded to bottom
        good_results = [r for r in results if r["match_ratio"] >= 0.3 and not r["excluded"]]
        excluded_results = [r for r in results if r["match_ratio"] >= 0.3 and r["excluded"]]
        poor_results = [r for r in results if r["match_ratio"] < 0.3]

        if not good_results and not excluded_results:
            print(f"\n  {c('😅 No recipes matched well.', YELLOW)} Try different ingredients?\n")
            if poor_results[:3]:
                print(f"  {c('Closest attempts:', DIM)}")
                for r in poor_results[:3]:
                    print(f"    {r['recipe']['emoji']} {r['recipe']['name']} — {int(r['match_ratio']*100)}% match")
            print()
            continue

        # Show results
        display_results = good_results[:5]
        if display_results:
            print(f"\n  {c('═══ 🎉 TOP RECIPE SUGGESTIONS ═══', BOLD, MAGENTA)}")
            for i, result in enumerate(display_results, 1):
                print_recipe_card(result, i)

        if excluded_results:
            print(f"\n  {c('── Recipes excluded by your filter:', YELLOW, DIM)}")
            for result in excluded_results[:3]:
                r = result["recipe"]
                print(f"    {r['emoji']} {r['name']} ({int(result['match_ratio']*100)}% match) — excluded ingredient in: {', '.join(result['matched'])}")

        # Quick details prompt
        if display_results:
            print(f"\n  {c('💡 Enter a recipe number for details (or Enter to skip):', DIM)}", end="")
            try:
                choice = input(c(" ", CYAN)).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n  {c('👋 Happy cooking! Bye!', CYAN)}\n")
                break

            if choice.isdigit() and 1 <= int(choice) <= len(display_results):
                print_recipe_detail(display_results[int(choice) - 1]["recipe"])

        print(f"  {c('─' * 52, DIM)}")
        print()


# ---------------------------------------------------------------------------
# CLI mode
# ---------------------------------------------------------------------------

def run_cli(args: list[str]):
    """Non-interactive mode for scripting and quick lookups."""
    ingredients = []
    excludes = []
    show_detail = None
    list_all = False
    i = 0

    while i < len(args):
        if args[i] == "--exclude" and i + 1 < len(args):
            excludes.extend(e.strip().lower() for e in args[i + 1].split(",") if e.strip())
            i += 2
        elif args[i] == "--detail" and i + 1 < len(args):
            show_detail = args[i + 1]
            i += 2
        elif args[i] == "--list":
            list_all = True
            i += 1
        elif args[i] == "--help" or args[i] == "-h":
            print(__doc__)
            print("\nUsage:")
            print("  python pantrychef.py                          # Interactive mode")
            print("  pantrychef chicken,rice,soy sauce            # Quick search")
            print("  pantrychef tomato,cheese,basil --exclude onion  # Search excluding")
            print("  pantrychef --detail 'Spaghetti Carbonara'     # Show full recipe")
            print("  pantrychef --list                             # List all recipes")
            print("  pantrychef --json chicken,eggs               # Output as JSON")
            return
        elif args[i] == "--json":
            # Everything after --json are ingredients
            if i + 1 < len(args):
                ingredients.extend(e.strip().lower() for e in args[i + 1].split(",") if e.strip())
            results = match_recipes(ingredients, exclude=excludes)
            output = []
            for r in results[:5]:
                output.append({
                    "name": r["recipe"]["name"],
                    "emoji": r["recipe"]["emoji"],
                    "match_pct": int(r["match_ratio"] * 100),
                    "matched": r["matched"],
                    "missing": r["missing"],
                    "time": r["recipe"]["time"],
                    "difficulty": r["recipe"]["difficulty"],
                    "category": r["recipe"]["category"],
                })
            print(json.dumps(output, indent=2))
            return
        else:
            ingredients.extend(e.strip().lower() for e in args[i].split(",") if e.strip())
            i += 1

    if list_all:
        print_banner()
        print(f"\n  {c('📚 ALL RECIPES:', BOLD, CYAN)}\n")
        for r in RECIPES:
            print(f"  {r['emoji']} {c(r['name'], BOLD)} — {r['time']} — {len(r['ingredients'])} ingredients")
            print(f"     {c(', '.join(r['tags']), DIM)}")
        print(f"\n  {c(f'Total: {len(RECIPES)} recipes', DIM)}")
        return

    if show_detail:
        # Find recipe by name (fuzzy)
        for recipe in RECIPES:
            if similarity(show_detail, recipe["name"]) >= 0.5:
                print_recipe_detail(recipe)
                return
        print(c(f"  ❌ Recipe '{show_detail}' not found. Try --list to see all recipes.", RED))
        return

    if not ingredients:
        # No args — start interactive
        run_interactive()
        return

    results = match_recipes(ingredients, exclude=excludes)
    good = [r for r in results if r["match_ratio"] >= 0.3 and not r["excluded"]]

    print_banner()
    print(f"\n  {c('🥕 Your ingredients:', BOLD)} {', '.join(ingredients)}")
    if excludes:
        print(f"  {c('🚫 Excluding:', YELLOW, BOLD)} {', '.join(excludes)}")

    if not good:
        print(f"\n  {c('😅 No good matches found. Try more ingredients!', YELLOW)}")
        poor = [r for r in results if r["match_ratio"] >= 0.15][:3]
        if poor:
            print(f"\n  {c('Closest attempts:', DIM)}")
            for r in poor:
                print(f"    {r['recipe']['emoji']} {r['recipe']['name']} — {int(r['match_ratio']*100)}% match")
            print(f"    {c('Matched:', GREEN)} {', '.join(r['matched'])}")
            print(f"    {c('Missing:', RED)} {', '.join(r['missing'])}")
        return

    print(f"\n  {c('═══ 🎉 TOP RECIPE SUGGESTIONS ═══', BOLD, MAGENTA)}")
    for i, result in enumerate(good[:5], 1):
        print_recipe_card(result, i)

    print()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) > 1:
        run_cli(sys.argv[1:])
    else:
        run_interactive()


if __name__ == "__main__":
    main()
