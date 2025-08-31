# Basic HMAI Workflow Tutorial

This tutorial provides a step-by-step guide to using HMAI for materials discovery, from basic concepts to creating your first exotic material.

## Learning Objectives

By the end of this tutorial, you will:

- Understand the HMAI pipeline and its components
- Know how to define target material properties
- Generate your first quantum field using GQFT
- Compile a field into a material structure with MQB
- Optimize assembly using EAO
- Validate your results throughout the process

## Prerequisites

- Python 3.8 or higher
- Basic understanding of materials science concepts
- Familiarity with Python and machine learning concepts (helpful but not required)

## Tutorial Overview

The HMAI workflow follows this general pattern:

1. **Define Target Properties** → What do you want your material to do?
2. **Generate Quantum Field** → GQFT creates supporting physics
3. **Compile to Structure** → MQB translates to atomic arrangements  
4. **Optimize Assembly** → EAO simulates realistic formation
5. **Validate Results** → Ensure physical consistency
6. **Analyze and Export** → Understand and use your material

## Step 1: Setup and Initialization

First, let's set up the HMAI environment and initialize all components:

```python
# Import HMAI components
from hmai.core import GQFTEngine, MQBCompiler, EAOOptimizer, ValidationEngine
from hmai.utils import MaterialAnalyzer, PropertyPlanner
import numpy as np
import matplotlib.pyplot as plt

print("🔬 Setting up HMAI for materials discovery...")

# Initialize core components with reasonable defaults
gqft = GQFTEngine(
    field_dimensions=4,          # 4D spacetime
    hidden_layers=[512, 256, 128],  # Neural network architecture
    learning_rate=0.001          # Training rate
)

mqb = MQBCompiler(
    lattice_types=['cubic', 'hexagonal'],  # Allowed crystal structures
    max_atoms_per_cell=50,       # Reasonable cell size
    optimization_steps=1000      # Structure optimization
)

eao = EAOOptimizer(
    temperature=300.0,           # Room temperature (Kelvin)
    pressure=1.0,                # Standard pressure (atm)
    ensemble='nvt'               # Constant volume/temperature
)

validator = ValidationEngine(
    strict_mode=False,           # Allow some exotic physics
    physics_checks=True          # But maintain basic consistency
)

print("✅ HMAI components initialized successfully!")
```

### Understanding the Components

- **GQFT Engine**: Creates quantum fields that support your desired properties
- **MQB Compiler**: Translates quantum fields into atomic structures
- **EAO Optimizer**: Simulates how atoms assemble into bulk materials
- **Validator**: Ensures everything is physically consistent

## Step 2: Define Your Material Goals

Let's start with a moderately exotic material - a room-temperature superconductor:

```python
print("\n🎯 Defining target material properties...")

# Define what we want our material to achieve
target_properties = {
    # Superconducting properties
    'electrical_resistivity': 0.0,      # Perfect conductivity
    'critical_temperature': 350.0,      # Room temp superconductor (K)
    'critical_magnetic_field': 50.0,    # Tesla - high field tolerance
    
    # Practical properties
    'density': 8.0,                     # g/cm³ - similar to copper
    'mechanical_strength': 200.0,       # MPa - decent strength
    'thermal_stability': 400.0,         # K - stable above room temp
    
    # Basic physics
    'charge': 0.0,                      # Electrically neutral
    'magnetic_moment': 0.0,             # Non-magnetic ground state
}

print("Target material: Room-temperature superconductor")
print("Key properties:")
for prop, value in target_properties.items():
    print(f"  {prop}: {value}")
```

### Property Planning Tool

HMAI includes a property planner to help you choose realistic combinations:

