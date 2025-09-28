# ARTIFICIAL INTELLIGENCE LAB  
## ASSIGNMENT-4: Genetic Algorithm vs Beam Search Comparison
"""
**Date:** 28/09/2025  
**Roll Number:** 25s08res107  
**Name:** Mohammad Umair  

Problem: Generate sequences of length 5 from vocabulary V={'A','B','C','D'}
Fitness: Sum of ASCII values of characters

This implementation compares:
1. Beam Search with width k=3
2. Genetic Algorithm with population size 6 for 10 generations
"""

import random
from typing import List, Tuple, Dict

class SequenceGenerator:
    """
    Sequence generator using Beam Search and Genetic Algorithm
    
    Features:
    - Beam Search with configurable beam width
    - Genetic Algorithm with selection, crossover, mutation
    - Fitness evaluation based on ASCII sum
    - Comparative analysis of both approaches
    """
    
    def __init__(self, vocabulary: List[str], sequence_length: int = 5):
        """
        Initialize sequence generator
        
        Args:
            vocabulary: List of allowed characters
            sequence_length: Length of sequences to generate
        """
        self.vocabulary = vocabulary
        self.sequence_length = sequence_length
        self.ascii_values = {char: ord(char) for char in vocabulary}
        
        print(f"Vocabulary: {vocabulary}")
        print(f"Sequence Length: {sequence_length}")
        print(f"ASCII Values: {self.ascii_values}")
        print()
    
    def fitness(self, sequence: str) -> int:
        """
        Calculate fitness as sum of ASCII values
        
        Args:
            sequence: String sequence to evaluate
            
        Returns:
            Sum of ASCII values of all characters
        """
        return sum(ord(char) for char in sequence)
    
    def generate_random_sequence(self) -> str:
        """
        Generate a random sequence from vocabulary
        
        Returns:
            Random sequence of specified length
        """
        return ''.join(random.choices(self.vocabulary, k=self.sequence_length))
    
    def beam_search(self, beam_width: int = 3, verbose: bool = True) -> Tuple[str, int, List[str]]:
        """
        Beam Search algorithm for sequence generation
        
        BEAM SEARCH CHARACTERISTICS:
        - Deterministic: Same input always produces same output
        - Greedy: Always expands most promising candidates
        - Limited diversity: Focuses on top-k candidates only
        - Complete: Explores all positions systematically
        
        Args:
            beam_width: Number of candidates to keep at each step
            verbose: Whether to print progress
            
        Returns:
            tuple: (best_sequence, best_fitness, all_candidates)
        """
        if verbose:
            print("=" * 60)
            print("BEAM SEARCH")
            print("=" * 60)
            print(f"Beam Width: {beam_width}")
            print()
        
        # Initialize with empty sequences
        candidates = ['']
        
        for step in range(self.sequence_length):
            if verbose:
                print(f"Step {step + 1}:")
            
            # Expand all current candidates
            expanded_candidates = []
            for candidate in candidates:
                for char in self.vocabulary:
                    new_candidate = candidate + char
                    expanded_candidates.append(new_candidate)
            
            # Evaluate fitness of all expanded candidates
            candidate_fitness = [(seq, self.fitness(seq)) for seq in expanded_candidates]
            
            # Sort by fitness (descending) and select top-k
            candidate_fitness.sort(key=lambda x: x[1], reverse=True)
            candidates = [seq for seq, fit in candidate_fitness[:beam_width]]
            
            if verbose:
                print(f"  Expanded: {len(expanded_candidates)} candidates")
                print(f"  Top {beam_width} candidates:")
                for i, (seq, fit) in enumerate(candidate_fitness[:beam_width]):
                    print(f"    {i+1}. {seq} (fitness: {fit})")
                print()
        
        best_sequence, best_fitness = candidate_fitness[0]
        all_candidates = [seq for seq, fit in candidate_fitness]
        
        if verbose:
            print(f"FINAL RESULT:")
            print(f"Best Sequence: {best_sequence}")
            print(f"Best Fitness: {best_fitness}")
            print()
        
        return best_sequence, best_fitness, all_candidates
    
    def genetic_algorithm(self, 
                         population_size: int = 6, 
                         generations: int = 10,
                         mutation_rate: float = 0.1,
                         verbose: bool = True) -> Tuple[str, int, List[str]]:
        """
        Genetic Algorithm for sequence generation
        
        GENETIC ALGORITHM CHARACTERISTICS:
        - Stochastic: Random elements in selection, crossover, mutation
        - Population-based: Maintains diversity through multiple solutions
        - Exploratory: Can escape local optima through mutation
        - Emergent: Solutions evolve through generations
        
        Args:
            population_size: Number of individuals in population
            generations: Number of generations to evolve
            mutation_rate: Probability of mutation per character
            verbose: Whether to print progress
            
        Returns:
            tuple: (best_sequence, best_fitness, all_individuals)
        """
        if verbose:
            print("=" * 60)
            print("GENETIC ALGORITHM")
            print("=" * 60)
            print(f"Population Size: {population_size}")
            print(f"Generations: {generations}")
            print(f"Mutation Rate: {mutation_rate}")
            print()
        
        def initialize_population() -> List[str]:
            """Create initial random population"""
            return [self.generate_random_sequence() for _ in range(population_size)]
        
        def select_parents(population: List[str], fitness_scores: List[int]) -> List[str]:
            """
            Select parents using fitness-proportional selection
            
            WHY FITNESS-PROPORTIONAL SELECTION:
            - Higher fitness = higher selection probability
            - Maintains stochastic element for diversity
            - Prevents premature convergence
            """
            total_fitness = sum(fitness_scores)
            probabilities = [fit / total_fitness for fit in fitness_scores]
            return random.choices(population, weights=probabilities, k=2)
        
        def crossover(parent1: str, parent2: str) -> str:
            """
            Single-point crossover between two parents
            
            WHY SINGLE-POINT CROSSOVER:
            - Simple and effective
            - Preserves subsequences from both parents
            - Creates new combinations of existing genetic material
            """
            crossover_point = random.randint(1, self.sequence_length - 1)
            child = parent1[:crossover_point] + parent2[crossover_point:]
            return child
        
        def mutate(individual: str) -> str:
            """
            Mutate an individual by randomly changing one character
            
            WHY MUTATION IS IMPORTANT:
            - Introduces new genetic material
            - Helps escape local optima
            - Maintains population diversity
            """
            if random.random() < mutation_rate:
                mutation_point = random.randint(0, self.sequence_length - 1)
                new_char = random.choice([c for c in self.vocabulary if c != individual[mutation_point]])
                individual = individual[:mutation_point] + new_char + individual[mutation_point + 1:]
            return individual
        
        # Initialize population
        population = initialize_population()
        all_individuals = population.copy()
        
        if verbose:
            print("Initial Population:")
            for i, ind in enumerate(population):
                print(f"  {i+1}. {ind} (fitness: {self.fitness(ind)})")
            print()
        
        best_individual = max(population, key=self.fitness)
        best_fitness = self.fitness(best_individual)
        
        # Evolve through generations
        for generation in range(generations):
            if verbose:
                print(f"Generation {generation + 1}:")
            
            # Evaluate fitness
            fitness_scores = [self.fitness(ind) for ind in population]
            
            # Create new population
            new_population = []
            
            # Elitism: Keep best individual
            new_population.append(best_individual)
            
            # Generate remaining individuals through selection, crossover, mutation
            while len(new_population) < population_size:
                parent1, parent2 = select_parents(population, fitness_scores)
                child = crossover(parent1, parent2)
                child = mutate(child)
                new_population.append(child)
            
            population = new_population
            all_individuals.extend(population)
            
            # Update best individual
            current_best = max(population, key=self.fitness)
            current_fitness = self.fitness(current_best)
            
            if current_fitness > best_fitness:
                best_individual = current_best
                best_fitness = current_fitness
            
            if verbose:
                print(f"  Best: {best_individual} (fitness: {best_fitness})")
                print(f"  Population diversity: {len(set(population))} unique sequences")
        
        if verbose:
            print(f"\nFINAL RESULT:")
            print(f"Best Sequence: {best_individual}")
            print(f"Best Fitness: {best_fitness}")
            print()
        
        return best_individual, best_fitness, all_individuals
    
    def calculate_average(self, numbers: List[float]) -> float:
        """Calculate average without numpy"""
        return sum(numbers) / len(numbers) if numbers else 0
    
    def compare_methods(self, num_runs: int = 5):
        """
        Compare Beam Search and Genetic Algorithm across multiple runs
        
        COMPARATIVE ANALYSIS:
        - Diversity: Number of unique solutions explored
        - Determinism: Consistency across multiple runs
        - Performance: Best fitness achieved
        - Exploration vs Exploitation: Trade-off analysis
        """
        print("=" * 80)
        print("COMPARATIVE ANALYSIS: BEAM SEARCH vs GENETIC ALGORITHM")
        print("=" * 80)
        
        beam_results = []
        ga_results = []
        
        print(f"Running {num_runs} iterations of each method...")
        print()
        
        for run in range(num_runs):
            print(f"Run {run + 1}/{num_runs}")
            print("-" * 40)
            
            # Beam Search
            beam_seq, beam_fit, beam_candidates = self.beam_search(verbose=False)
            beam_results.append((beam_seq, beam_fit, beam_candidates))
            print(f"Beam Search: {beam_seq} (fitness: {beam_fit})")
            
            # Genetic Algorithm
            ga_seq, ga_fit, ga_individuals = self.genetic_algorithm(verbose=False)
            ga_results.append((ga_seq, ga_fit, ga_individuals))
            print(f"Genetic Algorithm: {ga_seq} (fitness: {ga_fit})")
            print()
        
        # Analysis
        print("=" * 80)
        print("ANALYSIS RESULTS")
        print("=" * 80)
        
        # Beam Search Analysis
        beam_sequences = [result[0] for result in beam_results]
        beam_fitnesses = [result[1] for result in beam_results]
        beam_unique_solutions = len(set(beam_sequences))
        
        print("BEAM SEARCH:")
        print(f"  Best Fitness: {max(beam_fitnesses)}")
        print(f"  Average Fitness: {self.calculate_average(beam_fitnesses):.2f}")
        print(f"  Unique Solutions Found: {beam_unique_solutions}/{num_runs}")
        print(f"  Consistent Results: {'Yes' if beam_unique_solutions == 1 else 'No'}")
        
        # Genetic Algorithm Analysis
        ga_sequences = [result[0] for result in ga_results]
        ga_fitnesses = [result[1] for result in ga_results]
        ga_unique_solutions = len(set(ga_sequences))
        
        # Calculate diversity (unique individuals explored)
        all_ga_individuals = []
        for result in ga_results:
            all_ga_individuals.extend(result[2])
        ga_diversity = len(set(all_ga_individuals))
        
        print("\nGENETIC ALGORITHM:")
        print(f"  Best Fitness: {max(ga_fitnesses)}")
        print(f"  Average Fitness: {self.calculate_average(ga_fitnesses):.2f}")
        print(f"  Unique Final Solutions: {ga_unique_solutions}/{num_runs}")
        print(f"  Total Unique Individuals Explored: {ga_diversity}")
        
        # Comparative Analysis
        print("\n" + "=" * 80)
        print("COMPARATIVE INSIGHTS")
        print("=" * 80)
        
        print("\n1. DIVERSITY OF SOLUTIONS:")
        print(f"   Beam Search explored {len(set(beam_results[0][2]))} unique candidates")
        print(f"   Genetic Algorithm explored {ga_diversity} unique individuals")
        print("   → Genetic Algorithm explores MORE DIVERSE solutions")
        
        print("\n2. DETERMINISM:")
        print(f"   Beam Search: {'Deterministic' if beam_unique_solutions == 1 else 'Non-deterministic'}")
        print(f"   Genetic Algorithm: {'Stochastic' if ga_unique_solutions > 1 else 'Deterministic'}")
        print("   → Beam Search is MORE DETERMINISTIC")
        print("   WHY: Beam Search has no random elements, always follows same expansion")
        print("   WHY: Genetic Algorithm uses random selection, crossover, and mutation")
        
        print("\n3. PERFORMANCE:")
        beam_best = max(beam_fitnesses)
        ga_best = max(ga_fitnesses)
        print(f"   Beam Search Best Fitness: {beam_best}")
        print(f"   Genetic Algorithm Best Fitness: {ga_best}")
        if beam_best > ga_best:
            print("   → Beam Search found BETTER solutions")
        elif ga_best > beam_best:
            print("   → Genetic Algorithm found BETTER solutions")
        else:
            print("   → Both methods found EQUALLY GOOD solutions")
        
        print("\n4. PREFERENCE FOR LANGUAGE GENERATION:")
        print("   For tasks requiring DIVERSITY (like creative writing, multiple options):")
        print("   → Genetic Algorithm is PREFERABLE")
        print("   WHY: Maintains population diversity, explores more possibilities")
        print("   WHY: Stochastic nature generates varied outputs")
        print()
        print("   For tasks requiring CONSISTENCY (like technical translation, exact matches):")
        print("   → Beam Search is PREFERABLE")
        print("   WHY: Deterministic, reproducible results")
        print("   WHY: Always finds the same optimal solution for given inputs")
        
        print("\n5. EXPLORATION vs EXPLOITATION:")
        print("   Beam Search: Pure EXPLOITATION (always follows best path)")
        print("   Genetic Algorithm: BALANCED approach (explores while exploiting)")
        print("   → Genetic Algorithm better at avoiding local optima")
        print("   → Beam Search faster for convex problems")

