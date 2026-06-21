#!/usr/bin/env python3
"""
PantryChef — Turn what you have into what you crave.
A CLI recipe suggestion engine based on pantry ingredients.

Version: 2.0.0
"""

import json
import random
import sys
import os
import hashlib
from datetime import date
from pathlib import Path
from difflib import SequenceMatcher
from collections import Counter

# ---------------------------------------------------------------------------
# Version
# ---------------------------------------------------------------------------

__version__ = "3.0.0"
__author__ = "IndraTensei"

# ---------------------------------------------------------------------------
# Built-in recipe database
# ---------------------------------------------------------------------------

# Default servings for each recipe (used for scaling)
# Calorie estimates per serving
RECIPES = [
    {
        "name": "Classic Spaghetti Carbonara",
        "category": "Dinner",
        "time": "20 min",
        "difficulty": "Easy",
        "servings": 4,
        "calories_per_serving": 650,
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
        "servings": 4,
        "calories_per_serving": 320,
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
        "servings": 4,
        "calories_per_serving": 480,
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
        "servings": 2,
        "calories_per_serving": 280,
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
        "servings": 6,
        "calories_per_serving": 220,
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
        "servings": 1,
        "calories_per_serving": 380,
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
        "servings": 2,
        "calories_per_serving": 350,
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
        "servings": 4,
        "calories_per_serving": 180,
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
        "servings": 4,
        "calories_per_serving": 420,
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
        "servings": 1,
        "calories_per_serving": 450,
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
        "servings": 4,
        "calories_per_serving": 550,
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
        "servings": 1,
        "calories_per_serving": 380,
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
        "servings": 2,
        "calories_per_serving": 520,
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
        "servings": 1,
        "calories_per_serving": 410,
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
        "servings": 4,
        "calories_per_serving": 440,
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
        "servings": 1,
        "calories_per_serving": 290,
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
        "servings": 4,
        "calories_per_serving": 520,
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
        "servings": 4,
        "calories_per_serving": 480,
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
        "servings": 1,
        "calories_per_serving": 420,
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
        "servings": 2,
        "calories_per_serving": 420,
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
    {
        "name": "Thai Green Curry",
        "category": "Dinner",
        "time": "30 min",
        "difficulty": "Medium",
        "servings": 4,
        "calories_per_serving": 520,
        "protein_g": 28,
        "carbs_g": 35,
        "fat_g": 28,
        "fiber_g": 4,
        "ingredients": ["chicken breast", "coconut milk", "green curry paste", "bell pepper", "bamboo shoots", "thai basil", "fish sauce", "sugar", "jasmine rice"],
        "steps": [
            "Cook jasmine rice according to package directions.",
            "Heat a splash of oil in a wok or deep pan over medium-high heat.",
            "Add green curry paste and stir for 1 minute until fragrant.",
            "Pour in coconut milk and bring to a gentle simmer.",
            "Add sliced chicken breast and cook 5-6 minutes until done.",
            "Add bell pepper and bamboo shoots, cook 3 more minutes.",
            "Season with fish sauce and a pinch of sugar.",
            "Finish with Thai basil leaves. Serve over jasmine rice.",
        ],
        "tags": ["thai", "curry", "spicy", "comfort food", "protein"],
        "emoji": "🍛",
    },
    {
        "name": "Mediterranean Chickpea Bowl",
        "category": "Lunch",
        "time": "15 min",
        "difficulty": "Easy",
        "servings": 2,
        "calories_per_serving": 450,
        "protein_g": 18,
        "carbs_g": 55,
        "fat_g": 18,
        "fiber_g": 12,
        "ingredients": ["chickpeas", "cucumber", "tomato", "red onion", "feta cheese", "olive oil", "lemon", "parsley", "pita bread"],
        "steps": [
            "Drain and rinse chickpeas. Pat dry with a paper towel.",
            "Dice cucumber, tomato, and red onion into small cubes.",
            "Combine chickpeas and veggies in a bowl.",
            "Whisk olive oil, lemon juice, salt, and pepper for the dressing.",
            "Pour dressing over the bowl and toss gently.",
            "Crumble feta cheese on top and garnish with fresh parsley.",
            "Serve with warm pita bread on the side.",
        ],
        "tags": ["mediterranean", "vegetarian", "healthy", "bowl", "no-cook", "high-fiber"],
        "emoji": "🥙",
    },
    {
        "name": "Banana Oat Muffins",
        "category": "Breakfast",
        "time": "25 min",
        "difficulty": "Easy",
        "servings": 12,
        "calories_per_serving": 180,
        "protein_g": 4,
        "carbs_g": 28,
        "fat_g": 6,
        "fiber_g": 3,
        "ingredients": ["banana", "oats", "eggs", "honey", "butter", "baking powder", "cinnamon", "vanilla", "walnuts"],
        "steps": [
            "Preheat oven to 350°F (175°C). Line a muffin tin with paper cups.",
            "Mash ripe bananas in a large bowl until smooth.",
            "Mix in eggs, melted butter, honey, and vanilla.",
            "Add oats, baking powder, cinnamon, and a pinch of salt. Stir until combined.",
            "Fold in chopped walnuts.",
            "Divide batter evenly among 12 muffin cups.",
            "Bake 18-22 minutes until a toothpick comes out clean.",
            "Cool 5 minutes before eating. Store extras in an airtight container for up to 5 days.",
        ],
        "tags": ["breakfast", "baking", "meal-prep", "kid-friendly", "vegetarian"],
        "emoji": "🧁",
    },
    {
        "name": "Black Bean Tacos",
        "category": "Dinner",
        "time": "15 min",
        "difficulty": "Easy",
        "servings": 4,
        "calories_per_serving": 380,
        "protein_g": 16,
        "carbs_g": 48,
        "fat_g": 12,
        "fiber_g": 14,
        "ingredients": ["black beans", "tortilla", "avocado", "lime", "cilantro", "red onion", "cumin", "chili powder", "garlic", "salsa"],
        "steps": [
            "Heat black beans in a saucepan with cumin, chili powder, and minced garlic.",
            "Mash half the beans lightly for a creamy texture. Keep the rest whole.",
            "Dice red onion and chop cilantro. Slice avocado.",
            "Warm tortillas in a dry pan.",
            "Fill tortillas with seasoned black beans.",
            "Top with diced onion, cilantro, avocado, and a squeeze of lime.",
            "Add salsa to taste. Fold and enjoy!",
        ],
        "tags": ["mexican", "vegetarian", "high-fiber", "quick", "protein", "healthy"],
        "emoji": "🌮",
    },
    {
        "name": "Minestrone Soup",
        "category": "Lunch",
        "time": "40 min",
        "difficulty": "Easy",
        "servings": 8,
        "calories_per_serving": 250,
        "protein_g": 12,
        "carbs_g": 38,
        "fat_g": 5,
        "fiber_g": 9,
        "ingredients": ["onion", "carrot", "celery", "garlic", "tomato", "kidney beans", "pasta", "vegetable broth", "spinach", "olive oil", "parmesan"],
        "steps": [
            "Dice onion, carrot, and celery (the classic mirepoix). Mince garlic.",
            "Heat olive oil in a large pot. Saute mirepoix 5 minutes until soft.",
            "Add garlic, cook 1 minute more.",
            "Add crushed tomatoes, vegetable broth, and a bay leaf. Bring to a boil.",
            "Reduce heat and simmer 15 minutes.",
            "Add drained kidney beans and small pasta (ditalini works great).",
            "Cook until pasta is al dente, about 10 minutes.",
            "Stir in fresh spinach until wilted. Season with salt and pepper.",
            "Serve with grated parmesan and a drizzle of olive oil.",
        ],
        "tags": ["italian", "soup", "vegetarian", "meal-prep", "high-fiber", "healthy", "comfort food"],
        "emoji": "🍲",
    },
]


# ---------------------------------------------------------------------------
# Config file support (~/.pantrychef.json)
# ---------------------------------------------------------------------------

CONFIG_PATH = Path.home() / ".pantrychef.json"


def load_config() -> dict:
    """Load user config from ~/.pantrychef.json if it exists."""
    if CONFIG_PATH.exists():
        try:
            with open(CONFIG_PATH) as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def save_config(config: dict):
    """Save user config to ~/.pantrychef.json."""
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)


