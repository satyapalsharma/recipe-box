import re
from typing import Optional
from src.backend.utils.logger import logger


# Nutrition data per 100g: {calories, protein_g, fat_g, carbs_g}
NUTRITION_DATA = {
    "chicken": {"calories": 165, "protein_g": 31.0, "fat_g": 3.6, "carbs_g": 0.0},
    "chicken breast": {"calories": 165, "protein_g": 31.0, "fat_g": 3.6, "carbs_g": 0.0},
    "chicken thigh": {"calories": 209, "protein_g": 26.0, "fat_g": 10.9, "carbs_g": 0.0},
    "beef": {"calories": 250, "protein_g": 26.0, "fat_g": 15.0, "carbs_g": 0.0},
    "ground beef": {"calories": 250, "protein_g": 26.0, "fat_g": 15.0, "carbs_g": 0.0},
    "pork": {"calories": 242, "protein_g": 27.0, "fat_g": 14.0, "carbs_g": 0.0},
    "salmon": {"calories": 208, "protein_g": 20.0, "fat_g": 13.0, "carbs_g": 0.0},
    "tuna": {"calories": 132, "protein_g": 28.0, "fat_g": 1.0, "carbs_g": 0.0},
    "rice": {"calories": 130, "protein_g": 2.7, "fat_g": 0.3, "carbs_g": 28.0},
    "white rice": {"calories": 130, "protein_g": 2.7, "fat_g": 0.3, "carbs_g": 28.0},
    "brown rice": {"calories": 111, "protein_g": 2.6, "fat_g": 0.9, "carbs_g": 23.0},
    "pasta": {"calories": 131, "protein_g": 5.0, "fat_g": 1.1, "carbs_g": 25.0},
    "spaghetti": {"calories": 131, "protein_g": 5.0, "fat_g": 1.1, "carbs_g": 25.0},
    "bread": {"calories": 265, "protein_g": 9.0, "fat_g": 3.2, "carbs_g": 49.0},
    "white bread": {"calories": 265, "protein_g": 9.0, "fat_g": 3.2, "carbs_g": 49.0},
    "whole wheat bread": {"calories": 247, "protein_g": 13.0, "fat_g": 3.4, "carbs_g": 41.0},
    "egg": {"calories": 155, "protein_g": 13.0, "fat_g": 11.0, "carbs_g": 1.1},
    "eggs": {"calories": 155, "protein_g": 13.0, "fat_g": 11.0, "carbs_g": 1.1},
    "milk": {"calories": 42, "protein_g": 3.4, "fat_g": 1.0, "carbs_g": 5.0},
    "whole milk": {"calories": 61, "protein_g": 3.2, "fat_g": 3.3, "carbs_g": 4.8},
    "cheese": {"calories": 402, "protein_g": 25.0, "fat_g": 33.0, "carbs_g": 1.3},
    "cheddar cheese": {"calories": 402, "protein_g": 25.0, "fat_g": 33.0, "carbs_g": 1.3},
    "mozzarella": {"calories": 280, "protein_g": 28.0, "fat_g": 17.0, "carbs_g": 3.1},
    "butter": {"calories": 717, "protein_g": 0.9, "fat_g": 81.0, "carbs_g": 0.1},
    "olive oil": {"calories": 884, "protein_g": 0.0, "fat_g": 100.0, "carbs_g": 0.0},
    "oil": {"calories": 884, "protein_g": 0.0, "fat_g": 100.0, "carbs_g": 0.0},
    "vegetable oil": {"calories": 884, "protein_g": 0.0, "fat_g": 100.0, "carbs_g": 0.0},
    "onion": {"calories": 40, "protein_g": 1.1, "fat_g": 0.1, "carbs_g": 9.0},
    "onions": {"calories": 40, "protein_g": 1.1, "fat_g": 0.1, "carbs_g": 9.0},
    "garlic": {"calories": 149, "protein_g": 6.4, "fat_g": 0.5, "carbs_g": 33.0},
    "tomato": {"calories": 18, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 3.9},
    "tomatoes": {"calories": 18, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 3.9},
    "potato": {"calories": 77, "protein_g": 2.0, "fat_g": 0.1, "carbs_g": 17.0},
    "potatoes": {"calories": 77, "protein_g": 2.0, "fat_g": 0.1, "carbs_g": 17.0},
    "carrot": {"calories": 41, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 10.0},
    "carrots": {"calories": 41, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 10.0},
    "broccoli": {"calories": 34, "protein_g": 2.8, "fat_g": 0.4, "carbs_g": 7.0},
    "spinach": {"calories": 23, "protein_g": 2.9, "fat_g": 0.4, "carbs_g": 3.6},
    "lettuce": {"calories": 15, "protein_g": 1.4, "fat_g": 0.2, "carbs_g": 2.9},
    "bell pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "mushroom": {"calories": 22, "protein_g": 3.1, "fat_g": 0.3, "carbs_g": 3.3},
    "mushrooms": {"calories": 22, "protein_g": 3.1, "fat_g": 0.3, "carbs_g": 3.3},
    "celery": {"calories": 16, "protein_g": 0.7, "fat_g": 0.2, "carbs_g": 3.0},
    "cucumber": {"calories": 16, "protein_g": 0.7, "fat_g": 0.1, "carbs_g": 3.6},
    "apple": {"calories": 52, "protein_g": 0.3, "fat_g": 0.2, "carbs_g": 14.0},
    "banana": {"calories": 89, "protein_g": 1.1, "fat_g": 0.3, "carbs_g": 23.0},
    "orange": {"calories": 47, "protein_g": 0.9, "fat_g": 0.1, "carbs_g": 12.0},
    "lemon": {"calories": 29, "protein_g": 1.1, "fat_g": 0.3, "carbs_g": 9.0},
    "lime": {"calories": 30, "protein_g": 0.7, "fat_g": 0.2, "carbs_g": 10.0},
    "strawberry": {"calories": 33, "protein_g": 0.7, "fat_g": 0.3, "carbs_g": 7.7},
    "blueberry": {"calories": 57, "protein_g": 0.7, "fat_g": 0.3, "carbs_g": 14.0},
    "grapes": {"calories": 69, "protein_g": 0.7, "fat_g": 0.2, "carbs_g": 18.0},
    "watermelon": {"calories": 30, "protein_g": 0.6, "fat_g": 0.2, "carbs_g": 8.0},
    "flour": {"calories": 364, "protein_g": 10.0, "fat_g": 1.0, "carbs_g": 76.0},
    "all-purpose flour": {"calories": 364, "protein_g": 10.0, "fat_g": 1.0, "carbs_g": 76.0},
    "sugar": {"calories": 387, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 100.0},
    "brown sugar": {"calories": 380, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 98.0},
    "salt": {"calories": 0, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 0.0},
    "black pepper": {"calories": 251, "protein_g": 10.0, "fat_g": 3.3, "carbs_g": 64.0},
    "cumin": {"calories": 375, "protein_g": 18.0, "fat_g": 22.0, "carbs_g": 44.0},
    "paprika": {"calories": 282, "protein_g": 14.0, "fat_g": 13.0, "carbs_g": 54.0},
    "oregano": {"calories": 265, "protein_g": 9.0, "fat_g": 4.3, "carbs_g": 69.0},
    "basil": {"calories": 23, "protein_g": 3.2, "fat_g": 0.6, "carbs_g": 2.7},
    "thyme": {"calories": 101, "protein_g": 5.6, "fat_g": 1.7, "carbs_g": 24.0},
    "rosemary": {"calories": 131, "protein_g": 3.3, "fat_g": 5.9, "carbs_g": 21.0},
    "cilantro": {"calories": 23, "protein_g": 2.1, "fat_g": 0.5, "carbs_g": 3.7},
    "parsley": {"calories": 36, "protein_g": 2.9, "fat_g": 0.8, "carbs_g": 6.3},
    "ginger": {"calories": 80, "protein_g": 1.8, "fat_g": 0.8, "carbs_g": 18.0},
    "curry powder": {"calories": 325, "protein_g": 13.0, "fat_g": 14.0, "carbs_g": 58.0},
    "soy sauce": {"calories": 53, "protein_g": 5.6, "fat_g": 0.0, "carbs_g": 5.0},
    "honey": {"calories": 304, "protein_g": 0.3, "fat_g": 0.0, "carbs_g": 82.0},
    "vinegar": {"calories": 18, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 0.6},
    "balsamic vinegar": {"calories": 88, "protein_g": 0.5, "fat_g": 0.0, "carbs_g": 17.0},
    "lemon juice": {"calories": 22, "protein_g": 0.4, "fat_g": 0.2, "carbs_g": 6.9},
    "cream": {"calories": 340, "protein_g": 2.1, "fat_g": 36.0, "carbs_g": 2.8},
    "heavy cream": {"calories": 340, "protein_g": 2.1, "fat_g": 36.0, "carbs_g": 2.8},
    "sour cream": {"calories": 198, "protein_g": 2.1, "fat_g": 20.0, "carbs_g": 4.6},
    "yogurt": {"calories": 59, "protein_g": 10.0, "fat_g": 0.4, "carbs_g": 3.6},
    "greek yogurt": {"calories": 59, "protein_g": 10.0, "fat_g": 0.4, "carbs_g": 3.6},
    "cream cheese": {"calories": 342, "protein_g": 6.0, "fat_g": 34.0, "carbs_g": 4.1},
    "coconut milk": {"calories": 230, "protein_g": 2.3, "fat_g": 23.0, "carbs_g": 6.0},
    "almond milk": {"calories": 15, "protein_g": 0.6, "fat_g": 1.1, "carbs_g": 0.3},
    "chicken broth": {"calories": 5, "protein_g": 0.5, "fat_g": 0.1, "carbs_g": 0.1},
    "beef broth": {"calories": 5, "protein_g": 0.5, "fat_g": 0.1, "carbs_g": 0.1},
    "vegetable broth": {"calories": 10, "protein_g": 0.5, "fat_g": 0.1, "carbs_g": 1.0},
    "wine": {"calories": 83, "protein_g": 0.1, "fat_g": 0.0, "carbs_g": 2.6},
    "red wine": {"calories": 83, "protein_g": 0.1, "fat_g": 0.0, "carbs_g": 2.6},
    "white wine": {"calories": 82, "protein_g": 0.1, "fat_g": 0.0, "carbs_g": 2.6},
    "baking powder": {"calories": 53, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 28.0},
    "baking soda": {"calories": 0, "protein_g": 0.0, "fat_g": 0.0, "carbs_g": 0.0},
    "vanilla extract": {"calories": 288, "protein_g": 0.1, "fat_g": 0.1, "carbs_g": 13.0},
    "chocolate": {"calories": 546, "protein_g": 5.0, "fat_g": 31.0, "carbs_g": 61.0},
    "dark chocolate": {"calories": 546, "protein_g": 5.0, "fat_g": 31.0, "carbs_g": 61.0},
    "cocoa powder": {"calories": 228, "protein_g": 20.0, "fat_g": 14.0, "carbs_g": 58.0},
    "oatmeal": {"calories": 389, "protein_g": 17.0, "fat_g": 7.0, "carbs_g": 66.0},
    "oats": {"calories": 389, "protein_g": 17.0, "fat_g": 7.0, "carbs_g": 66.0},
    "quinoa": {"calories": 120, "protein_g": 4.4, "fat_g": 1.9, "carbs_g": 21.0},
    "lentils": {"calories": 116, "protein_g": 9.0, "fat_g": 0.4, "carbs_g": 20.0},
    "chickpeas": {"calories": 164, "protein_g": 8.9, "fat_g": 2.6, "carbs_g": 27.0},
    "black beans": {"calories": 132, "protein_g": 8.9, "fat_g": 0.5, "carbs_g": 24.0},
    "tofu": {"calories": 76, "protein_g": 8.0, "fat_g": 4.8, "carbs_g": 1.9},
    "tempeh": {"calories": 193, "protein_g": 20.0, "fat_g": 11.0, "carbs_g": 7.6},
    "shrimp": {"calories": 99, "protein_g": 24.0, "fat_g": 0.3, "carbs_g": 0.2},
    "bacon": {"calories": 541, "protein_g": 37.0, "fat_g": 42.0, "carbs_g": 1.4},
    "ham": {"calories": 145, "protein_g": 21.0, "fat_g": 5.0, "carbs_g": 1.0},
    "turkey": {"calories": 135, "protein_g": 29.0, "fat_g": 1.0, "carbs_g": 0.0},
    "duck": {"calories": 337, "protein_g": 19.0, "fat_g": 28.0, "carbs_g": 0.0},
    "lamb": {"calories": 294, "protein_g": 25.0, "fat_g": 21.0, "carbs_g": 0.0},
    "cod": {"calories": 82, "protein_g": 18.0, "fat_g": 0.7, "carbs_g": 0.0},
    "tilapia": {"calories": 96, "protein_g": 20.0, "fat_g": 1.7, "carbs_g": 0.0},
    "cabbage": {"calories": 25, "protein_g": 1.3, "fat_g": 0.1, "carbs_g": 5.8},
    "cauliflower": {"calories": 25, "protein_g": 1.9, "fat_g": 0.3, "carbs_g": 5.0},
    "asparagus": {"calories": 20, "protein_g": 2.2, "fat_g": 0.1, "carbs_g": 3.9},
    "green beans": {"calories": 31, "protein_g": 1.8, "fat_g": 0.1, "carbs_g": 7.0},
    "peas": {"calories": 81, "protein_g": 5.0, "fat_g": 0.4, "carbs_g": 14.0},
    "corn": {"calories": 86, "protein_g": 3.3, "fat_g": 1.4, "carbs_g": 19.0},
    "avocado": {"calories": 160, "protein_g": 2.0, "fat_g": 15.0, "carbs_g": 9.0},
    "zucchini": {"calories": 17, "protein_g": 1.2, "fat_g": 0.3, "carbs_g": 3.1},
    "eggplant": {"calories": 25, "protein_g": 1.0, "fat_g": 0.2, "carbs_g": 6.0},
    "sweet potato": {"calories": 86, "protein_g": 1.6, "fat_g": 0.1, "carbs_g": 20.0},
    "pumpkin": {"calories": 26, "protein_g": 1.0, "fat_g": 0.1, "carbs_g": 6.5},
    "coconut": {"calories": 354, "protein_g": 3.3, "fat_g": 33.0, "carbs_g": 15.0},
    "peanut": {"calories": 567, "protein_g": 26.0, "fat_g": 49.0, "carbs_g": 16.0},
    "peanuts": {"calories": 567, "protein_g": 26.0, "fat_g": 49.0, "carbs_g": 16.0},
    "almond": {"calories": 579, "protein_g": 21.0, "fat_g": 50.0, "carbs_g": 22.0},
    "almonds": {"calories": 579, "protein_g": 21.0, "fat_g": 50.0, "carbs_g": 22.0},
    "walnut": {"calories": 654, "protein_g": 15.0, "fat_g": 65.0, "carbs_g": 14.0},
    "walnuts": {"calories": 654, "protein_g": 15.0, "fat_g": 65.0, "carbs_g": 14.0},
    "cashew": {"calories": 553, "protein_g": 18.0, "fat_g": 44.0, "carbs_g": 30.0},
    "cashews": {"calories": 553, "protein_g": 18.0, "fat_g": 44.0, "carbs_g": 30.0},
    "sunflower seeds": {"calories": 584, "protein_g": 21.0, "fat_g": 51.0, "carbs_g": 20.0},
    "chia seeds": {"calories": 486, "protein_g": 17.0, "fat_g": 31.0, "carbs_g": 42.0},
    "flaxseed": {"calories": 534, "protein_g": 18.0, "fat_g": 42.0, "carbs_g": 29.0},
    "honey": {"calories": 304, "protein_g": 0.3, "fat_g": 0.0, "carbs_g": 82.0},
    "maple syrup": {"calories": 260, "protein_g": 0.0, "fat_g": 0.1, "carbs_g": 67.0},
    "ketchup": {"calories": 101, "protein_g": 1.0, "fat_g": 0.2, "carbs_g": 25.0},
    "mustard": {"calories": 66, "protein_g": 4.0, "fat_g": 3.0, "carbs_g": 6.0},
    "mayonnaise": {"calories": 680, "protein_g": 1.0, "fat_g": 75.0, "carbs_g": 0.6},
    "salsa": {"calories": 36, "protein_g": 1.0, "fat_g": 0.2, "carbs_g": 7.0},
    "hummus": {"calories": 166, "protein_g": 8.0, "fat_g": 10.0, "carbs_g": 14.0},
    "pesto": {"calories": 485, "protein_g": 9.0, "fat_g": 50.0, "carbs_g": 4.0},
    "soy milk": {"calories": 33, "protein_g": 3.3, "fat_g": 1.8, "carbs_g": 2.4},
    "oat milk": {"calories": 45, "protein_g": 1.0, "fat_g": 1.5, "carbs_g": 6.0},
    "coconut oil": {"calories": 862, "protein_g": 0.0, "fat_g": 100.0, "carbs_g": 0.0},
    "sesame oil": {"calories": 884, "protein_g": 0.0, "fat_g": 100.0, "carbs_g": 0.0},
    "peanut butter": {"calories": 588, "protein_g": 25.0, "fat_g": 50.0, "carbs_g": 20.0},
    "almond butter": {"calories": 614, "protein_g": 21.0, "fat_g": 56.0, "carbs_g": 19.0},
    "jam": {"calories": 250, "protein_g": 0.4, "fat_g": 0.1, "carbs_g": 69.0},
    "jelly": {"calories": 250, "protein_g": 0.4, "fat_g": 0.1, "carbs_g": 69.0},
    "peanut": {"calories": 567, "protein_g": 26.0, "fat_g": 49.0, "carbs_g": 16.0},
    "pineapple": {"calories": 50, "protein_g": 0.5, "fat_g": 0.1, "carbs_g": 13.0},
    "mango": {"calories": 60, "protein_g": 0.8, "fat_g": 0.4, "carbs_g": 15.0},
    "peach": {"calories": 39, "protein_g": 0.9, "fat_g": 0.3, "carbs_g": 10.0},
    "pear": {"calories": 57, "protein_g": 0.4, "fat_g": 0.1, "carbs_g": 15.0},
    "cherry": {"calories": 50, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 12.0},
    "raspberry": {"calories": 53, "protein_g": 1.2, "fat_g": 0.7, "carbs_g": 12.0},
    "blackberry": {"calories": 43, "protein_g": 1.4, "fat_g": 0.5, "carbs_g": 10.0},
    "cranberry": {"calories": 46, "protein_g": 0.4, "fat_g": 0.1, "carbs_g": 12.0},
    "kiwi": {"calories": 61, "protein_g": 1.1, "fat_g": 0.5, "carbs_g": 15.0},
    "papaya": {"calories": 43, "protein_g": 0.5, "fat_g": 0.1, "carbs_g": 11.0},
    "coconut": {"calories": 354, "protein_g": 3.3, "fat_g": 33.0, "carbs_g": 15.0},
    "cilantro": {"calories": 23, "protein_g": 2.1, "fat_g": 0.5, "carbs_g": 3.7},
    "parsley": {"calories": 36, "protein_g": 2.9, "fat_g": 0.8, "carbs_g": 6.3},
    "dill": {"calories": 43, "protein_g": 3.5, "fat_g": 1.1, "carbs_g": 7.0},
    "chives": {"calories": 30, "protein_g": 3.3, "fat_g": 0.7, "carbs_g": 4.4},
    "bay leaf": {"calories": 313, "protein_g": 7.6, "fat_g": 8.1, "carbs_g": 75.0},
    "cinnamon": {"calories": 247, "protein_g": 4.0, "fat_g": 1.2, "carbs_g": 81.0},
    "nutmeg": {"calories": 525, "protein_g": 5.8, "fat_g": 36.0, "carbs_g": 49.0},
    "clove": {"calories": 274, "protein_g": 6.0, "fat_g": 13.0, "carbs_g": 66.0},
    "cardamom": {"calories": 311, "protein_g": 11.0, "fat_g": 7.0, "carbs_g": 69.0},
    "coriander": {"calories": 298, "protein_g": 12.0, "fat_g": 18.0, "carbs_g": 55.0},
    "turmeric": {"calories": 312, "protein_g": 10.0, "fat_g": 3.3, "carbs_g": 71.0},
    "cayenne pepper": {"calories": 318, "protein_g": 12.0, "fat_g": 17.0, "carbs_g": 57.0},
    "red pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "green pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "yellow pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "jalapeno": {"calories": 29, "protein_g": 0.9, "fat_g": 0.4, "carbs_g": 7.0},
    "habanero": {"calories": 40, "protein_g": 1.5, "fat_g": 0.4, "carbs_g": 9.0},
    "cucumber": {"calories": 16, "protein_g": 0.7, "fat_g": 0.1, "carbs_g": 3.6},
    "radish": {"calories": 16, "protein_g": 0.7, "fat_g": 0.1, "carbs_g": 3.4},
    "beet": {"calories": 43, "protein_g": 1.6, "fat_g": 0.2, "carbs_g": 10.0},
    "beets": {"calories": 43, "protein_g": 1.6, "fat_g": 0.2, "carbs_g": 10.0},
    "turnip": {"calories": 28, "protein_g": 0.9, "fat_g": 0.1, "carbs_g": 6.0},
    "radishes": {"calories": 16, "protein_g": 0.7, "fat_g": 0.1, "carbs_g": 3.4},
    "leek": {"calories": 61, "protein_g": 1.5, "fat_g": 0.3, "carbs_g": 14.0},
    "shallot": {"calories": 72, "protein_g": 2.5, "fat_g": 0.1, "carbs_g": 17.0},
    "scallion": {"calories": 32, "protein_g": 1.8, "fat_g": 0.2, "carbs_g": 7.3},
    "green onion": {"calories": 32, "protein_g": 1.8, "fat_g": 0.2, "carbs_g": 7.3},
    "artichoke": {"calories": 47, "protein_g": 3.3, "fat_g": 0.2, "carbs_g": 11.0},
    "brussels sprout": {"calories": 43, "protein_g": 3.4, "fat_g": 0.3, "carbs_g": 9.0},
    "brussels sprouts": {"calories": 43, "protein_g": 3.4, "fat_g": 0.3, "carbs_g": 9.0},
    "kale": {"calories": 49, "protein_g": 4.3, "fat_g": 0.9, "carbs_g": 8.8},
    "arugula": {"calories": 25, "protein_g": 2.6, "fat_g": 0.7, "carbs_g": 3.7},
    "cabbage": {"calories": 25, "protein_g": 1.3, "fat_g": 0.1, "carbs_g": 5.8},
    "bok choy": {"calories": 13, "protein_g": 1.5, "fat_g": 0.2, "carbs_g": 2.2},
    "napa cabbage": {"calories": 13, "protein_g": 1.5, "fat_g": 0.2, "carbs_g": 2.2},
    "water chestnut": {"calories": 97, "protein_g": 1.4, "fat_g": 0.1, "carbs_g": 24.0},
    "bamboo shoot": {"calories": 27, "protein_g": 2.6, "fat_g": 0.3, "carbs_g": 5.2},
    "bean sprout": {"calories": 30, "protein_g": 3.0, "fat_g": 0.2, "carbs_g": 5.9},
    "mung bean sprout": {"calories": 30, "protein_g": 3.0, "fat_g": 0.2, "carbs_g": 5.9},
    "seaweed": {"calories": 45, "protein_g": 5.0, "fat_g": 0.6, "carbs_g": 9.0},
    "nori": {"calories": 35, "protein_g": 5.0, "fat_g": 0.3, "carbs_g": 7.0},
    "kimchi": {"calories": 15, "protein_g": 1.1, "fat_g": 0.2, "carbs_g": 2.4},
    "sauerkraut": {"calories": 19, "protein_g": 0.9, "fat_g": 0.1, "carbs_g": 4.3},
    "pickle": {"calories": 11, "protein_g": 0.3, "fat_g": 0.1, "carbs_g": 2.5},
    "olive": {"calories": 115, "protein_g": 0.8, "fat_g": 11.0, "carbs_g": 6.0},
    "olives": {"calories": 115, "protein_g": 0.8, "fat_g": 11.0, "carbs_g": 6.0},
    "caper": {"calories": 23, "protein_g": 2.4, "fat_g": 0.9, "carbs_g": 4.9},
    "capers": {"calories": 23, "protein_g": 2.4, "fat_g": 0.9, "carbs_g": 4.9},
    "sun-dried tomato": {"calories": 258, "protein_g": 14.0, "fat_g": 7.0, "carbs_g": 55.0},
    "roasted red pepper": {"calories": 31, "protein_g": 1.0, "fat_g": 0.3, "carbs_g": 6.0},
    "artichoke heart": {"calories": 71, "protein_g": 2.9, "fat_g": 0.4, "carbs_g": 13.0},
    "hearts of palm": {"calories": 25, "protein_g": 2.0, "fat_g": 0.2, "carbs_g": 4.0},
    "watercress": {"calories": 11, "protein_g": 2.3, "fat_g": 0.1, "carbs_g": 1.3},
    "endive": {"calories": 14, "protein_g": 1.3, "fat_g": 0.2, "carbs_g": 3.4},
    "radicchio": {"calories": 23, "protein_g": 1.5, "fat_g": 0.3, "carbs_g": 4.5},
    "fennel": {"calories": 31, "protein_g": 1.2, "fat_g": 0.2, "carbs_g": 7.0},
    "jicama": {"calories": 38, "protein_g": 0.7, "fat_g": 0.1, "carbs_g": 9.0},
    "rutabaga": {"calories": 37, "protein_g": 1.2, "fat_g": 0.2, "carbs_g": 9.0},
    "parsnip": {"calories": 75, "protein_g": 1.2, "fat_g": 0.3, "carbs_g": 18.0},
    "butternut squash": {"calories": 45, "protein_g": 1.0, "fat_g": 0.1, "carbs_g": 12.0},
    "acorn squash": {"calories": 40, "protein_g": 0.8, "fat_g": 0.1, "carbs_g": 10.0},
    "spaghetti squash": {"calories": 31, "protein_g": 0.6, "fat_g": 0.6, "carbs_g": 7.0},
    "zucchini": {"calories": 17, "protein_g": 1.2, "fat_g": 0.3, "carbs_g": 3.1},
    "eggplant": {"calories": 25, "protein_g": 1.0, "fat_g": 0.2, "carbs_g": 6.0},
    "okra": {"calories": 33, "protein_g": 1.9, "fat_g": 0.2, "carbs_g": 7.0},
    "rhubarb": {"calories": 21, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 4.5},
    "rhubarb": {"calories": 21, "protein_g": 0.9, "fat_g": 0.2, "carbs_g": 4.5},
}


