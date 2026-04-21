"""MenuMix - Restaurant Profit Analyzer
Programming for Business | Spring 2026
Group Members: Member 1, Member 2, Member 3, Member 4
Date: April 2026

This program implements the MenuMix group project exactly as described in the
project brief. It collects ingredient and recipe data, calculates dish costs,
computes profit and margin, classifies dishes using a Menu Engineering Matrix,
and prints a final summary report with recommendations.
"""

from __future__ import annotations

from typing import Dict, Any, Tuple

ingredients: Dict[str, Dict[str, Any]] = {}
recipes: Dict[str, Dict[str, float]] = {}
dish_data: Dict[str, Dict[str, Any]] = {}


def input_nonempty_string(prompt: str) -> str:
    """Read a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('Please enter a non-empty text value.')


def input_positive_float(prompt: str, allow_zero: bool = False) -> float:
    """Read a positive float from the user with validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value < 0 or (value == 0 and not allow_zero):
                raise ValueError
            return value
        except ValueError:
            if allow_zero:
                print('Please enter a number greater than or equal to 0.')
            else:
                print('Please enter a positive number.')


def print_divider(character: str = '-', count: int = 60) -> None:
    """Print a divider line for a clean report layout."""
    print(character * count)


# Member 1: Ingredient & Recipe Manager


def add_ingredient() -> None:
    """Add an ingredient with cost and unit type."""
    print_divider()
    print('ADD NEW INGREDIENT')
    name = input_nonempty_string('Ingredient name: ').title()
    if name in ingredients:
        print(f'Ingredient "{name}" already exists. Updating the existing item.')
    cost = input_positive_float('Cost per unit (e.g. 0.50): ')
    unit = input_nonempty_string('Unit type (kg, litre, piece, etc.): ')
    ingredients[name] = {'cost': round(cost, 2), 'unit': unit}
    print(f'Ingredient "{name}" saved with cost Rs{cost:.2f} per {unit}.')


def display_ingredients() -> None:
    """Display all stored ingredients in a clear table."""
    if not ingredients:
        print('No ingredients have been added yet.')
        return
    print_divider()
    print('STORED INGREDIENTS')
    print(f'{'Ingredient':<25}{'Cost':<10}{'Unit':<10}')
    print('-' * 45)
    for name, data in sorted(ingredients.items()):
        print(f'{name:<25}Rs{data['cost']:<9.2f}{data['unit']:<10}')


def create_recipe() -> None:
    """Create a recipe by associating ingredients with a dish."""
    if not ingredients:
        print('You must add ingredients before creating recipes.')
        return
    print_divider()
    print('CREATE NEW RECIPE')
    dish_name = input_nonempty_string('Dish name: ').title()
    if dish_name in recipes:
        print(f'Recipe for "{dish_name}" already exists. It will be updated.')
    recipe: Dict[str, float] = {}
    while True:
        ingredient_name = input_nonempty_string('Ingredient name for this dish (or type DONE): ').title()
        if ingredient_name.upper() == 'DONE':
            break
        if ingredient_name not in ingredients:
            print(f'Warning: "{ingredient_name}" is not in the ingredient list. Please add it first or choose another ingredient.')
            continue
        quantity = input_positive_float(f'Quantity of {ingredient_name} used in the dish: ')
        recipe[ingredient_name] = round(quantity, 2)
        print(f'Added {quantity} {ingredients[ingredient_name]["unit"]} of {ingredient_name} to {dish_name}.')
    if not recipe:
        print('No ingredients were added to the recipe. Recipe discarded.')
        return
    recipes[dish_name] = recipe
    print(f'Recipe "{dish_name}" stored with {len(recipe)} ingredient(s).')


def display_recipes() -> None:
    """Display all recipes and their ingredient quantities."""
    if not recipes:
        print('No recipes have been created yet.')
        return
    print_divider()
    print('CREATED RECIPES')
    for dish_name, recipe in recipes.items():
        print_divider('-')
        print(f'Dish: {dish_name}')
        for ingredient_name, qty in recipe.items():
            unit = ingredients.get(ingredient_name, {}).get('unit', '')
            print(f'  - {ingredient_name}: {qty} {unit}')