def init_config_interactive():
    """Walk the user through creating a config file."""
    print(c("\n  🛠️  PantryChef Config Setup", BOLD, CYAN))
    print(f"  Config will be saved to: {CONFIG_PATH}\n")

    config = {}

    # Default exclusions
    excl = input(c("  🚫 Ingredients to always exclude (comma-separated, or Enter to skip): ", YELLOW)).strip()
    if excl:
        config["default_excludes"] = [e.strip().lower() for e in excl.split(",") if e.strip()]

    # Favorite ingredients
    fav = input(c("  ⭐ Favorite/pantry staples (comma-separated, or Enter to skip): ", GREEN)).strip()
    if fav:
        config["favorite_ingredients"] = [e.strip().lower() for e in fav.split(",") if e.strip()]

    # Dietary preference
    diet = input(c("  🥗 Dietary preference (vegetarian/vegan/none): ", CYAN)).strip().lower()
    if diet in ("vegetarian", "vegan"):
        config["dietary_preference"] = diet

    # Default servings
    serv = input(c("  👥 Default servings (number, or Enter for 4): ", WHITE)).strip()
    if serv.isdigit() and int(serv) > 0:
        config["default_servings"] = int(serv)
    else:
        config["default_servings"] = 4

    save_config(config)
    print(c(f"\n  ✅ Config saved to {CONFIG_PATH}\n", GREEN, BOLD))
    return config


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