def parse_ingredient(ingredient_str: str) -> tuple[float, str]:
    """
    Parse an ingredient string like '200g chicken' or '2 cups flour' into (quantity_in_grams, ingredient_name).
    Returns (0.0, '') if parsing fails.
    """
    ingredient_str = ingredient_str.strip().lower()
    if not ingredient_str:
        return 0.0, ""

    # Pattern to match quantity with optional unit
    # Matches: 200g, 200 g, 2 cups, 1 cup, 1/2 cup, 1.5 kg, 100ml, etc.
    pattern = r'^([\d\/\.]+\s*(?:g|kg|mg|ml|l|cup|cups|tbsp|tsp|tablespoon|teaspoon|oz|lb|pound|piece|pieces|clove|cloves|slice|slices|can|bunch|pinch|dash|whole|large|medium|small)?)\s*(.*)$'
    match = re.match(pattern, ingredient_str)
    
    if match:
        quantity_str = match.group(1).strip()
        name = match.group(2).strip()
        
        # Parse quantity
        quantity = 0.0
        try:
            if '/' in quantity_str:
                parts = quantity_str.split()
                num_str = parts[0]
                if len(parts) > 1:
                    unit = parts[1].lower()
                else:
                    unit = ""
                
                if '/' in num_str:
                    frac_parts = num_str.split('/')
                    quantity = float(frac_parts[0]) / float(frac_parts[1])
                else:
                    quantity = float(num_str)
                
                # Convert units to grams
                if unit in ['kg', 'kilo']:
                    quantity *= 1000
                elif unit in ['l', 'liter']:
                    quantity *= 1000  # approximate for water-based
                elif unit in ['ml']:
                    quantity = float(quantity)  # already in ml, treat as grams for water-based
                elif unit in ['oz', 'ounce']:
                    quantity *= 28.35
                elif unit in ['lb', 'pound', 'lbs']:
                    quantity *= 453.592
                elif unit in ['cup', 'cups']:
                    quantity *= 240  # approximate grams per cup
                elif unit in ['tbsp', 'tablespoon', 'tablespoons']:
                    quantity *= 15
                elif unit in ['tsp', 'teaspoon', 'teaspoons']:
                    quantity *= 5
                elif unit in ['g', 'gram', 'grams']:
                    quantity = float(quantity)
                elif unit in ['clove', 'cloves']:
                    quantity *= 10  # approximate
                elif unit in ['slice', 'slices']:
                    quantity *= 30  # approximate
                elif unit in ['can']:
                    quantity *= 400  # approximate
                elif unit in ['bunch']:
                    quantity *= 100  # approximate
                elif unit in ['pinch']:
                    quantity = 1
                elif unit in ['dash']:
                    quantity = 2
                elif unit in ['piece', 'pieces']:
                    quantity *= 50  # approximate
                elif unit in ['large']:
                    quantity *= 100  # approximate
                elif unit in ['medium']:
                    quantity *= 80  # approximate
                elif unit in ['small']:
                    quantity *= 60  # approximate
                elif unit in ['whole']:
                    quantity *= 100  # approximate
                else:
                    # No unit or unknown unit, assume grams if just a number
                    if unit == "":
                        quantity = float(quantity_str)
                    else:
                        quantity = float(quantity)
            else:
                # Simple number like "200g" or "200"
                num_match = re.match(r'^([\d\.]+)', quantity_str)
                if num_match:
                    quantity = float(num_match.group(1))
                    unit_part = quantity_str[len(num_match.group(1)):].strip()
                    if unit_part in ['kg', 'kilo']:
                        quantity *= 1000
                    elif unit_part in ['l', 'liter']:
                        quantity *= 1000
                    elif unit_part in ['ml']:
                        quantity = float(quantity)
                    elif unit_part in ['oz', 'ounce']:
                        quantity *= 28.35
                    elif unit_part in ['lb', 'pound', 'lbs']:
                        quantity *= 453.592
                    elif unit_part in ['cup', 'cups']:
                        quantity *= 240
                    elif unit_part in ['tbsp', 'tablespoon']:
                        quantity *= 15
                    elif unit_part in ['tsp', 'teaspoon']:
                        quantity *= 5
                    elif unit_part in ['g', 'gram', 'grams']:
                        quantity = float(quantity)
                    elif unit_part in ['clove', 'cloves']:
                        quantity *= 10
                    elif unit_part in ['slice', 'slices']:
                        quantity *= 30
                    elif unit_part in ['can']:
                        quantity *= 400
                    elif unit_part in ['bunch']:
                        quantity *= 100
                    elif unit_part in ['pinch']:
                        quantity = 1
                    elif unit_part in ['dash']:
                        quantity = 2
                    elif unit_part in ['piece', 'pieces']:
                        quantity *= 50
                    elif unit_part in ['large']:
                        quantity *= 100
                    elif unit_part in ['medium']:
                        quantity *= 80
                    elif unit_part in ['small']:
                        quantity *= 60
                    elif unit_part in ['whole']:
                        quantity *= 100
                    else:
                        # Assume grams if no recognized unit
                        quantity = float(quantity)
                else:
                    return 0.0, ""
        except (ValueError, ZeroDivisionError):
            return 0.0, ""
        
        return quantity, name
    
    # If no quantity pattern matched, treat the whole string as the ingredient name
    return 0.0, ingredient_str