# Member 2: Cost & Profit Calculator


def calculate_dish_cost(dish_name: str, recipe: Dict[str, float]) -> float:
    """Calculate the ingredient cost for a single recipe."""
    cost = 0.0
    for ingredient_name, quantity in recipe.items():
        ingredient_info = ingredients.get(ingredient_name)
        if not ingredient_info:
            print(f'Warning: Ingredient "{ingredient_name}" is missing. Skipping cost for this item.')
            continue
        cost += ingredient_info['cost'] * quantity
    return round(cost, 2)


def get_selling_price(dish_name: str) -> float:
    """Ask the user for selling price of a dish."""
    return input_positive_float(f'Selling price for {dish_name}: ')


def get_weekly_sales(dish_name: str) -> int:
    """Ask the user for weekly sales quantity."""
    while True:
        raw = input(f'Weekly sales for {dish_name}: ').strip()
        try:
            value = int(raw)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print('Please enter a whole number 0 or greater for weekly sales.')


def build_dish_data() -> None:
    """Construct the dish_data dictionary with cost, price, profit, margin, and sales."""
    if not recipes:
        print('No recipes are available. Add recipes before building dish data.')
        return
    dish_data.clear()
    for dish_name, recipe in recipes.items():
        print_divider()
        print(f'ENTER PRICES AND SALES FOR: {dish_name}')
        selling_price = get_selling_price(dish_name)
        weekly_sales = get_weekly_sales(dish_name)
        ingredient_cost = calculate_dish_cost(dish_name, recipe)
        gross_profit = round(selling_price - ingredient_cost, 2)
        margin_pct = round((gross_profit / selling_price) * 100 if selling_price else 0.0, 2)
        dish_data[dish_name] = {
            'ingredient_cost': ingredient_cost,
            'selling_price': round(selling_price, 2),
            'gross_profit': gross_profit,
            'margin_pct': margin_pct,
            'weekly_sales': weekly_sales,
            'category': 'Unclassified',
        }
        print(f'{dish_name} recorded: cost Rs{ingredient_cost:.2f}, price Rs{selling_price:.2f}, margin {margin_pct:.2f}%')


# Member 3: Menu Engineering Matrix Classifier


def get_averages() -> Tuple[float, float]:
    """Calculate average margin and average weekly sales across all dishes."""
    if not dish_data:
        return 0.0, 0.0
    total_margin = sum(d['margin_pct'] for d in dish_data.values())
    total_sales = sum(d['weekly_sales'] for d in dish_data.values())
    count = len(dish_data)
    return round(total_margin / count, 2), round(total_sales / count, 2)


def classify_dishes() -> None:
    """Classify each dish into Star, Plow Horse, Puzzle, or Dog."""
    if not dish_data:
        print('Dish data is empty. Build dish data before classification.')
        return
    avg_margin, avg_sales = get_averages()
    print_divider()
    print(f'Classification thresholds -> average margin: {avg_margin:.2f}%, average sales: {avg_sales:.2f}')
    for dish_name, data in dish_data.items():
        profit_above = data['margin_pct'] >= avg_margin
        sales_above = data['weekly_sales'] >= avg_sales
        if profit_above and sales_above:
            category = 'Star'
        elif not profit_above and sales_above:
            category = 'Plow Horse'
        elif profit_above and not sales_above:
            category = 'Puzzle'
        else:
            category = 'Dog'
        data['category'] = category
        print(f'{dish_name}: {category}')


def display_matrix() -> None:
    """Display the menu engineering matrix classification summary."""
    if not dish_data:
        print('No dish data to classify.')
        return
    print_divider()
    print('MENU ENGINEERING CLASSIFICATION')
    matrix_counts = {'Star': [], 'Plow Horse': [], 'Puzzle': [], 'Dog': []}
    for dish_name, data in dish_data.items():
        matrix_counts[data['category']].append(dish_name)
    for category, dishes in matrix_counts.items():
        print(f'{category}: {len(dishes)} item(s)')
        for dish in dishes:
            print(f'  - {dish}')