def get_recipe_of_the_day() -> dict:
    """Deterministically pick a recipe of the day based on the date."""
    today = date.today().isoformat()
    # Use hash of the date to pick a recipe
    h = int(hashlib.md5(today.encode()).hexdigest(), 16)
    idx = h % len(RECIPES)
    return RECIPES[idx]


def generate_shopping_list(results: list[dict], top_n: int = 5) -> dict[str, int]:
    """Generate a consolidated shopping list from missing ingredients across top N results."""
    missing_counter: Counter = Counter()
    for r in results[:top_n]:
        for ing in r["missing"]:
            missing_counter[ing] += 1
    return dict(missing_counter.most_common())


def scale_recipe(recipe: dict, target_servings: int) -> dict:
    """Return a copy of the recipe scaled to the target number of servings."""
    original = recipe.get("servings", 4)
    if original <= 0:
        original = 4
    factor = target_servings / original

    scaled = dict(recipe)
    scaled["servings"] = target_servings
    scaled["original_servings"] = original
    scaled["scaled"] = True
    scaled["scale_factor"] = factor

    # Scale calories
    if "calories_per_serving" in recipe:
        scaled["total_calories"] = round(recipe["calories_per_serving"] * target_servings)

    # Scale time (rough estimate: prep time scales sub-linearly)
    time_str = recipe.get("time", "")
    time_num = ""
    for ch in time_str:
        if ch.isdigit():
            time_num += ch
    if time_num:
        original_min = int(time_num)
        # Scale sub-linearly: base time + scaled portion
        base_time = original_min * 0.3  # 30% is fixed prep
        scaled_min = round(base_time + original_min * 0.7 * factor)
        scaled["time"] = time_str.replace(time_num, str(scaled_min))

    return scaled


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


def print_recipe_card(result: dict, index: int, servings: int | None = None):
    recipe = result["recipe"]
    matched = result["matched"]
    missing = result["missing"]
    ratio = result["match_ratio"]
    excluded = result["excluded"]

    # Scale if needed
    display_recipe = recipe
    if servings and servings != recipe.get("servings", 4):
        display_recipe = scale_recipe(recipe, servings)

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

    # Calorie info
    cal_info = ""
    if "calories_per_serving" in display_recipe:
        cal = display_recipe["calories_per_serving"]
        if "total_calories" in display_recipe:
            cal_info = f"   {c('🔥 Calories:', DIM)} ~{display_recipe['total_calories']} total ({cal}/serving)"
        else:
            cal_info = f"   {c('🔥 Calories:', DIM)} ~{cal}/serving"

    # Servings info
    serv_info = ""
    if "scaled" in display_recipe:
        serv_info = f"   {c('👥 Servings:', DIM)} {display_recipe['servings']} (scaled from {display_recipe['original_servings']})"
    else:
        serv_info = f"   {c('👥 Servings:', DIM)} {display_recipe.get('servings', '?')}"

    print(f"\n  {display_recipe['emoji']}  {c(display_recipe['name'], BOLD, WHITE)}{excl_tag}")
    print(f"  {'─' * 50}")
    print(f"  {c('Category:', DIM)} {display_recipe['category']}   {c('Time:', DIM)} {display_recipe['time']}   {c('Difficulty:', DIM)} {display_recipe['difficulty']}")
    print(f"  {c('Match:', DIM)} [{c(bar, bar_color)}] {c(f'{pct}%', bar_color, BOLD)}  ({len(matched)}/{len(recipe['ingredients'])} ingredients)")
    print(serv_info)
    if cal_info:
        print(cal_info)

    print(f"  {c('✅ Have:', GREEN)} {', '.join(matched)}")
    if missing:
        print(f"  {c('🛒 Need:', RED)} {', '.join(missing)}")
    print(f"  {c('🏷️  Tags:', DIM)} {', '.join(display_recipe['tags'])}")


