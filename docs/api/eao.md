# EAO Optimizer API Reference

The Entropic Assembly Optimizer (EAO) simulates and optimizes how novel atoms and molecules self-assemble into bulk materials using entropic stability principles.

## Overview

The EAO Optimizer applies thermodynamic principles and entropic forces to predict how individual atoms and molecules will spontaneously organize into larger material structures. It considers temperature, pressure, chemical potentials, and entropy maximization to determine stable bulk configurations.

## Classes

### `EAOOptimizer`

The main class for entropic assembly optimization.

```python
from hmai.core import EAOOptimizer

# Initialize the optimizer
optimizer = EAOOptimizer(
    temperature=300.0,  # Kelvin
    pressure=1.0,       # atm
    ensemble='nvt',     # Thermodynamic ensemble
    max_iterations=10000
)
```

#### Constructor Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `temperature` | float | 300.0 | Temperature in Kelvin |
| `pressure` | float | 1.0 | Pressure in atmospheres |
| `ensemble` | str | 'nvt' | Thermodynamic ensemble ('nvt', 'npt', 'nve') |
| `max_iterations` | int | 5000 | Maximum optimization iterations |
| `entropy_weight` | float | 1.0 | Weight for entropic contributions |
| `energy_weight` | float | 1.0 | Weight for energetic contributions |

#### Methods

##### `optimize_assembly(structure: MaterialStructure, **kwargs) -> AssemblyResult`

Optimizes the assembly of a material structure using entropic principles.

**Parameters:**

- `structure`: Input material structure from MQB Compiler
- `kwargs`: Additional optimization parameters

**Returns:**

- `AssemblyResult`: Optimized assembly configuration

**Example:**
```python
from hmai.core import MQBCompiler, EAOOptimizer

# Get structure from MQB Compiler
structure = compiler.compile_field_to_structure(field, target_props)

# Optimize assembly
optimizer = EAOOptimizer(temperature=400.0)
result = optimizer.optimize_assembly(
    structure,
    time_steps=50000,
    output_frequency=1000
)
```

##### `calculate_entropy(configuration: MaterialConfiguration) -> float`

Calculates the configurational entropy of a material assembly.

**Parameters:**

- `configuration`: Material configuration to analyze

**Returns:**

- Entropy value in J/(mol·K)

##### `simulate_phase_transitions(structure: MaterialStructure, temp_range: Tuple[float, float]) -> PhaseTransitionResult`

Simulates phase transitions across a temperature range.

**Parameters:**

- `structure`: Material structure to analyze
- `temp_range`: Temperature range (min, max) in Kelvin

**Returns:**

- `PhaseTransitionResult`: Phase transition analysis

##### `predict_stability(structure: MaterialStructure, conditions: Dict) -> StabilityResult`

Predicts the thermodynamic stability under given conditions.

**Parameters:**

- `structure`: Material structure to analyze
- `conditions`: Environmental conditions (temperature, pressure, etc.)

**Returns:**

- `StabilityResult`: Stability analysis results

### `AssemblyResult`

Contains the results of entropic assembly optimization.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `final_structure` | MaterialConfiguration | Final optimized structure |
| `energy_history` | List[float] | Energy evolution during optimization |
| `entropy_history` | List[float] | Entropy evolution during optimization |
| `convergence_achieved` | bool | Whether optimization converged |
| `final_temperature` | float | Final equilibrium temperature |
| `assembly_time` | float | Time to reach equilibrium |
| `stability_score` | float | Overall stability score (0-1) |

#### Methods

##### `plot_evolution(property: str = 'energy') -> None`

Plots the evolution of a property during optimization.

##### `export_trajectory(filepath: str, format: str = 'xyz') -> None`

Exports the optimization trajectory to a file.

##### `analyze_defects() -> Dict[str, int]`

Analyzes defects in the final structure.

### `MaterialConfiguration`

Represents a specific configuration of atoms in the material.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `positions` | np.ndarray | Atomic positions |
| `velocities` | np.ndarray | Atomic velocities |
| `forces` | np.ndarray | Forces on atoms |
| `potential_energy` | float | Total potential energy |
| `kinetic_energy` | float | Total kinetic energy |
| `temperature` | float | Instantaneous temperature |
| `pressure` | float | Instantaneous pressure |

