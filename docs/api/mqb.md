# MQB Compiler API Reference

The Materials-to-Quantum Bridge (MQB) Compiler translates quantum field configurations into atomic and molecular lattice structures, enabling the physical realization of theoretical hyper-materials.

## Overview

The MQB Compiler serves as the critical bridge between abstract quantum field theory and concrete material structures. It analyzes quantum field properties and generates corresponding atomic arrangements that can manifest the desired field behavior in physical matter.

## Classes

### `MQBCompiler`

The main class for quantum field to materials compilation.

```python
from hmai.core import MQBCompiler

# Initialize the compiler
compiler = MQBCompiler(
    lattice_types=['cubic', 'hexagonal', 'tetragonal'],
    max_atoms_per_cell=100,
    optimization_steps=1000
)
```

#### Constructor Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `lattice_types` | List[str] | All available | Allowed lattice structures |
| `max_atoms_per_cell` | int | 50 | Maximum atoms per unit cell |
| `optimization_steps` | int | 500 | Steps for structure optimization |
| `tolerance` | float | 1e-6 | Convergence tolerance |
| `enable_defects` | bool | True | Allow lattice defects and vacancies |

#### Methods

##### `compile_field_to_structure(field: QuantumField, target_properties: Dict) -> MaterialStructure`

Compiles a quantum field into a material structure with specified properties.

**Parameters:**

- `field`: Input quantum field from GQFT Engine
- `target_properties`: Desired material properties to optimize for

**Returns:**

- `MaterialStructure`: Compiled atomic/molecular structure

**Example:**
```python
from hmai.core import GQFTEngine, MQBCompiler

# Generate quantum field
engine = GQFTEngine()
field = engine.generate_field({'mass': -1.0, 'charge': 0.0})

# Compile to material structure
compiler = MQBCompiler()
structure = compiler.compile_field_to_structure(
    field, 
    {'density': 2.5, 'stability': 0.9}
)
```

##### `optimize_structure(structure: MaterialStructure, iterations: int = 100) -> MaterialStructure`

Optimizes a material structure for energy minimization and property matching.

**Parameters:**

- `structure`: Material structure to optimize
- `iterations`: Number of optimization iterations

**Returns:**

- Optimized material structure

##### `analyze_structure_properties(structure: MaterialStructure) -> Dict[str, float]`

Analyzes the emergent properties of a compiled material structure.

**Parameters:**

- `structure`: Material structure to analyze

**Returns:**

- Dictionary of calculated material properties

##### `export_structure(structure: MaterialStructure, format: str, filepath: str) -> None`

Exports the material structure to various file formats.

**Parameters:**

- `structure`: Material structure to export
- `format`: Export format ('xyz', 'pdb', 'cif', 'vasp', 'lammps')
- `filepath`: Output file path

### `MaterialStructure`

Represents a compiled material structure with atomic positions and properties.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `atoms` | List[Atom] | List of atoms in the structure |
| `lattice_vectors` | np.ndarray | Unit cell lattice vectors |
| `space_group` | str | Crystallographic space group |
| `density` | float | Material density (g/cm³) |
| `volume` | float | Unit cell volume |
| `energy` | float | Total energy of the structure |
| `properties` | Dict[str, float] | Calculated material properties |

#### Methods

##### `get_coordination_numbers() -> Dict[str, float]`

Returns coordination numbers for each atomic species.

##### `calculate_bond_lengths() -> Dict[str, List[float]]`

Calculates all bond lengths in the structure.

##### `get_symmetry_operations() -> List[SymmetryOp]`

Returns all symmetry operations of the structure.

##### `visualize(backend: str = 'matplotlib') -> None`

Visualizes the material structure.

### `Atom`

Represents an individual atom in the material structure.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `element` | str | Chemical element symbol |
| `position` | np.ndarray | 3D coordinates |
| `charge` | float | Partial charge |
| `magnetic_moment` | float | Magnetic moment |
| `occupancy` | float | Site occupancy (0-1) |

## Usage Examples

### Basic Field Compilation

```python
from hmai.core import GQFTEngine, MQBCompiler

# Generate exotic quantum field
engine = GQFTEngine()
field = engine.generate_field({
    'effective_mass': -0.8,
    'magnetic_permeability': -1.5,
    'thermal_conductivity': 500.0
})

# Compile to material structure
compiler = MQBCompiler()
structure = compiler.compile_field_to_structure(field, {
    'density': 3.0,
    'mechanical_strength': 0.8,
    'temperature_stability': 800.0  # Kelvin
})

print(f"Generated structure with {len(structure.atoms)} atoms")
print(f"Space group: {structure.space_group}")
print(f"Density: {structure.density:.2f} g/cm³")
```

### Structure Optimization