def print_recipe_detail(recipe: dict, servings: int | None = None):
    display_recipe = recipe
    if servings and servings != recipe.get("servings", 4):
        display_recipe = scale_recipe(recipe, servings)

    print(f"\n  {c('━' * 52, CYAN)}")
    print(f"  {c(display_recipe['emoji'] + '  ' + display_recipe['name'], BOLD, CYAN, BG_BLUE)}")
    print(f"  {c('━' * 52, CYAN)}")

    # Meta info line
    meta_parts = [f"{c('🕐 Time:', BOLD)} {display_recipe['time']}"]
    meta_parts.append(f"{c('📊 Difficulty:', BOLD)} {display_recipe['difficulty']}")
    meta_parts.append(f"{c('📂 Category:', BOLD)} {display_recipe['category']}")
    if "calories_per_serving" in display_recipe:
        if "total_calories" in display_recipe:
            meta_parts.append(f"{c('🔥 Cal:', BOLD)} ~{display_recipe['total_calories']} total")
        else:
            meta_parts.append(f"{c('🔥 Cal:', BOLD)} ~{display_recipe['calories_per_serving']}/serving")
    print(f"\n  {'  |  '.join(meta_parts)}")

    # Servings
    if "scaled" in display_recipe:
        print(f"  {c('👥 Servings:', BOLD)} {display_recipe['servings']} (scaled ×{display_recipe['scale_factor']:.1f} from {display_recipe['original_servings']})")
    else:
        print(f"  {c('👥 Servings:', BOLD)} {display_recipe.get('servings', '?')}")

    print(f"\n  {c('📋 INGREDIENTS:', BOLD, YELLOW)}")
    for i, ing in enumerate(display_recipe["ingredients"], 1):
        print(f"     {c(str(i) + '.', DIM)} {ing}")

    step_header = c('👨\u200d🍳 STEPS:', BOLD, GREEN)
    print(f"\n  {step_header}")
    for i, step in enumerate(display_recipe["steps"], 1):
        print(f"     {c(str(i) + '.', BOLD, WHITE)} {step}")

    print(f"\n  {c('🏷️  Tags:', DIM)} {', '.join(display_recipe['tags'])}")
    print(f"  {c('━' * 52, CYAN)}\n")


def print_shopping_list(shopping: dict[str, int], top_n: int = 5):
    """Print a formatted shopping list."""
    if not shopping:
        print(c("\n  🎉 You have everything you need!\n", GREEN))
        return

    print(f"\n  {c('🛒 SHOPPING LIST', BOLD, YELLOW)}")
    print(f"  {c('─' * 40, DIM)}")
    print(f"  {c(f'(Missing ingredients from top {top_n} recipe matches)', DIM)}\n")

    # Sort by frequency (most needed first)
    for ing, count in shopping.items():
        freq_bar = "●" * min(count, 5)
        print(f"  {c('☐', YELLOW)} {ing}  {c(freq_bar, DIM)} ({count} recipe{'s' if count > 1 else ''})")

    print(f"\n  {c(f'{len(shopping)} items needed', DIM)}")
    print()


def print_daily_recipe(recipe: dict, servings: int | None = None):
    """Print the recipe of the day with special formatting."""
    today = date.today().strftime("%A, %B %d, %Y")
    print(f"\n  {c('📅 RECIPE OF THE DAY', BOLD, MAGENTA)}")
    print(f"  {c(today, DIM)}")
    print(f"  {c('─' * 52, DIM)}")
    print_recipe_detail(recipe, servings=servings)