## Usage Examples

### Basic Assembly Optimization

```python
from hmai.core import GQFTEngine, MQBCompiler, EAOOptimizer

# Complete pipeline example
engine = GQFTEngine()
compiler = MQBCompiler()
optimizer = EAOOptimizer()

# Generate field and compile structure
field = engine.generate_field({'mass': -0.5, 'charge': 0.0})
structure = compiler.compile_field_to_structure(field, {'density': 2.0})

# Optimize assembly
result = optimizer.optimize_assembly(
    structure,
    time_steps=20000,
    temperature_schedule='linear',
    final_temperature=300.0
)

print(f"Optimization converged: {result.convergence_achieved}")
print(f"Final stability score: {result.stability_score:.3f}")
print(f"Assembly time: {result.assembly_time:.2f} ps")
```

### Multi-Temperature Analysis

```python
# Analyze behavior across temperature range
temps = [100, 200, 300, 400, 500, 600]  # Kelvin
results = []

for temp in temps:
    optimizer = EAOOptimizer(temperature=temp)
    result = optimizer.optimize_assembly(structure)
    results.append(result)

# Plot temperature dependence
import matplotlib.pyplot as plt

energies = [r.final_structure.potential_energy for r in results]
entropies = [optimizer.calculate_entropy(r.final_structure) for r in results]

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(temps, energies, 'bo-')
plt.xlabel('Temperature (K)')
plt.ylabel('Energy (eV)')

plt.subplot(1, 2, 2)
plt.plot(temps, entropies, 'ro-')
plt.xlabel('Temperature (K)')
plt.ylabel('Entropy (J/mol·K)')
plt.tight_layout()
plt.show()
```

### Phase Transition Analysis

```python
# Simulate phase transitions
transition_result = optimizer.simulate_phase_transitions(
    structure, 
    temp_range=(50, 1000),  # Kelvin
    pressure=1.0  # atm
)

print(f"Phase transitions found: {len(transition_result.transitions)}")
for i, transition in enumerate(transition_result.transitions):
    print(f"Transition {i+1}: {transition.temp:.1f}K, "
          f"Type: {transition.type}, "
          f"Enthalpy change: {transition.delta_h:.2f} kJ/mol")

# Plot phase diagram
transition_result.plot_phase_diagram()
```

### Advanced Assembly with Constraints

```python
# Set up complex optimization with constraints
optimizer = EAOOptimizer(
    temperature=350.0,
    pressure=1.0,
    ensemble='npt',
    entropy_weight=1.5,  # Emphasize entropy
    energy_weight=0.8
)

# Define assembly constraints
constraints = {
    'max_density': 5.0,  # g/cm³
    'min_coordination': 4,
    'preserve_symmetries': ['inversion', 'rotation'],
    'target_volume': 1000.0,  # Ų
    'allow_defects': True,
    'defect_concentration': 0.05  # 5% defects
}

result = optimizer.optimize_assembly(
    structure,
    constraints=constraints,
    adaptive_timestep=True,
    equilibration_steps=10000,
    production_steps=50000
)

# Analyze final configuration
defects = result.analyze_defects()
print(f"Defect analysis: {defects}")
```

## Advanced Features

### Custom Force Fields

```python
# Define custom force field for exotic materials
force_field = {
    'pair_potential': 'lennard_jones_modified',
    'three_body': 'stillinger_weber',
    'magnetic': 'heisenberg',
    'parameters': {
        'epsilon': 0.1,  # eV
        'sigma': 2.5,    # Å
        'cutoff': 10.0   # Å
    }
}

optimizer.set_force_field(force_field)
```

### Enhanced Sampling Methods

```python
# Enable enhanced sampling for complex energy landscapes
optimizer.enable_enhanced_sampling(
    method='metadynamics',
    collective_variables=['coordination', 'density'],
    bias_factor=10,
    gaussian_height=0.1,  # eV
    gaussian_width=0.1
)
```

### Machine Learning Acceleration

```python
# Use ML-accelerated force evaluation
optimizer.enable_ml_acceleration(
    model_type='neural_network',
    training_data='dft_calculations.h5',
    uncertainty_threshold=0.01
)
```

## Analysis Tools

### Structural Analysis

