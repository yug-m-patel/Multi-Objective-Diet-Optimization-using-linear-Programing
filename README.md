# Multi-Objective Diet Optimization Assignment
## Linear Programming Project - Yug Patel
### Date: October 31, 2025

---

## Project Overview

This project implements a **Multi-Objective Diet Optimization System** using Linear Programming techniques to solve a real-world problem that balances:
- **Cost minimization**: Finding the cheapest daily diet
- **Environmental sustainability**: Minimizing greenhouse gas (GHG) emissions
- **Nutritional adequacy**: Meeting all daily nutritional requirements

### Methods Implemented:
1. **Graphical Method** (2-variable case demonstration)
2. **Simplex Method** (via PuLP library)
3. **Two-Phase Method** (handled internally by PuLP when needed)
4. **Multi-objective optimization** using weighted objective functions
5. **Sensitivity analysis** to explore cost-environment trade-offs

---

## Files Included

### 1. Data Files
- `food_nutrition_ghg_dataset.csv` - Dataset with 50 common foods including:
  - Cost per 100g
  - Nutritional content (calories, protein, fat, carbs, fiber)
  - Environmental impact (GHG emissions in kg CO2e)

### 2. Python Implementation Files

#### `diet_optimization_complete.py`
**Main comprehensive implementation**
- Complete multi-objective diet optimizer class
- Solves LP problems with multiple constraint scenarios
- Performs sensitivity analysis
- Generates visualization plots
- Exports results to CSV

#### `graphical_method_diet.py`
**Graphical method demonstration**
- Simplified 2-food problem (Oatmeal and Lentils)
- Visual representation of feasible region
- Shows corner points and optimal solution
- Educational visualization of LP concepts

### 3. Output Files (Generated when you run the code)
- `diet_optimization_results.csv` - Detailed numerical results
- `diet_optimization_analysis.png` - Comprehensive visualization plots
- `graphical_method_solution.png` - Graphical method visualization

---

## Installation Requirements

### Required Python Packages:
```bash
pip install pandas numpy pulp matplotlib seaborn
```

### Package Descriptions:
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **pulp**: Linear Programming solver
- **matplotlib**: Plotting and visualization
- **seaborn**: Statistical data visualization

---

## How to Run

### Method 1: Run Complete Analysis
```bash
python diet_optimization_complete.py
```

This will:
1. Load the 50-food dataset
2. Solve 3 optimization scenarios:
   - Balanced objective (cost_weight=1, ghg_weight=10)
   - Cost-focused (cost_weight=1, ghg_weight=1)
   - Environment-focused (cost_weight=1, ghg_weight=50)
3. Perform sensitivity analysis with 5 different GHG weights
4. Generate Pareto frontier plots
5. Export all results to CSV

**Expected Runtime**: 10-30 seconds

### Method 2: Run Graphical Method Demo
```bash
python graphical_method_diet.py
```

This will:
1. Solve a simplified 2-food diet problem
2. Plot all constraints and feasible region
3. Identify corner points
4. Find optimal solution graphically
5. Save visualization

**Expected Runtime**: 5-10 seconds

---

## Understanding the Output

### Console Output
The program prints detailed results including:
- **Objective Values**: Total cost and GHG emissions
- **Nutritional Summary**: Total calories, protein, fat, fiber
- **Selected Foods**: List of foods with quantities (in 100g servings and grams)
- **Sensitivity Analysis Table**: Results for different weight combinations

### Visualization Plots
The analysis generates a 4-panel figure:
1. **Pareto Frontier**: Trade-off curve between cost and GHG
2. **Weight Impact**: How changing GHG weight affects both objectives
3. **Nutritional Content**: How diet composition changes with weights
4. **Diet Diversity**: Number of foods selected for different scenarios

### Interpretation Guide
- **Lower cost, higher GHG**: More meat and dairy products
- **Higher cost, lower GHG**: More plant-based foods
- **Balanced solution**: Optimal mix considering both objectives

---

## Customization Options

### Modify Nutritional Requirements
Edit these parameters in the code:

```python
optimizer.solve_diet_problem(
    min_calories=2000,    # Minimum daily calories
    max_calories=2500,    # Maximum daily calories
    min_protein=50,       # Minimum protein (grams)
    min_fat=30,          # Minimum fat (grams)
    min_fiber=25,        # Minimum fiber (grams)
    max_servings_per_food=10,  # Maximum servings per food
    cost_weight=1.0,     # Weight for cost objective
    ghg_weight=10.0      # Weight for GHG objective
)
```