```python
# Use the property planner to validate our choices
planner = PropertyPlanner()
compatibility = planner.check_compatibility(target_properties)

print(f"\n📊 Property compatibility analysis:")
print(f"  Overall feasibility: {compatibility.feasibility_score:.2f}")
print(f"  Potential conflicts: {len(compatibility.conflicts)}")

if compatibility.conflicts:
    print("  Identified conflicts:")
    for conflict in compatibility.conflicts:
        print(f"    • {conflict}")

if compatibility.suggestions:
    print("  Suggestions for improvement:")
    for suggestion in compatibility.suggestions:
        print(f"    • {suggestion}")
```

## Step 3: Generate the Quantum Field

Now let's create a quantum field that can support superconductivity:

```python
print("\n⚛️  Generating quantum field...")

try:
    # Generate field using GQFT engine
    quantum_field = gqft.generate_field(target_properties)
    
    print("✅ Quantum field generated successfully!")
    print(f"  Field dimensions: {quantum_field.dimensions}")
    print(f"  Field complexity: {len(quantum_field.field_tensor.shape)} tensor components")
    print(f"  Energy scale: {tf.reduce_mean(quantum_field.energy_density):.6f}")
    
    # Check what properties the field actually supports
    emergent_properties = quantum_field.properties
    print(f"  Emergent properties: {len(emergent_properties)} detected")
    
    # Compare target vs emergent properties
    print(f"\n📋 Property matching:")
    for prop in ['electrical_resistivity', 'critical_temperature', 'density']:
        target = target_properties.get(prop, 'N/A')
        emergent = emergent_properties.get(prop, 'N/A')
        match = "✅" if abs(target - emergent) < 0.1 * abs(target) else "⚠️"
        print(f"  {prop}: {target} → {emergent} {match}")
    
except Exception as e:
    print(f"❌ Field generation failed: {e}")
    print("💡 Try simplifying target properties or adjusting parameters")
    raise
```

### Understanding Field Generation

The GQFT engine works by:

1. **Encoding Properties**: Converting your targets into mathematical constraints
2. **Field Design**: Using neural networks to create supporting quantum field
3. **Consistency Checks**: Ensuring the field obeys fundamental physics
4. **Property Emergence**: Verifying the field produces desired behaviors

## Step 4: Validate the Field

Before proceeding, let's validate our quantum field:

```python
print("\n🔍 Validating quantum field...")

# Comprehensive field validation
field_result = validator.validate_field(quantum_field)

print(f"Field validation:")
print(f"  Valid: {'✅' if field_result.is_valid else '❌'}")
print(f"  Consistency score: {field_result.consistency_score:.3f}")
print(f"  Warnings: {len(field_result.warnings)}")

# Check key physics principles
physics_checks = field_result.physics_checks
print(f"\nPhysics consistency:")
for check, passed in physics_checks.items():
    status = "✅" if passed else "⚠️"
    print(f"  {status} {check}")

# Address any warnings
if field_result.warnings:
    print(f"\n⚠️  Validation warnings:")
    for warning in field_result.warnings[:3]:
        print(f"  • {warning}")
    print("  (Some warnings are expected for exotic materials)")

# Proceed only if field is reasonable
if not field_result.is_valid and field_result.consistency_score < 0.5:
    print("❌ Field validation failed - cannot proceed safely")
    raise ValueError("Field validation failed")
else:
    print("✅ Field validation passed - proceeding to compilation")
```

## Step 5: Compile to Material Structure

Now we translate the quantum field into a concrete atomic structure:

```python
print("\n🔧 Compiling field to material structure...")

try:
    # Compile quantum field into atomic structure
    material_structure = mqb.compile_field_to_structure(
        quantum_field, 
        target_properties
    )
    
    print("✅ Material structure compiled successfully!")
    
    # Analyze the resulting structure
    print(f"  Crystal structure: {material_structure.space_group}")
    print(f"  Number of atoms: {len(material_structure.atoms)}")
    print(f"  Unit cell volume: {material_structure.volume:.2f} Ų")
    print(f"  Calculated density: {material_structure.density:.2f} g/cm³")
    
    # Examine atomic composition
    composition = {}
    for atom in material_structure.atoms:
        composition[atom.element] = composition.get(atom.element, 0) + 1
    
    print(f"  Atomic composition:")
    total_atoms = len(material_structure.atoms)
    for element, count in composition.items():
        percentage = (count / total_atoms) * 100
        print(f"    {element}: {count} atoms ({percentage:.1f}%)")
    
    # Calculate some basic properties
    structure_props = mqb.analyze_structure_properties(material_structure)
    print(f"  Predicted properties:")
    for prop, value in structure_props.items():
        if isinstance(value, (int, float)):
            print(f"    {prop}: {value:.4f}")
            
except Exception as e:
    print(f"❌ Structure compilation failed: {e}")
    print("💡 Try allowing more atoms per cell or different lattice types")
    raise
```

### Understanding Structure Compilation

The MQB compiler works by:

1. **Field Analysis**: Understanding what the quantum field requires
2. **Lattice Search**: Finding crystal structures that can host the field
3. **Atomic Placement**: Positioning atoms to create the right environment
4. **Property Optimization**: Fine-tuning for target properties

## Step 6: Optimize Assembly

Let's simulate how this material would actually form:

```python
print("\n🌡️  Optimizing material assembly...")

try:
    # Run assembly optimization
    assembly_result = eao.optimize_assembly(
        material_structure,
        time_steps=10000,           # Simulation length
        output_frequency=1000,      # How often to record
        adaptive_timestep=True      # Auto-adjust timestep
    )
    
    print("✅ Assembly optimization completed!")
    print(f"  Convergence: {'✅' if assembly_result.convergence_achieved else '❌'}")
    print(f"  Stability score: {assembly_result.stability_score:.3f}")
    print(f"  Final temperature: {assembly_result.final_temperature:.1f} K")
    print(f"  Assembly time: {assembly_result.assembly_time:.2f} picoseconds")
    
    # Analyze energy evolution
    energy_history = assembly_result.energy_history
    print(f"  Energy evolution:")
    print(f"    Initial energy: {energy_history[0]:.6f} eV")
    print(f"    Final energy: {energy_history[-1]:.6f} eV")
    print(f"    Energy change: {energy_history[-1] - energy_history[0]:.6f} eV")
    
    # Check for defects in final structure
    defects = assembly_result.analyze_defects()
    print(f"  Structural defects: {sum(defects.values())} total")
    for defect_type, count in defects.items():
        if count > 0:
            print(f"    {defect_type}: {count}")
    
except Exception as e:
    print(f"❌ Assembly optimization failed: {e}")
    print("💡 Try increasing iteration limit or adjusting temperature")
    raise
```

### Understanding Assembly Optimization

The EAO optimizer simulates:

1. **Thermodynamic Evolution**: How the system approaches equilibrium
2. **Entropy Maximization**: Natural tendency toward stable configurations
3. **Defect Formation**: Realistic imperfections in the structure
4. **Temperature Effects**: How thermal motion affects assembly

## Step 7: Final Validation

Let's validate the complete material:

```python
print("\n🔬 Final validation of complete material...")

# Validate the assembly result
assembly_validation = validator.validate_assembly(assembly_result)
print(f"Assembly validation:")
print(f"  Valid: {'✅' if assembly_validation.is_valid else '❌'}")
print(f"  Thermodynamic consistency: {'✅' if assembly_validation.thermodynamic_consistency else '❌'}")
print(f"  Equilibrium reached: {'✅' if assembly_validation.equilibrium_reached else '❌'}")

# Complete pipeline validation
pipeline_result = validator.validate_pipeline(
    quantum_field, 
    material_structure, 
    assembly_result
)

print(f"\nPipeline validation:")
print(f"  Overall success: {'✅' if pipeline_result.is_valid else '❌'}")
print(f"  Pipeline consistency: {pipeline_result.pipeline_consistency:.3f}")

# Final material analysis
analyzer = MaterialAnalyzer()
final_analysis = analyzer.analyze_material(
    quantum_field, 
    material_structure, 
    assembly_result
)

print(f"\n📊 Final material analysis:")
print(f"  Classification: {final_analysis.classification}")
print(f"  Realizability score: {final_analysis.realizability_score:.3f}")
print(f"  Novel properties: {len(final_analysis.novel_properties)}")

if final_analysis.novel_properties:
    print(f"  Discovered properties:")
    for prop in final_analysis.novel_properties[:3]:
        print(f"    • {prop}")
```

