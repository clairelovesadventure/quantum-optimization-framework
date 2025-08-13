#!/usr/bin/env python3
"""
Quantum-Inspired Optimization Framework Demo Script
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List

class SimpleQuantumAnnealer:
    """Simplified quantum annealing algorithm implementation"""
    
    def __init__(self, initial_temp=100.0, final_temp=0.01, cooling_rate=0.95):
        self.initial_temp = initial_temp
        self.final_temp = final_temp
        self.cooling_rate = cooling_rate
        self.energy_history = []
        self.temperature_history = []
    
    def solve(self, qubo_matrix: np.ndarray, max_iterations: int = 1000) -> Dict:
        """Solve QUBO problem"""
        n_vars = qubo_matrix.shape[0]
        
        # Initialize random solution
        current_solution = np.random.choice([0, 1], size=n_vars)
        current_energy = self._calculate_energy(current_solution, qubo_matrix)
        
        best_solution = current_solution.copy()
        best_energy = current_energy
        
        temperature = self.initial_temp
        
        # Record history
        self.energy_history = [current_energy]
        self.temperature_history = [temperature]
        
        print("🔬 Starting quantum annealing algorithm...")
        
        for iteration in range(max_iterations):
            # Generate new solution (flip one random bit)
            new_solution = current_solution.copy()
            flip_idx = np.random.randint(0, n_vars)
            new_solution[flip_idx] = 1 - new_solution[flip_idx]
            
            # Calculate new energy
            new_energy = self._calculate_energy(new_solution, qubo_matrix)
            
            # Metropolis criterion
            if new_energy < current_energy or np.random.random() < np.exp((current_energy - new_energy) / temperature):
                current_solution = new_solution
                current_energy = new_energy
                
                # Update best solution
                if current_energy < best_energy:
                    best_solution = current_solution.copy()
                    best_energy = current_energy
            
            # Record history
            self.energy_history.append(current_energy)
            self.temperature_history.append(temperature)
            
            # Update temperature
            temperature *= self.cooling_rate
            
            # Check termination condition
            if temperature < self.final_temp:
                break
            
            # Show progress
            if iteration % 100 == 0:
                print(f"Iteration {iteration}: Current energy = {current_energy:.4f}, Best energy = {best_energy:.4f}, Temperature = {temperature:.4f}")
        
        print(f"✅ Algorithm completed! Best energy: {best_energy:.6f}")
        
        return {
            'solution': best_solution,
            'energy': best_energy,
            'iterations': len(self.energy_history)
        }
    
    def _calculate_energy(self, solution: np.ndarray, qubo_matrix: np.ndarray) -> float:
        """Calculate solution energy"""
        return solution.T @ qubo_matrix @ solution


class SimpleQUBOModel:
    """Simplified QUBO model"""
    
    def __init__(self, n_variables: int):
        self.n_variables = n_variables
        self.matrix = np.zeros((n_variables, n_variables))
    
    def add_linear_term(self, variable: int, coefficient: float):
        """Add linear term"""
        self.matrix[variable, variable] += coefficient
    
    def add_quadratic_term(self, var1: int, var2: int, coefficient: float):
        """Add quadratic term"""
        self.matrix[var1, var2] += coefficient
        self.matrix[var2, var1] += coefficient
    
    def get_matrix(self) -> np.ndarray:
        """Get QUBO matrix"""
        return self.matrix.copy()


class SimpleVisualizer:
    """Simplified visualizer"""
    
    def __init__(self):
        plt.style.use('default')
        # Set font for better display
        try:
            plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'DejaVu Sans']
            plt.rcParams['axes.unicode_minus'] = False
        except:
            pass
    
    def plot_energy_convergence(self, energy_history: List[float], temperature_history: List[float]):
        """Plot energy convergence curves"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Energy convergence curve
        ax1.plot(energy_history, 'b-', linewidth=1.5, alpha=0.8)
        ax1.set_title('Energy Convergence Curve', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Iterations')
        ax1.set_ylabel('Energy Value')
        ax1.grid(True, alpha=0.3)
        
        # Temperature change curve
        ax2.semilogy(temperature_history, 'r-', linewidth=1.5, alpha=0.8)
        ax2.set_title('Temperature Change Curve', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Iterations')
        ax2.set_ylabel('Temperature (Log Scale)')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def plot_qubo_matrix(self, qubo_matrix: np.ndarray):
        """Plot QUBO matrix"""
        plt.figure(figsize=(8, 6))
        plt.imshow(qubo_matrix, cmap='RdBu_r', aspect='equal')
        plt.colorbar(label='Coefficient Value')
        plt.title('QUBO Matrix Visualization', fontsize=14, fontweight='bold')
        plt.xlabel('Variable Index')
        plt.ylabel('Variable Index')
        
        # Add value labels
        for i in range(qubo_matrix.shape[0]):
            for j in range(qubo_matrix.shape[1]):
                plt.text(j, i, f'{qubo_matrix[i, j]:.2f}', 
                        ha='center', va='center', fontsize=8)
        
        plt.tight_layout()
        plt.show()


def create_graph_partitioning_qubo(n_nodes: int, edge_probability: float = 0.3) -> SimpleQUBOModel:
    """Create QUBO model for graph partitioning problem"""
    print(f"📊 Creating graph partitioning QUBO model (nodes: {n_nodes})")
    
    # Create random graph
    np.random.seed(42)
    edges = []
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            if np.random.random() < edge_probability:
                weight = np.random.uniform(1.0, 5.0)
                edges.append((i, j, weight))
    
    print(f"Generated {len(edges)} edges")
    
    # Create QUBO model
    qubo = SimpleQUBOModel(n_nodes)
    
    # Objective function: minimize cross-partition edge weights
    for i, j, weight in edges:
        qubo.add_quadratic_term(i, j, weight)
    
    # Constraint: ensure balanced partition sizes
    partition_size = n_nodes // 2
    balance_weight = 2.0
    
    # Linear terms
    for i in range(n_nodes):
        qubo.add_linear_term(i, -2 * balance_weight * partition_size)
    
    # Quadratic terms
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            qubo.add_quadratic_term(i, j, 2 * balance_weight)
    
    return qubo


def main():
    """Main demonstration function"""
    print("🌟 Quantum-Inspired Optimization Framework Demo")
    print("=" * 50)
    
    # 1. Create QUBO model
    print("\n1️⃣ Creating QUBO model for graph partitioning problem")
    qubo = create_graph_partitioning_qubo(n_nodes=8, edge_probability=0.4)
    
    # 2. Visualize QUBO matrix
    print("\n2️⃣ Visualizing QUBO matrix")
    visualizer = SimpleVisualizer()
    visualizer.plot_qubo_matrix(qubo.get_matrix())
    
    # 3. Run quantum annealing algorithm
    print("\n3️⃣ Running quantum annealing algorithm")
    annealer = SimpleQuantumAnnealer(
        initial_temp=50.0,
        final_temp=0.01,
        cooling_rate=0.95
    )
    
    result = annealer.solve(qubo.get_matrix(), max_iterations=500)
    
    # 4. Display results
    print(f"\n4️⃣ Solution results:")
    print(f"   Best solution: {result['solution']}")
    print(f"   Best energy: {result['energy']:.6f}")
    print(f"   Iterations: {result['iterations']}")
    
    # 5. Visualize algorithm performance
    print("\n5️⃣ Visualizing algorithm performance")
    visualizer.plot_energy_convergence(
        annealer.energy_history,
        annealer.temperature_history
    )
    
    # 6. Analyze partitioning results
    print("\n6️⃣ Analyzing partitioning results")
    solution = result['solution']
    partition1 = np.where(solution == 1)[0]
    partition2 = np.where(solution == 0)[0]
    
    print(f"   Partition 1 (nodes): {partition1}")
    print(f"   Partition 2 (nodes): {partition2}")
    print(f"   Partition sizes: {len(partition1)} / {len(partition2)}")
    
    # Calculate cut weight
    cut_weight = 0.0
    for i in partition1:
        for j in partition2:
            if qubo.matrix[i, j] != 0:
                cut_weight += qubo.matrix[i, j]
    
    print(f"   Cut weight: {cut_weight:.4f}")
    
    print("\n🎉 Demo completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