# ---------------------------------------------------------------------------
# Interactive mode
# ---------------------------------------------------------------------------

def run_interactive():
    print_banner()

    config = load_config()

    available_categories = sorted(set(r["category"] for r in RECIPES))
    available_tags = sorted(set(tag for r in RECIPES for tag in r["tags"]))

    # Show config info if present
    if config:
        if config.get("default_excludes"):
            print(f"  {c('🚫 Default exclusions:', DIM)} {', '.join(config['default_excludes'])}")
        if config.get("favorite_ingredients"):
            print(f"  {c('⭐ Pantry staples:', DIM)} {', '.join(config['favorite_ingredients'][:8])}")
        if config.get("dietary_preference"):
            print(f"  {c('🥗 Diet:', DIM)} {config['dietary_preference'].capitalize()}")

    print(f"\n  {c('📂 Categories:', BOLD)} {', '.join(available_categories)}")
    print(f"  {c('🏷️  Tags:', BOLD)} {', '.join(available_tags[:15])}")
    if len(available_tags) > 15:
        print(f"     {c(', '.join(available_tags[15:]), DIM)}")

    print(f"\n  {c('─' * 52, DIM)}")
    print(f"  {c('💡 Tip:', BOLD)} Enter ingredients you have, separated by commas.")
    print(f"        You can also add --exclude <ingredient> to filter out allergens.")
    print(f"        Type 'config' to set up your pantry profile.")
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

        if raw.lower() == "config":
            config = init_config_interactive()
            continue

        # Parse --exclude
        parts = raw.split(" --exclude ")
        ingredients_str = parts[0]
        exclude_strs = parts[1:] if len(parts) > 1 else []

        ingredients = [i.strip().lower() for i in ingredients_str.split(",") if i.strip()]
        excludes = []
        for ex_str in exclude_strs:
            excludes.extend([e.strip().lower() for e in ex_str.split(",") if e.strip()])

        # Add default exclusions from config
        if config.get("default_excludes"):
            excludes.extend(config["default_excludes"])

        # Add favorite ingredients from config
        if config.get("favorite_ingredients"):
            ingredients.extend(config["favorite_ingredients"])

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

        # Shopping list prompt
        if display_results:
            print(f"\n  {c('💡 Options:', DIM)}")
            print(f"     Enter a recipe number for full details")
            print(f"     Type 'shopping' to generate a shopping list")
            print(f"     Or press Enter to search again")
            try:
                choice = input(c("  ➤ ", CYAN)).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n  {c('👋 Happy cooking! Bye!', CYAN)}\n")
                break

            if choice.lower() == "shopping":
                shopping = generate_shopping_list(display_results)
                print_shopping_list(shopping)
            elif choice.isdigit() and 1 <= int(choice) <= len(display_results):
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
    shopping_list = False
    daily = False
    servings = None
    max_calories = None
    min_calories = None
    category_filter = None
    meal_plan = False
    nutrition = False
    i = 0

    # Load config for defaults
    config = load_config()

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
        elif args[i] == "--shopping-list":
            shopping_list = True
            i += 1
        elif args[i] == "--daily":
            daily = True
            i += 1
        elif args[i] == "--serves" and i + 1 < len(args):
            try:
                servings = int(args[i + 1])
                if servings < 1:
                    servings = 1
            except ValueError:
                servings = None
            i += 2
        elif args[i] == "--max-calories" and i + 1 < len(args):
            try:
                max_calories = int(args[i + 1])
            except ValueError:
                pass
            i += 2
        elif args[i] == "--min-calories" and i + 1 < len(args):
            try:
                min_calories = int(args[i + 1])
            except ValueError:
                pass
            i += 2
        elif args[i] == "--category" and i + 1 < len(args):
            category_filter = args[i + 1].strip().title()
            i += 2
        elif args[i] == "--meal-plan":
            meal_plan = True
            i += 1
        elif args[i] == "--nutrition":
            nutrition = True
            i += 1
        elif args[i] == "--config":
            init_config_interactive()
            return
        elif args[i] == "--version" or args[i] == "-v":
            print(f"PantryChef v{__version__} by {__author__}")
            return
        elif args[i] == "--help" or args[i] == "-h":
            print(__doc__)
            print(f"Version: {__version__}")
            print("\nUsage:")
            print("  python pantrychef.py                          # Interactive mode")
            print("  pantrychef chicken,rice,soy sauce            # Quick search")
            print("  pantrychef tomato,cheese,basil --exclude onion  # Search excluding")
            print("  pantrychef --detail 'Spaghetti Carbonara'     # Show full recipe")
            print("  pantrychef --list                             # List all recipes")
            print("  pantrychef --json chicken,eggs               # Output as JSON")
            print("  pantrychef --shopping-list chicken,rice       # Generate shopping list")
            print("  pantrychef --daily                            # Recipe of the day")
            print("  pantrychef --daily --serves 6                 # Recipe of the day, scaled")
            print("  pantrychef chicken,rice --serves 2            # Scale to 2 servings")
            print("  pantrychef --max-calories 400 chicken         # Filter by max calories")
            print("  pantrychef --min-calories 300 --max-calories 500  # Calorie range")
            print("  pantrychef --category Dinner chicken              # Filter by category")
            print("  pantrychef --meal-plan                             # Generate weekly meal plan")
            print("  pantrychef --nutrition chicken,rice                # Show nutrition breakdown")
            print("  pantrychef --config                           # Set up pantry profile")
            print("  pantrychef --version                          # Show version")
            return
        elif args[i] == "--json":
            # Everything after --json are ingredients
            if i + 1 < len(args):
                ingredients.extend(e.strip().lower() for e in args[i + 1].split(",") if e.strip())
            results = match_recipes(ingredients, exclude=excludes)
            output = []
            for r in results[:5]:
                entry = {
                    "name": r["recipe"]["name"],
                    "emoji": r["recipe"]["emoji"],
                    "match_pct": int(r["match_ratio"] * 100),
                    "matched": r["matched"],
                    "missing": r["missing"],
                    "time": r["recipe"]["time"],
                    "difficulty": r["recipe"]["difficulty"],
                    "category": r["recipe"]["category"],
                    "servings": r["recipe"].get("servings", None),
                    "calories_per_serving": r["recipe"].get("calories_per_serving", None),
                    "tags": r["recipe"]["tags"],
                }
                if servings:
                    scaled = scale_recipe(r["recipe"], servings)
                    entry["scaled_servings"] = servings
                    entry["total_calories"] = scaled.get("total_calories", None)
                    entry["scaled_time"] = scaled.get("time", None)
                output.append(entry)
            print(json.dumps(output, indent=2))
            return
        else:
            ingredients.extend(e.strip().lower() for e in args[i].split(",") if e.strip())
            i += 1

    # Apply config defaults
    if config.get("default_excludes") and not excludes:
        excludes.extend(config["default_excludes"])
    if config.get("favorite_ingredients") and not ingredients:
        ingredients.extend(config["favorite_ingredients"])
    if config.get("default_servings") and not servings:
        servings = config["default_servings"]

    # --daily: show recipe of the day
    if daily:
        recipe = get_recipe_of_the_day()
        print_daily_recipe(recipe, servings=servings)
        return

    if list_all:
        print_banner()
        print(f"\n  {c('📚 ALL RECIPES:', BOLD, CYAN)}\n")
        for r in RECIPES:
            cal_str = f" — ~{r['calories_per_serving']} cal/serving" if "calories_per_serving" in r else ""
            print(f"  {r['emoji']} {c(r['name'], BOLD)} — {r['time']} — {len(r['ingredients'])} ingredients — serves {r.get('servings', '?')}{cal_str}")
            print(f"     {c(', '.join(r['tags']), DIM)}")
        print(f"\n  {c(f'Total: {len(RECIPES)} recipes', DIM)}")
        return

    if show_detail:
        # Find recipe by name (fuzzy)
        for recipe in RECIPES:
            if similarity(show_detail, recipe["name"]) >= 0.5:
                print_recipe_detail(recipe, servings=servings)
                return
        print(c(f"  ❌ Recipe '{show_detail}' not found. Try --list to see all recipes.", RED))
        return

    if not ingredients:
        # No args — start interactive
        run_interactive()
        return

    results = match_recipes(ingredients, exclude=excludes)

    # Calorie filtering
    if max_calories is not None or min_calories is not None:
        filtered = []
        for r in results:
            cal = r["recipe"].get("calories_per_serving", None)
            if cal is not None:
                if max_calories is not None and cal > max_calories:
                    continue
                if min_calories is not None and cal < min_calories:
                    continue
            filtered.append(r)
        results = filtered

    # Category filtering
    if category_filter:
        results = [r for r in results if r["recipe"]["category"] == category_filter]

    good = [r for r in results if r["match_ratio"] >= 0.3 and not r["excluded"]]

    print_banner()
    print(f"\n  {c('🥕 Your ingredients:', BOLD)} {', '.join(ingredients)}")
    if excludes:
        print(f"  {c('🚫 Excluding:', YELLOW, BOLD)} {', '.join(excludes)}")
    if servings:
        print(f"  {c('👥 Scaling to:', BOLD)} {servings} servings")
    if max_calories is not None:
        print(f"  {c('Max calories:', BOLD)} {max_calories}/serving")
    if min_calories is not None:
        print(f"  {c('Min calories:', BOLD)} {min_calories}/serving")
    if category_filter:
        print(f"  {c('Category:', BOLD)} {category_filter}")

    # Meal plan mode
    if meal_plan:
        run_meal_plan(good, ingredients, servings)
        return

    # Nutrition summary mode
    if nutrition:
        run_nutrition_summary(good)
        return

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

    # Shopping list mode
    if shopping_list:
        print_shopping_list(generate_shopping_list(good))

    print(f"\n  {c('═══ 🎉 TOP RECIPE SUGGESTIONS ═══', BOLD, MAGENTA)}")
    for i, result in enumerate(good[:5], 1):
        print_recipe_card(result, i, servings=servings)

    print()