# Member 4: Reports, Main Program & Integration


def calculate_weekly_totals() -> Tuple[float, float, float]:
    """Calculate total revenue, ingredient cost, and weekly profit."""
    total_revenue = sum(data['selling_price'] * data['weekly_sales'] for data in dish_data.values())
    total_cost = sum(data['ingredient_cost'] * data['weekly_sales'] for data in dish_data.values())
    total_profit = round(total_revenue - total_cost, 2)
    return round(total_revenue, 2), round(total_cost, 2), total_profit


def generate_report() -> None:
    """Print the final dish analysis report and recommendations."""
    if not dish_data:
        print('No dish data available. Generate data before showing the report.')
        return
    print('\n' + '=' * 60)
    print('        MENUMIX - Restaurant Profit Analyzer')
    print('=' * 60)
    print('DISH ANALYSIS REPORT')
    print('-' * 80)
    print(f"{'Dish':<25}{'Cost':<10}{'Price':<10}{'Profit':<10}{'Margin':<10}{'Sales':<8}{'Category':<12}")
    print('-' * 80)
    for dish_name, data in dish_data.items():
        cost_str = f"Rs{data['ingredient_cost']:.2f}"
        price_str = f"Rs{data['selling_price']:.2f}"
        profit_str = f"Rs{data['gross_profit']:.2f}"
        margin_str = f"{data['margin_pct']:.2f}%"
        print(f"{dish_name:<25}{cost_str:<10}{price_str:<10}{profit_str:<10}{margin_str:<10}{data['weekly_sales']:<8}{data['category']:<12}")
    print('-' * 80)
    total_revenue, total_cost, total_profit = calculate_weekly_totals()
    print('\nWEEKLY TOTALS')
    print(f'Total Revenue:         Rs{total_revenue:.2f}')
    print(f'Total Ingredient Cost: Rs{total_cost:.2f}')
    print(f'Total Weekly Profit:   Rs{total_profit:.2f}')
    print_divider('=')
    print('RECOMMENDATIONS')
    print_recommendations()
    print('=' * 60)


def print_recommendations() -> None:
    """Print category-based recommendations for dishes."""
    categories = {'Star': [], 'Plow Horse': [], 'Puzzle': [], 'Dog': []}
    for dish_name, data in dish_data.items():
        categories[data['category']].append(dish_name)
    print(f'>>> PROMOTE (Stars):          {', '.join(categories['Star']) or 'None'}')
    print(f'>>> REPRICE (Plow Horses):    {', '.join(categories['Plow Horse']) or 'None'}')
    print(f'>>> INVESTIGATE (Puzzles):    {', '.join(categories['Puzzle']) or 'None'}')
    print(f'>>> CONSIDER REMOVING (Dogs): {', '.join(categories['Dog']) or 'None'}')


def show_menu() -> None:
    """Display the main menu options."""
    print('\nMAIN MENU')
    print('1. Add Ingredient')
    print('2. Display Ingredients')
    print('3. Create Recipe')
    print('4. Display Recipes')
    print('5. Enter Selling Price & Sales for All Dishes')
    print('6. Run Analysis & Show Report')
    print('7. Exit')


def main() -> None:
    """Run the main program loop for the MenuMix analyzer."""
    print('=' * 60)
    print('WELCOME TO MENUMIX - Restaurant Profit Analyzer')
    print('=' * 60)
    print('Group Members: Member 1, Member 2, Member 3, Member 4')
    while True:
        show_menu()
        choice = input('Select an option (1-7): ').strip()
        if choice == '1':
            add_ingredient()
        elif choice == '2':
            display_ingredients()
        elif choice == '3':
            create_recipe()
        elif choice == '4':
            display_recipes()
        elif choice == '5':
            build_dish_data()
        elif choice == '6':
            if dish_data:
                classify_dishes()
                display_matrix()
                generate_report()
            else:
                print('Please enter selling price and sales data for dishes first.')
        elif choice == '7':
            print('Exiting MenuMix. Thank you.')
            break
        else:
            print('Invalid selection. Enter a number between 1 and 7.')


if __name__ == '__main__':
    main()
