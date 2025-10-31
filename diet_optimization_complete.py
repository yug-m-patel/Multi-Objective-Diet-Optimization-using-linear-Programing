
"""
Multi-Objective Diet Optimization using Linear Programming
Author: Yug Patel
Date: October 31, 2025

This program solves a multi-objective diet optimization problem that:
1. Minimizes total cost
2. Minimizes greenhouse gas emissions
3. Meets all nutritional requirements

Methods implemented:
- Linear Programming using PuLP (Simplex method)
- Multi-objective optimization with weighted objectives
- Sensitivity analysis with different weight combinations
"""

import pandas as pd
import numpy as np
from pulp import LpProblem, LpMinimize, LpVariable, lpSum, value, PULP_CBC_CMD
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class DietOptimizer:
    """
    A class to solve multi-objective diet optimization problems using Linear Programming
    """

    def __init__(self, dataset_path='food_nutrition_ghg_dataset.csv'):
        """
        Initialize the diet optimizer with a food dataset

        Parameters:
        -----------
        dataset_path : str
            Path to the CSV file containing food data
        """
        self.df = pd.read_csv(dataset_path)
        self.foods = self.df['Food'].tolist()
        self.results = []

    def solve_diet_problem(self, 
                          min_calories=2000, 
                          max_calories=2500,
                          min_protein=50,
                          min_fat=30,
                          min_fiber=25,
                          max_servings_per_food=10,
                          cost_weight=1.0,
                          ghg_weight=10.0,
                          verbose=True):
        """
        Solve the multi-objective diet optimization problem

        Parameters:
        -----------
        min_calories : float
            Minimum daily calorie requirement
        max_calories : float
            Maximum daily calorie limit
        min_protein : float
            Minimum protein requirement (grams)
        min_fat : float
            Minimum fat requirement (grams)
        min_fiber : float
            Minimum fiber requirement (grams)
        max_servings_per_food : float
            Maximum servings (100g units) per food item
        cost_weight : float
            Weight for cost objective in multi-objective function
        ghg_weight : float
            Weight for GHG emissions objective
        verbose : bool
            Print detailed results

        Returns:
        --------
        dict : Solution details including food quantities and objectives
        """

        # Create the LP problem
        prob = LpProblem('MultiObjective_Diet_Optimization', LpMinimize)

        # Decision variables: servings of each food (1 serving = 100g)
        servings = LpVariable.dicts('servings', 
                                    self.foods, 
                                    lowBound=0, 
                                    upBound=max_servings_per_food)

        # Create dictionaries for easy access
        cost = dict(zip(self.df['Food'], self.df['Cost_per_100g']))
        ghg = dict(zip(self.df['Food'], self.df['GHG_kg_CO2e']))
        calories = dict(zip(self.df['Food'], self.df['Calories']))
        protein = dict(zip(self.df['Food'], self.df['Protein_g']))
        fat = dict(zip(self.df['Food'], self.df['Fat_g']))
        fiber = dict(zip(self.df['Food'], self.df['Fiber_g']))

        # Objective function: Weighted sum of cost and GHG emissions
        prob += (cost_weight * lpSum([cost[f] * servings[f] for f in self.foods]) + 
                ghg_weight * lpSum([ghg[f] * servings[f] for f in self.foods])), "Total_Weighted_Objective"

        # Constraints
        # 1. Minimum calories
        prob += lpSum([calories[f] * servings[f] for f in self.foods]) >= min_calories, 'Min_Calories'

        # 2. Maximum calories
        prob += lpSum([calories[f] * servings[f] for f in self.foods]) <= max_calories, 'Max_Calories'

        # 3. Minimum protein
        prob += lpSum([protein[f] * servings[f] for f in self.foods]) >= min_protein, 'Min_Protein'

        # 4. Minimum fat
        prob += lpSum([fat[f] * servings[f] for f in self.foods]) >= min_fat, 'Min_Fat'

        # 5. Minimum fiber
        prob += lpSum([fiber[f] * servings[f] for f in self.foods]) >= min_fiber, 'Min_Fiber'

        # Solve the problem
        prob.solve(PULP_CBC_CMD(msg=0))

        # Extract results
        total_cost = value(lpSum([cost[f] * servings[f] for f in self.foods]))
        total_ghg = value(lpSum([ghg[f] * servings[f] for f in self.foods]))
        total_calories = value(lpSum([calories[f] * servings[f] for f in self.foods]))
        total_protein = value(lpSum([protein[f] * servings[f] for f in self.foods]))
        total_fat = value(lpSum([fat[f] * servings[f] for f in self.foods]))
        total_fiber = value(lpSum([fiber[f] * servings[f] for f in self.foods]))

        # Get selected foods
        selected_foods = []
        for f in self.foods:
            qty = servings[f].varValue
            if qty > 0.01:  # Only include foods with significant quantity
                selected_foods.append({
                    'Food': f,
                    'Servings_100g': round(qty, 2),
                    'Weight_g': round(qty * 100, 2),
                    'Cost': round(cost[f] * qty, 2),
                    'GHG': round(ghg[f] * qty, 2)
                })

        result = {
            'status': prob.status,
            'total_cost': round(total_cost, 2),
            'total_ghg': round(total_ghg, 2),
            'total_calories': round(total_calories, 2),
            'total_protein': round(total_protein, 2),
            'total_fat': round(total_fat, 2),
            'total_fiber': round(total_fiber, 2),
            'selected_foods': selected_foods,
            'cost_weight': cost_weight,
            'ghg_weight': ghg_weight
        }

        if verbose:
            self.print_solution(result)

        return result

    def print_solution(self, result):
        """Print formatted solution"""
        print("\n" + "="*70)
        print("DIET OPTIMIZATION SOLUTION")
        print("="*70)
        print(f"Optimization Status: {'Optimal' if result['status'] == 1 else 'Not Optimal'}")
        print(f"Cost Weight: {result['cost_weight']}, GHG Weight: {result['ghg_weight']}")
        print("\n" + "-"*70)
        print("OBJECTIVE VALUES:")
        print("-"*70)
        print(f"Total Daily Cost:       ${result['total_cost']:.2f}")
        print(f"Total Daily GHG:        {result['total_ghg']:.2f} kg CO2e")
        print("\n" + "-"*70)
        print("NUTRITIONAL SUMMARY:")
        print("-"*70)
        print(f"Total Calories:         {result['total_calories']:.2f} kcal")
        print(f"Total Protein:          {result['total_protein']:.2f} g")
        print(f"Total Fat:              {result['total_fat']:.2f} g")
        print(f"Total Fiber:            {result['total_fiber']:.2f} g")
        print("\n" + "-"*70)
        print("SELECTED FOODS (Daily Quantities):")
        print("-"*70)
        print(f"{'Food':<25} {'Servings':<12} {'Weight (g)':<12} {'Cost ($)':<10} {'GHG (kg)':<10}")
        print("-"*70)
        for food in result['selected_foods']:
            print(f"{food['Food']:<25} {food['Servings_100g']:<12} {food['Weight_g']:<12} "
                  f"{food['Cost']:<10} {food['GHG']:<10}")
        print("="*70 + "\n")

    def sensitivity_analysis(self, ghg_weights=[1, 5, 10, 20, 50], cost_weight=1.0):
        """
        Perform sensitivity analysis by varying GHG weight

        Parameters:
        -----------
        ghg_weights : list
            List of GHG weights to test
        cost_weight : float
            Fixed cost weight

        Returns:
        --------
        pd.DataFrame : Results for each weight combination
        """
        results = []

        print("\nPerforming Sensitivity Analysis...")
        print("="*70)

        for ghg_w in ghg_weights:
            print(f"\nSolving with Cost Weight={cost_weight}, GHG Weight={ghg_w}...")
            result = self.solve_diet_problem(
                cost_weight=cost_weight,
                ghg_weight=ghg_w,
                verbose=False
            )
            results.append({
                'Cost_Weight': cost_weight,
                'GHG_Weight': ghg_w,
                'Total_Cost': result['total_cost'],
                'Total_GHG': result['total_ghg'],
                'Total_Calories': result['total_calories'],
                'Total_Protein': result['total_protein'],
                'Num_Foods': len(result['selected_foods'])
            })

        self.results = results
        return pd.DataFrame(results)

    def plot_pareto_frontier(self):
        """Plot Pareto frontier showing trade-off between cost and GHG"""
        if not self.results:
            print("No results available. Run sensitivity_analysis() first.")
            return

        df_results = pd.DataFrame(self.results)

        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        # Plot 1: Cost vs GHG (Pareto Frontier)
        ax1 = axes[0, 0]
        scatter = ax1.scatter(df_results['Total_Cost'], 
                            df_results['Total_GHG'],
                            c=df_results['GHG_Weight'],
                            s=100,
                            cmap='viridis',
                            alpha=0.7)
        ax1.plot(df_results['Total_Cost'], df_results['Total_GHG'], 'k--', alpha=0.3)
        ax1.set_xlabel('Total Cost ($)', fontsize=12)
        ax1.set_ylabel('Total GHG (kg CO2e)', fontsize=12)
        ax1.set_title('Pareto Frontier: Cost vs GHG Emissions', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        plt.colorbar(scatter, ax=ax1, label='GHG Weight')

        # Plot 2: GHG Weight vs Objectives
        ax2 = axes[0, 1]
        ax2_twin = ax2.twinx()
        line1 = ax2.plot(df_results['GHG_Weight'], df_results['Total_Cost'], 
                        'b-o', linewidth=2, markersize=8, label='Cost')
        line2 = ax2_twin.plot(df_results['GHG_Weight'], df_results['Total_GHG'], 
                             'r-s', linewidth=2, markersize=8, label='GHG')
        ax2.set_xlabel('GHG Weight', fontsize=12)
        ax2.set_ylabel('Total Cost ($)', color='b', fontsize=12)
        ax2_twin.set_ylabel('Total GHG (kg CO2e)', color='r', fontsize=12)
        ax2.set_title('Impact of GHG Weight on Objectives', fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)

        # Combine legends
        lines = line1 + line2
        labels = [l.get_label() for l in lines]
        ax2.legend(lines, labels, loc='upper left')

        # Plot 3: Nutritional Content
        ax3 = axes[1, 0]
        nutrients = ['Total_Calories', 'Total_Protein']
        for nutrient in nutrients:
            ax3.plot(df_results['GHG_Weight'], df_results[nutrient], 
                    marker='o', linewidth=2, markersize=8, label=nutrient.replace('Total_', ''))
        ax3.set_xlabel('GHG Weight', fontsize=12)
        ax3.set_ylabel('Nutrient Amount', fontsize=12)
        ax3.set_title('Nutritional Content vs GHG Weight', fontsize=14, fontweight='bold')
        ax3.legend()
        ax3.grid(True, alpha=0.3)

        # Plot 4: Number of Foods Selected
        ax4 = axes[1, 1]
        ax4.bar(df_results['GHG_Weight'].astype(str), df_results['Num_Foods'], 
               color='skyblue', edgecolor='black')
        ax4.set_xlabel('GHG Weight', fontsize=12)
        ax4.set_ylabel('Number of Foods Selected', fontsize=12)
        ax4.set_title('Diet Diversity vs GHG Weight', fontsize=14, fontweight='bold')
        ax4.grid(True, alpha=0.3, axis='y')

        plt.tight_layout()
        plt.savefig('diet_optimization_analysis.png', dpi=300, bbox_inches='tight')
        print("\nAnalysis plots saved as 'diet_optimization_analysis.png'")
        plt.show()

    def export_results(self, filename='diet_optimization_results.csv'):
        """Export all results to CSV"""
        if not self.results:
            print("No results available. Run sensitivity_analysis() first.")
            return

        df_results = pd.DataFrame(self.results)
        df_results.to_csv(filename, index=False)
        print(f"\nResults exported to '{filename}'")


def main():
    """
    Main function to run the complete diet optimization analysis
    """

    print("="*70)
    print("MULTI-OBJECTIVE DIET OPTIMIZATION PROGRAM")
    print("Linear Programming with Cost and Environmental Objectives")
    print("="*70)

    # Initialize optimizer
    optimizer = DietOptimizer('food_nutrition_ghg_dataset.csv')

    print("\n[1] Dataset loaded successfully!")
    print(f"    Total foods available: {len(optimizer.foods)}")

    # Solve with default parameters
    print("\n[2] Solving diet optimization with balanced objectives...")
    solution1 = optimizer.solve_diet_problem(
        cost_weight=1.0,
        ghg_weight=10.0,
        verbose=True
    )

    # Solve with cost-focused objective
    print("\n[3] Solving diet optimization with COST-FOCUSED objective...")
    solution2 = optimizer.solve_diet_problem(
        cost_weight=1.0,
        ghg_weight=1.0,  # Lower weight on GHG
        verbose=True
    )

    # Solve with environment-focused objective
    print("\n[4] Solving diet optimization with ENVIRONMENT-FOCUSED objective...")
    solution3 = optimizer.solve_diet_problem(
        cost_weight=1.0,
        ghg_weight=50.0,  # Higher weight on GHG
        verbose=True
    )

    # Perform sensitivity analysis
    print("\n[5] Performing comprehensive sensitivity analysis...")
    results_df = optimizer.sensitivity_analysis(
        ghg_weights=[1, 5, 10, 20, 50],
        cost_weight=1.0
    )

    print("\nSensitivity Analysis Results:")
    print(results_df.to_string(index=False))

    # Generate visualizations
    print("\n[6] Generating visualization plots...")
    optimizer.plot_pareto_frontier()

    # Export results
    print("\n[7] Exporting results...")
    optimizer.export_results('diet_optimization_results.csv')

    print("\n" + "="*70)
    print("ANALYSIS COMPLETE!")
    print("="*70)
    print("\nGenerated Files:")
    print("  1. diet_optimization_results.csv - Detailed results")
    print("  2. diet_optimization_analysis.png - Visualization plots")
    print("\nNext Steps:")
    print("  - Review the Pareto frontier to understand cost-GHG trade-offs")
    print("  - Adjust constraint values based on specific dietary needs")
    print("  - Add more foods or nutrients for comprehensive planning")
    print("="*70)


if __name__ == "__main__":
    main()