def run_meal_plan(good_results: list[dict], available_ingredients: list[str], servings: int | None = None):
    """Generate a weekly meal plan using the best-matched recipes."""
    from datetime import date, timedelta

    today = date.today()
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    print_banner()
    print(f"\n  {c('📆 WEEKLY MEAL PLAN', BOLD, MAGENTA)}")
    print(f"  {c('Starting from:', DIM)} {today.strftime('%A, %B %d, %Y')}")
    print(f"  {c('─' * 52, DIM)}\n")

    if len(good_results) < 3:
        print(f"  {c('Need at least 3 good recipe matches for a meal plan.', YELLOW)}")
        print(f"  Try adding more ingredients to your pantry.\n")
        return

    # Pick up to 7 unique recipes, prioritizing variety (different categories)
    meal_plan = []
    used_categories = set()
    recipe_indices_used = set()

    # First pass: one per category for variety
    for r in good_results:
        if len(meal_plan) >= 7:
            break
        cat = r["recipe"]["category"]
        if cat not in used_categories:
            meal_plan.append(r)
            used_categories.add(cat)
            recipe_indices_used.add(id(r["recipe"]))

    # Second pass: fill remaining slots
    if len(meal_plan) < 7:
        for r in good_results:
            if len(meal_plan) >= 7:
                break
            if id(r["recipe"]) not in recipe_indices_used:
                meal_plan.append(r)
                used_categories.add(r["recipe"]["category"])
                recipe_indices_used.add(id(r["recipe"]))

    # Calculate total shopping list across all meals
    all_missing = Counter()
    for entry in meal_plan:
        for ing in entry["missing"]:
            all_missing[ing] += 1

    # Print the plan
    for i, entry in enumerate(meal_plan):
        day_name = days[i]
        recipe = entry["recipe"]
        day_date = today + timedelta(days=i)

        display_recipe = recipe
        if servings and servings != recipe.get("servings", 4):
            display_recipe = scale_recipe(recipe, servings)

        cal_str = ""
        if "calories_per_serving" in display_recipe:
            if "total_calories" in display_recipe:
                cal_str = f"  {c('Cal:', DIM)} ~{display_recipe['total_calories']} total"
            else:
                cal_str = f"  {c('Cal:', DIM)} ~{display_recipe['calories_per_serving']}/serving"

        print(f"  {c(day_name, BOLD, CYAN)} {c(day_date.strftime('%b %d'), DIM)}")
        print(f"  {recipe['emoji']} {c(recipe['name'], BOLD)} — {recipe['category']} — {recipe['time']}{cal_str}")

        if entry["missing"]:
            print(f"     {c('Need:', YELLOW)} {', '.join(entry['missing'][:4])}")
            if len(entry["missing"]) > 4:
                print(f"     {c(', '.join(entry['missing'][4:]), YELLOW)}")
        print()

    # Consolidated shopping list for the week
    if all_missing:
        print(f"  {c('🛒 CONSOLIDATED WEEKLY SHOPPING LIST', BOLD, YELLOW)}")
        print(f"  {c('─' * 40, DIM)}\n")
        for ing, count in all_missing.most_common():
            freq_bar = "●" * min(count, 7)
            print(f"  {c('☐', YELLOW)} {ing}  {c(freq_bar, DIM)} ({count} meal{'s' if count > 1 else ''})")
        print(f"\n  {c(f'{len(all_missing)} unique items needed', DIM)}")
    else:
        print(f"  {c('You have everything for the whole week!', GREEN, BOLD)}")

    total_cal = sum(
        r["recipe"].get("calories_per_serving", 0)
        for r in meal_plan
        if "calories_per_serving" in r["recipe"]
    )
    if total_cal > 0:
        print(f"\n  {c('Weekly calorie estimate:', DIM)} ~{total_cal} total (~{total_cal // 7}/day avg)")
    print()