def theoretical_analysis():
    """
    Provide theoretical analysis of both algorithms
    """
    print("=" * 80)
    print("THEORETICAL ANALYSIS")
    print("=" * 80)
    
    print("\nBEAM SEARCH CHARACTERISTICS:")
    print("✓ Deterministic: Same input → same output")
    print("✓ Greedy: Always expands most promising candidates")
    print("✓ Complete: Systematically explores search space (within beam width)")
    print("✓ Memory efficient: Only stores k candidates at each step")
    print("✗ Limited diversity: Focuses on narrow set of candidates")
    print("✗ Can get stuck in local optima")
    print("✗ No backtracking: Cannot recover from poor early choices")
    
    print("\nGENETIC ALGORITHM CHARACTERISTICS:")
    print("✓ Stochastic: Incorporates randomness")
    print("✓ Population-based: Maintains multiple solutions")
    print("✓ Diverse: Explores different regions of search space")
    print("✓ Robust: Can escape local optima through mutation")
    print("✓ Emergent: Solutions evolve through generations")
    print("✗ Non-deterministic: Different runs may produce different results")
    print("✗ Parameter sensitive: Performance depends on hyperparameters")
    print("✗ Can converge prematurely without proper diversity maintenance")
    
    print("\nSEARCH SPACE ANALYSIS:")
    vocabulary = ['A', 'B', 'C', 'D']
    sequence_length = 5
    total_possible_sequences = len(vocabulary) ** sequence_length
    print(f"Vocabulary size: {len(vocabulary)}")
    print(f"Sequence length: {sequence_length}")
    print(f"Total possible sequences: {total_possible_sequences}")
    print(f"Beam Search explores: 3 candidates × 5 steps = ~15 sequences")
    print(f"Genetic Algorithm explores: 6 individuals × 10 generations = ~60 sequences")
    print("→ Both methods only sample tiny fraction of search space")
    
    print("\nFITNESS LANDSCAPE:")
    print("Maximum possible fitness: 'DDDDD' = 68×5 = 340")
    print("Minimum possible fitness: 'AAAAA' = 65×5 = 325")
    print("Fitness range: 325 - 340 (very narrow)")
    print("→ Problem has smooth fitness gradient toward 'D' characters")