## Step 8: Visualize Results

Let's create some visualizations to understand our material:

```python
print("\n📊 Creating visualizations...")

# Create a comprehensive figure
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
fig.suptitle('HMAI Material Discovery Results', fontsize=16)

# Plot 1: Energy evolution during assembly
axes[0, 0].plot(assembly_result.energy_history)
axes[0, 0].set_title('Energy Evolution')
axes[0, 0].set_xlabel('Time Steps')
axes[0, 0].set_ylabel('Energy (eV)')
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Temperature evolution
temp_history = getattr(assembly_result, 'temperature_history', [300] * len(assembly_result.energy_history))
axes[0, 1].plot(temp_history)
axes[0, 1].set_title('Temperature Evolution')
axes[0, 1].set_xlabel('Time Steps')
axes[0, 1].set_ylabel('Temperature (K)')
axes[0, 1].grid(True, alpha=0.3)

# Plot 3: Property comparison
target_props = ['electrical_resistivity', 'critical_temperature', 'density']
target_vals = [target_properties[prop] for prop in target_props if prop in target_properties]
final_vals = [final_analysis.properties.get(prop, 0) for prop in target_props]

if len(target_vals) == len(final_vals):
    x = np.arange(len(target_props))
    width = 0.35
    axes[0, 2].bar(x - width/2, target_vals, width, label='Target', alpha=0.8)
    axes[0, 2].bar(x + width/2, final_vals, width, label='Achieved', alpha=0.8)
    axes[0, 2].set_title('Property Matching')
    axes[0, 2].set_xticks(x)
    axes[0, 2].set_xticklabels([prop.replace('_', ' ').title() for prop in target_props], rotation=45)
    axes[0, 2].legend()

# Plot 4: Validation scores
validation_scores = [
    field_result.consistency_score,
    assembly_validation.thermodynamic_consistency if hasattr(assembly_validation, 'thermodynamic_consistency') else 0.8,
    pipeline_result.pipeline_consistency
]
validation_labels = ['Field', 'Assembly', 'Pipeline']
colors = ['green' if score > 0.8 else 'orange' if score > 0.6 else 'red' for score in validation_scores]

axes[1, 0].bar(validation_labels, validation_scores, color=colors, alpha=0.7)
axes[1, 0].set_title('Validation Scores')
axes[1, 0].set_ylabel('Score (0-1)')
axes[1, 0].set_ylim(0, 1)
axes[1, 0].grid(True, alpha=0.3)

# Plot 5: Material structure (2D projection)
if len(material_structure.atoms) > 0:
    positions = np.array([atom.position[:2] for atom in material_structure.atoms])  # 2D projection
    elements = [atom.element for atom in material_structure.atoms]
    
    # Color code by element
    element_colors = {elem: np.random.rand(3,) for elem in set(elements)}
    colors = [element_colors[elem] for elem in elements]
    
    axes[1, 1].scatter(positions[:, 0], positions[:, 1], c=colors, alpha=0.6, s=50)
    axes[1, 1].set_title('Material Structure (2D)')
    axes[1, 1].set_xlabel('X Coordinate (Å)')
    axes[1, 1].set_ylabel('Y Coordinate (Å)')
    axes[1, 1].grid(True, alpha=0.3)

# Plot 6: Field energy density
try:
    field_energies = quantum_field.energy_density.numpy().flatten()
    axes[1, 2].hist(field_energies, bins=30, alpha=0.7, color='purple')
    axes[1, 2].set_title('Field Energy Distribution')
    axes[1, 2].set_xlabel('Energy Density')
    axes[1, 2].set_ylabel('Frequency')
    axes[1, 2].grid(True, alpha=0.3)
except:
    axes[1, 2].text(0.5, 0.5, 'Field visualization\nnot available', 
                   ha='center', va='center', transform=axes[1, 2].transAxes)
    axes[1, 2].set_title('Field Visualization')

plt.tight_layout()
plt.show()

print("✅ Visualizations created successfully!")
```