def run_nutrition_summary(results: list[dict]):
    """Display a nutrition breakdown for the top recipe matches."""
    print_banner()
    print(f"\n  {c('🥗 NUTRITION SUMMARY', BOLD, GREEN)}")
    print(f"  {c('─' * 52, DIM)}\n")

    if not results:
        print(f"  {c('No recipes to analyze. Try different ingredients.', YELLOW)}\n")
        return

    recipes_with_nutrition = [r for r in results if "protein_g" in r["recipe"]]

    if not recipes_with_nutrition:
        print(f"  {c('No detailed nutrition data available for these recipes.', YELLOW)}")
        print(f"  Nutrition data is available for select recipes in the database.\n")
        return

    # Header
    print(f"  {'Recipe':<30} {'Cal':>6} {'Protein':>8} {'Carbs':>7} {'Fat':>6} {'Fiber':>6}")
    print(f"  {'─' * 30} {'─' * 6} {'─' * 8} {'─' * 7} {'─' * 6} {'─' * 6}")

    for r in recipes_with_nutrition[:8]:
        recipe = r["recipe"]
        name = recipe["name"][:28]
        cal = recipe.get("calories_per_serving", 0)
        protein = recipe.get("protein_g", 0)
        carbs = recipe.get("carbs_g", 0)
        fat = recipe.get("fat_g", 0)
        fiber = recipe.get("fiber_g", 0)

        print(f"  {recipe['emoji']} {name:<28} {cal:>5}  {protein:>6}g {carbs:>5}g {fat:>4}g {fiber:>4}g")

    # Averages
    if len(recipes_with_nutrition) > 1:
        n = len(recipes_with_nutrition[:8])
        avg_cal = sum(r["recipe"].get("calories_per_serving", 0) for r in recipes_with_nutrition[:8]) // n
        avg_protein = sum(r["recipe"].get("protein_g", 0) for r in recipes_with_nutrition[:8]) // n
        avg_carbs = sum(r["recipe"].get("carbs_g", 0) for r in recipes_with_nutrition[:8]) // n
        avg_fat = sum(r["recipe"].get("fat_g", 0) for r in recipes_with_nutrition[:8]) // n
        avg_fiber = sum(r["recipe"].get("fiber_g", 0) for r in recipes_with_nutrition[:8]) // n

        print(f"  {'─' * 30} {'─' * 6} {'─' * 8} {'─' * 7} {'─' * 6} {'─' * 6}")
        print(f"  {c('Average:', BOLD):<29} {c(str(avg_cal), BOLD):>5}  {c(str(avg_protein) + 'g', BOLD):>6} {c(str(avg_carbs) + 'g', BOLD):>5} {c(str(avg_fat) + 'g', BOLD):>4} {c(str(avg_fiber) + 'g', BOLD):>4}")

    print()
    print(f"  {c('Note:', DIM)} Macro values are estimates per serving. Individual recipes may vary.\n")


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