```python
# Comprehensive structural analysis
analysis = optimizer.analyze_structure(result.final_structure)

print(f"Radial distribution function: {analysis.rdf}")
print(f"Bond angle distribution: {analysis.bond_angles}")
print(f"Coordination environment: {analysis.coordination}")
print(f"Elastic constants: {analysis.elastic_constants}")
```

### Thermodynamic Properties

```python
# Calculate thermodynamic properties
thermo = optimizer.calculate_thermodynamics(result)

print(f"Heat capacity: {thermo.heat_capacity:.3f} J/(mol·K)")
print(f"Thermal expansion: {thermo.thermal_expansion:.2e} K⁻¹")
print(f"Bulk modulus: {thermo.bulk_modulus:.1f} GPa")
print(f"Compressibility: {thermo.compressibility:.2e} Pa⁻¹")
```

### Dynamic Properties

```python
# Analyze dynamic behavior
dynamics = optimizer.analyze_dynamics(result)

print(f"Diffusion constants: {dynamics.diffusion_constants}")
print(f"Vibrational frequencies: {dynamics.phonon_frequencies}")
print(f"Mean square displacement: {dynamics.msd}")
```

## Performance Optimization

### Parallel Processing

```python
# Enable parallel processing
optimizer.set_parallel_mode(
    enabled=True,
    num_threads=8,
    domain_decomposition=True
)
```

### GPU Acceleration

```python
# Use GPU acceleration for large systems
optimizer.set_gpu_acceleration(
    device='cuda:0',
    precision='mixed',  # Mixed precision for speed
    memory_pool=True
)
```

### Adaptive Algorithms

```python
# Enable adaptive timestep and neighbor list updates
optimizer.configure_adaptive_methods(
    timestep_adaptation=True,
    neighbor_update_frequency='adaptive',
    load_balancing=True
)
```

## Integration Examples

### Full HMAI Pipeline

```python
from hmai.pipeline import HMAIPipeline
from hmai.analysis import MaterialAnalyzer

# Complete materials design pipeline
pipeline = HMAIPipeline()

# Design material with specific properties
material = pipeline.design_material(
    target_properties={
        'effective_mass': -1.0,
        'thermal_conductivity': 1000.0,
        'mechanical_strength': 500.0  # MPa
    },
    optimization_level='high',
    temperature_range=(200, 400),  # Kelvin
    pressure=1.0  # atm
)

# Analyze final material
analyzer = MaterialAnalyzer()
report = analyzer.generate_report(material)
print(report)
```

### Export and Visualization

```python
# Export results for external analysis
result.export_trajectory('assembly_trajectory.xyz')
result.export_thermodynamics('thermodynamics.csv')

# Create visualizations
result.plot_evolution('energy')
result.plot_evolution('entropy')
result.plot_phase_space()

# 3D visualization of final structure
from hmai.visualization import Structure3D
viz = Structure3D(result.final_structure)
viz.show(style='ball_and_stick', color_by='element')
```

## Error Handling

```python
from hmai.exceptions import (
    OptimizationError,
    ConvergenceError,
    ThermodynamicError
)

try:
    result = optimizer.optimize_assembly(structure)
except OptimizationError as e:
    print(f"Optimization failed: {e}")
except ConvergenceError as e:
    print(f"Failed to converge: {e}")
except ThermodynamicError as e:
    print(f"Thermodynamic inconsistency: {e}")
```

## Configuration

```yaml
# eao_config.yaml
optimizer:
  temperature: 300.0
  pressure: 1.0
  ensemble: npt
  max_iterations: 20000
  
simulation:
  timestep: 1.0  # fs
  equilibration_steps: 5000
  production_steps: 50000
  
sampling:
  method: molecular_dynamics
  thermostat: nose_hoover
  barostat: parrinello_rahman
  
output:
  trajectory_frequency: 1000
  thermodynamics_frequency: 100
```

```python
optimizer = EAOOptimizer.from_config('eao_config.yaml')
```

## See Also

- [GQFT Engine API](gqft.md) - For quantum field generation
- [MQB Compiler API](mqb.md) - For field-to-structure compilation  
- [Validation API](validation.md) - For assembly validation
- [Examples](../examples/assembly-optimization.md) - Assembly examples