def calculate_nutrition(ingredients: list[str], servings: int = 4) -> dict:
    """
    Calculate nutrition per serving for a list of ingredient strings.
    Returns a dict with calories, protein_g, fat_g, carbs_g per serving,
    plus warnings for unknown ingredients.
    """
    if not ingredients:
        return {
            "calories": 0.0,
            "protein_g": 0.0,
            "fat_g": 0.0,
            "carbs_g": 0.0,
            "warnings": [],
            "total_calories": 0.0,
            "total_protein_g": 0.0,
            "total_fat_g": 0.0,
            "total_carbs_g": 0.0,
        }
    
    total_calories = 0.0
    total_protein = 0.0
    total_fat = 0.0
    total_carbs = 0.0
    warnings = []
    
    for ingredient_str in ingredients:
        quantity_g, name = parse_ingredient(ingredient_str)
        
        if not name:
            warnings.append(f"Could not parse ingredient: '{ingredient_str}'")
            continue
        
        # Look up in nutrition data (case-insensitive)
        nutrition = NUTRITION_DATA.get(name.lower())
        if not nutrition:
            warnings.append(f"Unknown ingredient: '{name}'")
            continue
        
        # If no quantity specified, assume 100g
        if quantity_g <= 0:
            quantity_g = 100.0
        
        # Calculate contribution (per 100g values * quantity in grams / 100)
        factor = quantity_g / 100.0
        total_calories += nutrition["calories"] * factor
        total_protein += nutrition["protein_g"] * factor
        total_fat += nutrition["fat_g"] * factor
        total_carbs += nutrition["carbs_g"] * factor
    
    # Divide by servings
    servings = max(servings, 1)
    per_serving_calories = round(total_calories / servings, 1)
    per_serving_protein = round(total_protein / servings, 1)
    per_serving_fat = round(total_fat / servings, 1)
    per_serving_carbs = round(total_carbs / servings, 1)
    
    return {
        "calories": per_serving_calories,
        "protein_g": per_serving_protein,
        "fat_g": per_serving_fat,
        "carbs_g": per_serving_carbs,
        "warnings": warnings,
        "total_calories": round(total_calories, 1),
        "total_protein_g": round(total_protein, 1),
        "total_fat_g": round(total_fat, 1),
        "total_carbs_g": round(total_carbs, 1),
    }