## Step 9: Export and Save Results

Finally, let's export our results for further analysis:

```python
print("\n💾 Exporting results...")

try:
    # Export material structure
    mqb.export_structure(material_structure, 'xyz', 'superconductor.xyz')
    mqb.export_structure(material_structure, 'cif', 'superconductor.cif')
    print("✅ Structure files exported")
    
    # Export assembly trajectory
    assembly_result.export_trajectory('assembly_trajectory.xyz')
    print("✅ Assembly trajectory exported")
    
    # Save complete analysis
    final_analysis.save_report('material_analysis.json')
    print("✅ Analysis report saved")
    
    # Create validation report
    pipeline_result.export_report('validation_report.html')
    print("✅ Validation report created")
    
    print("\n📂 Generated files:")
    print("  • superconductor.xyz - 3D structure for visualization")
    print("  • superconductor.cif - Crystallographic information")
    print("  • assembly_trajectory.xyz - Assembly simulation")
    print("  • material_analysis.json - Complete analysis")
    print("  • validation_report.html - Validation details")
    
except Exception as e:
    print(f"⚠️  Export warning: {e}")
    print("Some files may not have been created")
```

## Summary

Congratulations! You've completed your first HMAI material discovery workflow. Here's what we accomplished:

### ✅ What We Did

1. **Set up HMAI** with all core components
2. **Defined target properties** for a room-temperature superconductor
3. **Generated a quantum field** that supports superconductivity
4. **Compiled the field** into a concrete atomic structure
5. **Optimized assembly** through thermodynamic simulation
6. **Validated results** at each step
7. **Analyzed and visualized** the final material
8. **Exported results** for further use

### 🧠 Key Concepts Learned

- **HMAI Pipeline**: The four-stage process (GQFT → MQB → EAO → Validation)
- **Property-First Design**: Starting with desired behavior, not known materials
- **Quantum Field Generation**: How AI creates supporting physics
- **Structure Compilation**: Translating physics into atomic arrangements
- **Assembly Optimization**: Simulating realistic material formation
- **Validation Importance**: Ensuring physical consistency throughout

### 🚀 Next Steps

Now that you understand the basic workflow, you can:

1. **Try different properties** - Experiment with exotic combinations
2. **Explore examples** - Check out negative mass materials, metamaterials
3. **Read the theory** - Understand the physics behind GQFT
4. **API deep dive** - Learn advanced features of each component
5. **Custom materials** - Design materials for specific applications

### 🛠️ Troubleshooting Tips

If you encounter issues:

- **Field generation fails**: Simplify target properties, check compatibility
- **Structure compilation fails**: Allow more atoms, enable defects
- **Assembly doesn't converge**: Increase iterations, adjust temperature
- **Validation warnings**: Review for physical consistency issues

### 📚 Further Reading

- [Negative Mass Example](../examples/negative-mass.md) - Advanced exotic materials
- [GQFT Theory](../theory/quantum-fields.md) - Deep dive into the physics
- [API Reference](../api/gqft.md) - Complete function documentation
- [Advanced Tutorials](advanced-optimization.md) - Complex optimization techniques

---

*Ready for more advanced materials? Try the [Metamaterials Tutorial](metamaterials.md) next!*