```python
# Optimize the compiled structure
optimized_structure = compiler.optimize_structure(structure, iterations=200)

# Analyze properties
properties = compiler.analyze_structure_properties(optimized_structure)
print("Material Properties:")
for prop, value in properties.items():
    print(f"  {prop}: {value:.4f}")

# Export to various formats
compiler.export_structure(optimized_structure, 'xyz', 'negative_mass_material.xyz')
compiler.export_structure(optimized_structure, 'cif', 'negative_mass_material.cif')
```

### Advanced Compilation with Constraints

```python
# Set up compiler with specific constraints
compiler = MQBCompiler(
    lattice_types=['cubic', 'tetragonal'],
    max_atoms_per_cell=200,
    enable_defects=True
)

# Define complex target properties
target_props = {
    'bulk_modulus': 100.0,  # GPa
    'shear_modulus': 50.0,  # GPa
    'thermal_expansion': -1e-5,  # Negative expansion
    'electrical_conductivity': 1e6,  # S/m
    'optical_index': -1.2  # Negative refraction
}

# Compile with multiple optimization passes
structure = compiler.compile_field_to_structure(field, target_props)

# Multi-stage optimization
for stage in range(3):
    structure = compiler.optimize_structure(structure, iterations=100)
    props = compiler.analyze_structure_properties(structure)
    print(f"Stage {stage + 1} properties: {props}")
```

### Structure Analysis and Visualization

```python
# Detailed structure analysis
coordination = structure.get_coordination_numbers()
bond_lengths = structure.calculate_bond_lengths()
symmetries = structure.get_symmetry_operations()

print(f"Coordination numbers: {coordination}")
print(f"Average bond lengths: {bond_lengths}")
print(f"Number of symmetry operations: {len(symmetries)}")

# Visualize structure
structure.visualize(backend='plotly')  # Interactive 3D visualization
```

## Compilation Algorithms

The MQB Compiler uses several sophisticated algorithms:

### 1. Field-to-Lattice Mapping

```python
# Configure field mapping algorithm
compiler.configure_mapping(
    algorithm='variational',
    basis_functions=['gaussian', 'slater'],
    convergence_threshold=1e-8
)
```

### 2. Structural Search

```python
# Set up structural search parameters
compiler.configure_search(
    method='genetic_algorithm',
    population_size=100,
    mutation_rate=0.1,
    crossover_rate=0.7,
    elite_fraction=0.2
)
```

### 3. Energy Minimization

```python
# Configure energy minimization
compiler.configure_minimization(
    method='conjugate_gradient',
    force_tolerance=0.01,  # eV/Å
    stress_tolerance=0.1,  # GPa
    max_steps=1000
)
```

## Performance Optimization

### Parallel Compilation

```python
# Enable parallel processing
compiler.set_parallel_mode(True, num_cores=8)

# Batch compile multiple fields
fields = [field1, field2, field3]
structures = compiler.compile_field_batch(fields, target_props)
```

### Memory Management

```python
# Configure memory usage
compiler.set_memory_limit('8GB')
compiler.enable_memory_mapping(True)
```

### Caching

```python
# Enable structure caching
compiler.enable_caching(cache_dir='./cache', max_size='1GB')
```

## Error Handling

```python
from hmai.exceptions import (
    CompilationError,
    StructureInvalidError,
    OptimizationFailedError
)

try:
    structure = compiler.compile_field_to_structure(field, target_props)
except CompilationError as e:
    print(f"Compilation failed: {e}")
except StructureInvalidError as e:
    print(f"Invalid structure generated: {e}")
except OptimizationFailedError as e:
    print(f"Structure optimization failed: {e}")
```

## Integration with Other Components

### With GQFT Engine

```python
# Seamless integration pipeline
from hmai.pipeline import HMAIPipeline

pipeline = HMAIPipeline()
result = pipeline.generate_material({
    'target_properties': {'mass': -1.0},
    'structure_constraints': {'max_atoms': 100},
    'optimization_level': 'high'
})
```

### With EAO Optimizer

```python
# Pass structure to entropic assembly optimization
from hmai.core import EAOOptimizer

eao = EAOOptimizer()
assembly_result = eao.optimize_assembly(structure, temperature=300.0)
```

## Configuration Files

The MQB Compiler can be configured via YAML files:

```yaml
# mqb_config.yaml
compiler:
  lattice_types: [cubic, hexagonal, tetragonal]
  max_atoms_per_cell: 150
  optimization_steps: 800
  tolerance: 1e-7
  
mapping:
  algorithm: variational
  basis_functions: [gaussian, slater, hybrid]
  
search:
  method: genetic_algorithm
  population_size: 200
  generations: 100
  
minimization:
  method: bfgs
  force_tolerance: 0.005
  max_steps: 2000
```

```python
# Load configuration
compiler = MQBCompiler.from_config('mqb_config.yaml')
```

## See Also

- [GQFT Engine API](gqft.md) - For quantum field generation
- [EAO Optimizer API](eao.md) - For entropic assembly optimization
- [Validation API](validation.md) - For structure validation
- [Examples](../examples/structure-compilation.md) - Compilation examples
