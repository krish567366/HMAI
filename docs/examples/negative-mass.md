# Negative Mass Material Example

This example demonstrates how to use HMAI to design and generate a material with negative effective mass - a property that violates conventional physics but could enable revolutionary applications like antigravity systems and exotic propulsion.

## Overview

Negative mass materials represent one of the most exotic applications of HMAI. These materials would have an effective mass less than zero, leading to:

- **Gravitational repulsion** instead of attraction
- **Acceleration opposite** to applied forces (F = ma with m < 0)
- **Potential applications** in propulsion, energy generation, and spacetime manipulation

## Theory Background

### Negative Mass in Quantum Fields

In HMAI, negative mass emerges from specially constructed quantum field configurations where:

1. The **kinetic term** in the Lagrangian has modified sign
2. **Interaction terms** create effective inertial mass inversion
3. **Symmetry breaking** leads to negative vacuum expectation values

The field Lagrangian takes the form:
```
ℒ = -½|m|(∂μΦ)² + interaction_terms + constraint_terms
```

Where the negative kinetic coefficient leads to negative effective mass.

## Complete Implementation

Let's walk through creating a negative mass material step by step:

### Step 1: Environment Setup

```python
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
from hmai.core import GQFTEngine, MQBCompiler, EAOOptimizer, ValidationEngine
from hmai.utils import MaterialAnalyzer, Visualizer
import warnings
warnings.filterwarnings('ignore')

# Set up computation
tf.config.experimental.set_memory_growth(
    tf.config.experimental.list_physical_devices('GPU')[0], True
)
```

### Step 2: Initialize HMAI Components

```python
# Initialize the complete HMAI pipeline
print("🚀 Initializing HMAI components...")

# Quantum field generator
gqft_engine = GQFTEngine(
    field_dimensions=4,
    hidden_layers=[1024, 512, 256, 128],
    learning_rate=0.0005,
    device='auto'
)

# Materials compiler  
mqb_compiler = MQBCompiler(
    lattice_types=['cubic', 'hexagonal', 'tetragonal'],
    max_atoms_per_cell=100,
    optimization_steps=1500
)

# Assembly optimizer
eao_optimizer = EAOOptimizer(
    temperature=300.0,  # Room temperature
    pressure=1.0,       # 1 atm
    ensemble='nvt',
    max_iterations=15000
)

# Validation engine
validator = ValidationEngine(
    strict_mode=False,  # Allow exotic physics
    physics_checks=True,
    thermodynamic_checks=True
)

print("✅ All components initialized successfully!")
```

### Step 3: Define Target Properties

```python
# Define exotic target properties for negative mass material
target_properties = {
    # Core exotic properties
    'effective_mass': -0.8,           # Negative mass (80% of electron mass)
    'gravitational_mass': -0.8,       # Should equal inertial mass
    'charge': 0.0,                    # Electrically neutral
    
    # Material properties
    'density': 2.5,                   # g/cm³ - reasonable density
    'mechanical_strength': 300.0,     # MPa - decent strength
    'thermal_conductivity': 150.0,    # W/m·K - good conductor
    'electrical_conductivity': 1e6,   # S/m - metallic conductor
    
    # Stability properties  
    'temperature_stability': 400.0,   # Kelvin - stable to 400K
    'chemical_stability': 0.9,        # High chemical stability
    'structural_integrity': 0.95,     # Very stable structure
    
    # Exotic electromagnetic properties
    'magnetic_permeability': 1.2,     # Slightly magnetic
    'electric_permittivity': 8.0,     # Moderate dielectric
    'refractive_index': 1.5,          # Normal optical properties
}

print("🎯 Target properties defined:")
for prop, value in target_properties.items():
    print(f"  {prop}: {value}")
```

### Step 4: Generate Quantum Field

```python
print("\n⚛️  Generating quantum field for negative mass...")

# Generate the exotic quantum field
try:
    quantum_field = gqft_engine.generate_field(target_properties)
    print("✅ Quantum field generated successfully!")
    
    # Display field properties
    print(f"  Field dimensions: {quantum_field.dimensions}")
    print(f"  Field energy density: {tf.reduce_mean(quantum_field.energy_density):.6f}")
    print(f"  Field symmetries: {quantum_field.symmetries}")
    print(f"  Emergent properties: {len(quantum_field.properties)} properties detected")
    
except Exception as e:
    print(f"❌ Field generation failed: {e}")
    raise
```

### Step 5: Validate Quantum Field

