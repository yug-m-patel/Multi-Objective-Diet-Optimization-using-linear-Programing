
"""
Graphical Method for Linear Programming - Diet Problem
Demonstrates LP solution with 2 foods (2 variables)

This program shows the graphical solution method for a simplified diet problem
with only 2 food items, allowing visualization of the feasible region and optimal solution.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

class GraphicalDietSolver:
    """
    Solves a 2-variable diet problem using the graphical method
    """

    def __init__(self):
        # For simplicity, use 2 foods: Oatmeal and Lentils
        self.foods = ['Oatmeal', 'Lentils']

        # Food data (per 100g serving)
        self.data = {
            'Oatmeal': {'cost': 0.50, 'calories': 389, 'protein': 16.9, 'fiber': 10.6, 'ghg': 0.12},
            'Lentils': {'cost': 0.35, 'calories': 116, 'protein': 9.0, 'fiber': 7.9, 'ghg': 0.09}
        }

        # Nutritional requirements
        self.min_calories = 2000
        self.min_protein = 50
        self.min_fiber = 25
        self.max_servings = 30  # Maximum servings per food

    def plot_constraints(self):
        """
        Plot all constraints and find the feasible region
        """
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 10))

        # Define range for variables (servings of each food)
        x = np.linspace(0, 30, 1000)  # Oatmeal servings

        # Constraint 1: Minimum calories
        # 389*x1 + 116*x2 >= 2000
        # x2 >= (2000 - 389*x1) / 116
        y_calories = (self.min_calories - self.data['Oatmeal']['calories'] * x) / self.data['Lentils']['calories']
        ax.plot(x, y_calories, label=f'Min Calories: {self.min_calories}', linewidth=2)
        ax.fill_between(x, y_calories, 30, alpha=0.1, color='blue')

        # Constraint 2: Minimum protein
        # 16.9*x1 + 9*x2 >= 50
        # x2 >= (50 - 16.9*x1) / 9
        y_protein = (self.min_protein - self.data['Oatmeal']['protein'] * x) / self.data['Lentils']['protein']
        ax.plot(x, y_protein, label=f'Min Protein: {self.min_protein}g', linewidth=2)
        ax.fill_between(x, y_protein, 30, alpha=0.1, color='green')

        # Constraint 3: Minimum fiber
        # 10.6*x1 + 7.9*x2 >= 25
        # x2 >= (25 - 10.6*x1) / 7.9
        y_fiber = (self.min_fiber - self.data['Oatmeal']['fiber'] * x) / self.data['Lentils']['fiber']
        ax.plot(x, y_fiber, label=f'Min Fiber: {self.min_fiber}g', linewidth=2)
        ax.fill_between(x, y_fiber, 30, alpha=0.1, color='orange')

        # Non-negativity and upper bounds
        ax.axhline(y=0, color='black', linewidth=1.5, label='x2 >= 0')
        ax.axvline(x=0, color='black', linewidth=1.5, label='x1 >= 0')
        ax.axhline(y=self.max_servings, color='red', linestyle='--', linewidth=1.5, label=f'Max servings: {self.max_servings}')
        ax.axvline(x=self.max_servings, color='red', linestyle='--', linewidth=1.5)

        # Find corner points of feasible region
        corner_points = self.find_corner_points()

        # Plot corner points
        for i, (x_val, y_val) in enumerate(corner_points):
            ax.plot(x_val, y_val, 'ro', markersize=12, zorder=5)
            ax.annotate(f'  Point {i+1}\n  ({x_val:.1f}, {y_val:.1f})',
                       xy=(x_val, y_val), fontsize=10, fontweight='bold')

        # Evaluate objective at corner points
        print("\n" + "="*70)
        print("GRAPHICAL METHOD SOLUTION")
        print("="*70)
        print("\nCorner Points and Objective Values:")
        print("-"*70)

        best_point = None
        best_cost = float('inf')

        for i, (x1, x2) in enumerate(corner_points):
            cost = self.data['Oatmeal']['cost'] * x1 + self.data['Lentils']['cost'] * x2
            ghg = self.data['Oatmeal']['ghg'] * x1 + self.data['Lentils']['ghg'] * x2
            calories = self.data['Oatmeal']['calories'] * x1 + self.data['Lentils']['calories'] * x2
            protein = self.data['Oatmeal']['protein'] * x1 + self.data['Lentils']['protein'] * x2
            fiber = self.data['Oatmeal']['fiber'] * x1 + self.data['Lentils']['fiber'] * x2

            print(f"Point {i+1}: Oatmeal={x1:.2f}, Lentils={x2:.2f}")
            print(f"  Cost: ${cost:.2f}, GHG: {ghg:.2f} kg, Calories: {calories:.0f}, Protein: {protein:.1f}g, Fiber: {fiber:.1f}g")

            # For multi-objective, use weighted sum (cost_weight=1, ghg_weight=10)
            objective = cost + 10 * ghg
            print(f"  Weighted Objective: {objective:.2f}")

            if objective < best_cost and self.is_feasible(x1, x2):
                best_cost = objective
                best_point = (x1, x2, cost, ghg, calories, protein, fiber)
            print()

        # Highlight optimal point
        if best_point:
            x_opt, y_opt = best_point[0], best_point[1]
            ax.plot(x_opt, y_opt, 'g*', markersize=25, zorder=6, label='Optimal Solution')

            print("="*70)
            print("OPTIMAL SOLUTION:")
            print("="*70)
            print(f"Oatmeal servings: {best_point[0]:.2f} (Weight: {best_point[0]*100:.0f}g)")
            print(f"Lentils servings: {best_point[1]:.2f} (Weight: {best_point[1]*100:.0f}g)")
            print(f"Total Cost: ${best_point[2]:.2f}")
            print(f"Total GHG: {best_point[3]:.2f} kg CO2e")
            print(f"Total Calories: {best_point[4]:.0f} kcal")
            print(f"Total Protein: {best_point[5]:.1f} g")
            print(f"Total Fiber: {best_point[6]:.1f} g")
            print("="*70)

        # Formatting
        ax.set_xlim(0, 25)
        ax.set_ylim(0, 25)
        ax.set_xlabel('Oatmeal Servings (100g each)', fontsize=14, fontweight='bold')
        ax.set_ylabel('Lentils Servings (100g each)', fontsize=14, fontweight='bold')
        ax.set_title('Graphical Method for 2-Food Diet Optimization', fontsize=16, fontweight='bold')
        ax.legend(loc='upper right', fontsize=10)
        ax.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig('graphical_method_solution.png', dpi=300, bbox_inches='tight')
        print("\nGraphical solution plot saved as 'graphical_method_solution.png'\n")
        plt.show()

    def is_feasible(self, x1, x2):
        """Check if a point satisfies all constraints"""
        calories = self.data['Oatmeal']['calories'] * x1 + self.data['Lentils']['calories'] * x2
        protein = self.data['Oatmeal']['protein'] * x1 + self.data['Lentils']['protein'] * x2
        fiber = self.data['Oatmeal']['fiber'] * x1 + self.data['Lentils']['fiber'] * x2

        return (x1 >= 0 and x2 >= 0 and 
                calories >= self.min_calories and
                protein >= self.min_protein and
                fiber >= self.min_fiber and
                x1 <= self.max_servings and x2 <= self.max_servings)

    def find_corner_points(self):
        """
        Find corner points of the feasible region by solving constraint intersections
        """
        points = []

        # Intersection of calories and protein constraints
        # 389*x1 + 116*x2 = 2000
        # 16.9*x1 + 9*x2 = 50
        A = np.array([[389, 116], [16.9, 9]])
        b = np.array([2000, 50])
        try:
            sol = np.linalg.solve(A, b)
            if sol[0] >= 0 and sol[1] >= 0:
                points.append(tuple(sol))
        except:
            pass

        # Intersection of calories and fiber constraints
        A = np.array([[389, 116], [10.6, 7.9]])
        b = np.array([2000, 25])
        try:
            sol = np.linalg.solve(A, b)
            if sol[0] >= 0 and sol[1] >= 0:
                points.append(tuple(sol))
        except:
            pass

        # Intersection of protein and fiber constraints
        A = np.array([[16.9, 9], [10.6, 7.9]])
        b = np.array([50, 25])
        try:
            sol = np.linalg.solve(A, b)
            if sol[0] >= 0 and sol[1] >= 0:
                points.append(tuple(sol))
        except:
            pass

        # Add axis intersections
        # Calories constraint at x1=0
        x2_cal = self.min_calories / self.data['Lentils']['calories']
        if x2_cal >= 0 and x2_cal <= self.max_servings:
            points.append((0, x2_cal))

        # Protein constraint at x1=0
        x2_prot = self.min_protein / self.data['Lentils']['protein']
        if x2_prot >= 0 and x2_prot <= self.max_servings:
            points.append((0, x2_prot))

        return points


def main():
    print("="*70)
    print("GRAPHICAL METHOD FOR LINEAR PROGRAMMING")
    print("Simplified 2-Food Diet Problem")
    print("="*70)

    solver = GraphicalDietSolver()
    solver.plot_constraints()


if __name__ == "__main__":
    main()