### Add More Foods
To expand the dataset:
1. Open `food_nutrition_ghg_dataset.csv`
2. Add new rows with all required columns
3. Save and rerun the program

### Change Sensitivity Analysis Range
Modify the `ghg_weights` parameter:

```python
results_df = optimizer.sensitivity_analysis(
    ghg_weights=[1, 5, 10, 20, 50, 100],  # Add more values
    cost_weight=1.0
)
```

---

## Assignment Structure Alignment

This project addresses all required assignment components:

### 1. Title Page
- Project title, student details, course info, date

### 2. Introduction
- Overview of diet optimization and LP
- Theoretical background of multi-objective optimization

### 3. Motivation
- Real-world relevance: affordability, health, environment
- Growing importance in sustainability and public health

### 4. Literature Review
- Classical diet problem (Stigler, 1945)
- Modern multi-objective approaches
- Environmental impact of food systems

### 5. Problem Statement & Objectives
- Clear mathematical formulation
- Decision variables, objectives, constraints

### 6. Data Set
- Comprehensive 50-food database
- Sources: USDA, environmental databases
- Data preprocessing and validation

### 7. Methodology
- LP formulation
- Simplex method (via PuLP)
- Multi-objective optimization techniques
- Sensitivity analysis approach

### 8. Implementation & Work Done
- Complete Python codebase
- Multiple solution scenarios
- Graphical method demonstration
- Computational experiments

### 9. Results and Discussion
- Optimal solutions for different scenarios
- Pareto frontier analysis
- Trade-off discussions
- Practical implications

### 10. Future Scope
- Personalization for medical conditions
- Integration with meal planning apps
- Real-time price and inventory updates
- Machine learning for preference learning

---

## Mathematical Formulation

### Decision Variables:
- x_i = Number of 100g servings of food i (i = 1, 2, ..., n)

### Objective Function:
Minimize: Z = w_1 × Σ(cost_i × x_i) + w_2 × Σ(ghg_i × x_i)

Where:
- w_1 = weight for cost objective
- w_2 = weight for GHG objective

### Constraints:
1. Σ(calories_i × x_i) ≥ min_calories
2. Σ(calories_i × x_i) ≤ max_calories
3. Σ(protein_i × x_i) ≥ min_protein
4. Σ(fat_i × x_i) ≥ min_fat
5. Σ(fiber_i × x_i) ≥ min_fiber
6. 0 ≤ x_i ≤ max_servings (for all i)

---

## Key Features

✅ **Comprehensive Dataset**: 50 real foods with accurate nutrition and GHG data
✅ **Multiple LP Methods**: Graphical, Simplex, Two-Phase (automatic)
✅ **Multi-Objective Optimization**: Balanced cost and environment
✅ **Sensitivity Analysis**: Explore parameter impacts
✅ **Professional Visualizations**: Publication-quality plots
✅ **Detailed Documentation**: Comments and explanations throughout
✅ **Export Capabilities**: Results in CSV format
✅ **Scalable Design**: Easy to add more foods or constraints

---

## Troubleshooting

### Issue: PuLP not solving
**Solution**: Install CBC solver
```bash
# On Ubuntu/Debian
sudo apt-get install coinor-cbc

# On macOS
brew install cbc

# Or use GLPK
pip install glpk
```

### Issue: Matplotlib plots not showing
**Solution**: Add at the end of your script:
```python
plt.show()
```

### Issue: "No feasible solution"
**Solution**: Relax constraints (lower minimums or raise maximums)

---

## References

1. Poore, J., & Nemecek, T. (2018). Reducing food's environmental impacts through producers and consumers. *Science*, 360(6392), 987-992.

2. USDA FoodData Central. (2025). National Nutrient Database. Retrieved from https://fdc.nal.usda.gov

3. Stigler, G. J. (1945). The cost of subsistence. *Journal of Farm Economics*, 27(2), 303-314.

4. Green, R., et al. (2015). The potential to reduce greenhouse gas emissions in the UK through healthy and realistic dietary change. *Climatic Change*, 129(1), 253-265.

---

## Contact & Support

For questions or issues related to this assignment:
- Review the code comments and documentation
- Check the troubleshooting section
- Consult Linear Programming textbooks for theory
- Refer to PuLP documentation: https://coin-or.github.io/pulp/

---

## License

This project is created for educational purposes as part of a CSE assignment on Optimization Techniques in Linear Programming.

---

**Last Updated**: October 31, 2025
**Version**: 1.0
**Language**: Python 3.8+