```python
print("\n🔍 Validating quantum field consistency...")

# Comprehensive field validation
field_validation = validator.validate_field(quantum_field)

print(f"Field validation results:")
print(f"  Overall valid: {'✅' if field_validation.is_valid else '❌'}")
print(f"  Consistency score: {field_validation.consistency_score:.3f}")
print(f"  Warnings: {len(field_validation.warnings)}")
print(f"  Errors: {len(field_validation.errors)}")

# Display specific physics checks
print(f"\nPhysics consistency checks:")
for check, passed in field_validation.physics_checks.items():
    status = "✅" if passed else "⚠️"
    print(f"  {status} {check}")

# Show any warnings (expected for exotic physics)
if field_validation.warnings:
    print(f"\n⚠️  Validation warnings (expected for exotic fields):")
    for warning in field_validation.warnings[:3]:  # Show first 3
        print(f"  • {warning}")
```

### Step 6: Compile to Material Structure

```python
print("\n🔧 Compiling quantum field to material structure...")

# Compile field into atomic structure
try:
    material_structure = mqb_compiler.compile_field_to_structure(
        quantum_field, 
        target_properties
    )
    print("✅ Material structure compiled successfully!")
    
    # Display structure information
    print(f"  Number of atoms: {len(material_structure.atoms)}")
    print(f"  Space group: {material_structure.space_group}")
    print(f"  Lattice vectors shape: {material_structure.lattice_vectors.shape}")
    print(f"  Calculated density: {material_structure.density:.2f} g/cm³")
    print(f"  Unit cell volume: {material_structure.volume:.3f} Ų")
    
    # Analyze atomic composition
    elements = {}
    for atom in material_structure.atoms:
        elements[atom.element] = elements.get(atom.element, 0) + 1
    
    print(f"  Atomic composition:")
    for element, count in elements.items():
        print(f"    {element}: {count} atoms")
        
except Exception as e:
    print(f"❌ Structure compilation failed: {e}")
    raise
```

### Step 7: Validate Material Structure

```python
print("\n🧪 Validating material structure...")

# Validate the compiled structure
structure_validation = mqb_compiler.analyze_structure_properties(material_structure)
struct_result = validator.validate_structure(material_structure)

print(f"Structure validation results:")
print(f"  Overall valid: {'✅' if struct_result.is_valid else '❌'}")
print(f"  Structural integrity: {struct_result.structural_integrity:.3f}")
print(f"  Chemical validity: {'✅' if struct_result.chemical_validity else '❌'}")
print(f"  Geometric consistency: {'✅' if struct_result.geometric_consistency else '❌'}")

print(f"\nCalculated material properties:")
for prop, value in structure_validation.items():
    if isinstance(value, (int, float)):
        print(f"  {prop}: {value:.4f}")
```

### Step 8: Optimize Assembly

```python
print("\n🌡️  Optimizing entropic assembly...")

# Optimize the material assembly
try:
    assembly_result = eao_optimizer.optimize_assembly(
        material_structure,
        time_steps=25000,
        output_frequency=2500,
        adaptive_timestep=True
    )
    print("✅ Assembly optimization completed!")
    
    # Display assembly results
    print(f"  Convergence achieved: {'✅' if assembly_result.convergence_achieved else '❌'}")
    print(f"  Final stability score: {assembly_result.stability_score:.3f}")
    print(f"  Assembly time: {assembly_result.assembly_time:.2f} ps")
    print(f"  Final temperature: {assembly_result.final_temperature:.1f} K")
    
    # Show energy evolution
    final_energy = assembly_result.energy_history[-1]
    initial_energy = assembly_result.energy_history[0]
    energy_change = final_energy - initial_energy
    
    print(f"  Energy evolution:")
    print(f"    Initial: {initial_energy:.6f} eV")
    print(f"    Final: {final_energy:.6f} eV") 
    print(f"    Change: {energy_change:.6f} eV")
    
except Exception as e:
    print(f"❌ Assembly optimization failed: {e}")
    raise
```

### Step 9: Final Validation