if __name__ == "__main__":
    # Display student information
    print("ARTIFICIAL INTELLIGENCE LAB")
    print("ASSIGNMENT-4: Genetic Algorithm vs Beam Search Comparison")
    print("Date: 28/09/2025")
    print("Roll Number: 25s08res107")
    print("Name: Mohammad Umair")
    print("=" * 60)
    print()
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define problem parameters
    VOCABULARY = ['A', 'B', 'C', 'D']
    SEQUENCE_LENGTH = 5
    
    # Initialize generator
    generator = SequenceGenerator(VOCABULARY, SEQUENCE_LENGTH)
    
    # Run single demonstrations
    print("DEMONSTRATION RUNS:")
    print()
    
    # Beam Search demonstration
    beam_seq, beam_fit, _ = generator.beam_search(beam_width=3, verbose=True)
    
    # Genetic Algorithm demonstration  
    ga_seq, ga_fit, _ = generator.genetic_algorithm(
        population_size=6, 
        generations=10, 
        mutation_rate=0.1, 
        verbose=True
    )
    
    # Comparative analysis across multiple runs
    generator.compare_methods(num_runs=5)
    
    # Theoretical analysis
    theoretical_analysis()
    
    # Final summary
    print("\n" + "=" * 80)
    print("=" * 80)