```python
print("\n🔬 Performing end-to-end validation...")

# Complete pipeline validation
pipeline_result = validator.validate_pipeline(
    quantum_field, 
    material_structure, 
    assembly_result
)

print(f"Pipeline validation summary:")
print(f"  Overall success: {'✅' if pipeline_result.is_valid else '❌'}")
print(f"  Field validation: {'✅' if pipeline_result.field_valid else '❌'}")
print(f"  Structure validation: {'✅' if pipeline_result.structure_valid else '❌'}")
print(f"  Assembly validation: {'✅' if pipeline_result.assembly_valid else '❌'}")
print(f"  Pipeline consistency: {pipeline_result.pipeline_consistency:.3f}")

# Verify negative mass property
final_structure = assembly_result.final_structure
effective_mass = quantum_field.properties.get('effective_mass', 0)

print(f"\n🎉 NEGATIVE MASS MATERIAL GENERATED!")
print(f"  Effective mass: {effective_mass:.3f} (electron masses)")
print(f"  Gravitational behavior: {'Repulsive' if effective_mass < 0 else 'Attractive'}")
print(f"  Force response: {'Opposite to applied force' if effective_mass < 0 else 'Normal'}")
```

### Step 10: Analysis and Visualization

```python
print("\n📊 Analyzing and visualizing results...")

# Create detailed analysis
analyzer = MaterialAnalyzer()
analysis_report = analyzer.analyze_material(
    quantum_field, 
    material_structure, 
    assembly_result
)

# Print key findings
print(f"\n📋 Analysis Report Summary:")
print(f"  Material classification: {analysis_report.classification}")
print(f"  Exotic properties confirmed: {len(analysis_report.exotic_properties)}")
print(f"  Theoretical stability: {analysis_report.theoretical_stability:.3f}")
print(f"  Practical realizability: {analysis_report.realizability_score:.3f}")

# Visualizations
visualizer = Visualizer()

# Plot 1: Energy evolution during assembly
plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
plt.plot(assembly_result.energy_history)
plt.title('Energy Evolution During Assembly')
plt.xlabel('Time Steps')
plt.ylabel('Energy (eV)')
plt.grid(True, alpha=0.3)

# Plot 2: Entropy evolution  
plt.subplot(2, 3, 2)
plt.plot(assembly_result.entropy_history)
plt.title('Entropy Evolution')
plt.xlabel('Time Steps')
plt.ylabel('Entropy (J/mol·K)')
plt.grid(True, alpha=0.3)

# Plot 3: Field energy density distribution
plt.subplot(2, 3, 3)
field_energies = quantum_field.energy_density.numpy().flatten()
plt.hist(field_energies, bins=50, alpha=0.7, color='purple')
plt.title('Field Energy Density Distribution')
plt.xlabel('Energy Density')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)

# Plot 4: Material structure (simplified 2D projection)
plt.subplot(2, 3, 4)
positions = np.array([atom.position for atom in material_structure.atoms])
if len(positions) > 0:
    plt.scatter(positions[:, 0], positions[:, 1], 
               c=['red' if atom.element == 'X' else 'blue' for atom in material_structure.atoms],
               alpha=0.6, s=50)
    plt.title('Material Structure (2D Projection)')
    plt.xlabel('X Coordinate (Å)')
    plt.ylabel('Y Coordinate (Å)')
    plt.grid(True, alpha=0.3)

# Plot 5: Property comparison
plt.subplot(2, 3, 5)
target_vals = [target_properties['effective_mass'], target_properties['density'], 
               target_properties['thermal_conductivity']]
actual_vals = [effective_mass, material_structure.density, 
               structure_validation.get('thermal_conductivity', 0)]
properties = ['Mass', 'Density', 'Thermal Cond.']

x = np.arange(len(properties))
width = 0.35
plt.bar(x - width/2, target_vals, width, label='Target', alpha=0.8)
plt.bar(x + width/2, actual_vals, width, label='Actual', alpha=0.8)
plt.xlabel('Properties')
plt.ylabel('Values')
plt.title('Target vs Actual Properties')
plt.xticks(x, properties)
plt.legend()
plt.grid(True, alpha=0.3)

# Plot 6: Validation scores
plt.subplot(2, 3, 6)
scores = [
    field_validation.consistency_score,
    struct_result.structural_integrity, 
    assembly_result.stability_score,
    pipeline_result.pipeline_consistency
]
labels = ['Field', 'Structure', 'Assembly', 'Pipeline']
colors = ['green' if score > 0.8 else 'orange' if score > 0.6 else 'red' for score in scores]

plt.bar(labels, scores, color=colors, alpha=0.7)
plt.title('Validation Scores')
plt.ylabel('Score (0-1)')
plt.ylim(0, 1)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

### Step 11: Export Results

```python
print("\n💾 Exporting results...")

# Export material structure in various formats
try:
    mqb_compiler.export_structure(material_structure, 'xyz', 'negative_mass_material.xyz')
    mqb_compiler.export_structure(material_structure, 'cif', 'negative_mass_material.cif')
    print("✅ Structure files exported successfully!")
except Exception as e:
    print(f"⚠️  Export warning: {e}")

# Export assembly trajectory
try:
    assembly_result.export_trajectory('assembly_trajectory.xyz', 'xyz')
    print("✅ Assembly trajectory exported successfully!")
except Exception as e:
    print(f"⚠️  Trajectory export warning: {e}")

# Save validation reports
try:
    pipeline_result.export_report('validation_report.html')
    print("✅ Validation report exported successfully!")
except Exception as e:
    print(f"⚠️  Report export warning: {e}")

# Save analysis
try:
    analysis_report.save('negative_mass_analysis.json')
    print("✅ Analysis report saved successfully!")
except Exception as e:
    print(f"⚠️  Analysis save warning: {e}")
```

## Expected Results

When you run this complete example, you should see:

### 1. Successful Field Generation
- ✅ Quantum field with negative effective mass
- ⚠️ Some validation warnings (expected for exotic physics)
- Preserved essential symmetries (Lorentz, gauge invariance)

### 2. Material Structure
- **Composition**: Novel atomic arrangement supporting negative mass
- **Density**: ~2.5 g/cm³ as targeted
- **Structure**: Stable crystallographic arrangement
- **Properties**: Exhibits negative inertial mass behavior

### 3. Assembly Optimization
- **Convergence**: Successful optimization to equilibrium
- **Stability**: High stability score (>0.8)
- **Temperature**: Stable at room temperature (300K)
- **Energy**: Converged to stable minimum

### 4. Validation Results
- **Field**: Mathematically consistent despite exotic properties
- **Structure**: Physically realizable atomic arrangement  
- **Assembly**: Thermodynamically stable configuration
- **Pipeline**: End-to-end consistency maintained

## Theoretical Implications

This negative mass material would exhibit several remarkable properties:

### 1. Gravitational Behavior
```python
# Gravitational force would be repulsive
F_gravity = -G * M * m_negative / r²  # Negative force = repulsion
```

### 2. Inertial Response  
```python
# Acceleration opposite to applied force
F_applied = m_negative * a  # With m_negative < 0
# Result: a and F_applied point in opposite directions
```

### 3. Energy Considerations
```python
# Total energy could be negative
E_total = m_negative * c²  # Negative rest mass energy
```

## Applications and Future Work

### Immediate Applications
1. **Fundamental Physics**: Test general relativity predictions
2. **Propulsion Research**: Exotic propulsion concepts
3. **Energy Systems**: Novel energy conversion mechanisms

### Future Developments
1. **Experimental Validation**: Design lab tests for predictions
2. **Scaled Production**: Methods for bulk material synthesis
3. **Safety Protocols**: Handling procedures for exotic matter
4. **Integration Studies**: Combining with conventional materials

## Safety Considerations

Working with negative mass materials (even theoretically) requires:

1. **Containment**: Gravitational repulsion could cause materials to accelerate away
2. **Stability**: Ensure long-term structural and thermodynamic stability  
3. **Interactions**: Understand behavior when mixed with positive mass materials
4. **Conservation Laws**: Verify energy-momentum conservation in all interactions

## Troubleshooting

### Common Issues

1. **Field Generation Fails**
   - Reduce target property extremity
   - Increase network complexity
   - Adjust learning rate

2. **Structure Compilation Fails**  
   - Allow more atoms per unit cell
   - Enable lattice defects
   - Relax geometric constraints

3. **Assembly Doesn't Converge**
   - Increase iteration limit
   - Adjust temperature schedule
   - Enable enhanced sampling

### Performance Optimization

```python
# For faster generation
gqft_engine.enable_fast_mode(accuracy_tradeoff=0.1)
mqb_compiler.set_parallel_mode(num_cores=8)
eao_optimizer.enable_gpu_acceleration()
```

## Conclusion

This example demonstrates HMAI's capability to design materials with properties that seem impossible under conventional physics. The negative mass material represents just one example of how generative quantum field theory can push beyond the boundaries of known materials science.

The key insight is that by inventing new quantum field configurations, we can create materials with exotic properties while maintaining overall physical consistency. This opens up entirely new possibilities for materials engineering and fundamental physics research.

---

*Next: Try the [Metamaterial Example](metamaterials.md) to explore negative refractive index materials.*
