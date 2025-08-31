# Quick Start Guide

Get up and running with HMAI in 15 minutes! This guide will walk you through creating your first hyper-material with exotic properties.

## Prerequisites

- HMAI framework installed ([Installation Guide](installation.md))
- Python 3.8+ environment
- Basic understanding of materials science concepts

## Your First Hyper-Material

Let's create a material with **negative mass** and **room temperature magnetism** - properties impossible with conventional matter!

### Step 1: Import HMAI

```python
from hmai.core import (
    GenerativeQuantumFieldEngine,
    MaterialsQuantumBridge, 
    EntropicAssemblyOptimizer,
    HyperPropertiesValidator,
    HyperProperty,
    EnvironmentalParameters
)
import numpy as np
```

### Step 2: Define Target Properties

```python
# Define the impossible properties we want
target_properties = [
    HyperProperty(
        name="negative_mass",
        target_value=-0.5,  # Half the mass of an electron, but negative
        tolerance=0.1,
        units="electron_masses",
        description="Stable negative effective mass"
    ),
    
    HyperProperty(
        name="room_temperature_magnetism",
        target_value=3.2,
        tolerance=0.5,
        units="Bohr_magneton",
        description="Magnetic moment stable at 300K"
    ),
    
    HyperProperty(
        name="high_binding_energy",
        target_value=5.0,
        tolerance=1.0, 
        units="eV_per_atom",
        description="Strong binding for stability"
    )
]

print(f"Targeting {len(target_properties)} exotic properties...")
```

### Step 3: Generate Quantum Field

```python
# Initialize the Generative QFT Engine
gqft_engine = GenerativeQuantumFieldEngine()

print("🔬 Generating novel quantum field theory...")

# Generate field configuration for our target properties
field_config = gqft_engine.generate_hyper_material_field(target_properties)

print(f"✅ Generated field with {len(field_config['lagrangian_coefficients'])} parameters")
print(f"🎯 Confidence Score: {field_config['confidence_score']:.3f}")
print(f"✔️  Validation: {'PASSED' if field_config['validation_passed'] else 'FAILED'}")
```

### Step 4: Compile to Material Structure

```python
# Initialize the Materials-Quantum Bridge
mqb_compiler = MaterialsQuantumBridge()

print("🌉 Translating quantum field to atomic structure...")

# Compile field into material structure
material_structure = mqb_compiler.compile_field_to_material(field_config)

print(f"⚛️  Generated material with {len(material_structure.atoms)} atoms")
print(f"🏗️  Crystal system: {material_structure.lattice.lattice_type.value}")
print(f"📏 Unit cell: {material_structure.lattice.a:.2f} × {material_structure.lattice.b:.2f} × {material_structure.lattice.c:.2f} Å")
print(f"🏋️  Density: {material_structure.density:.3f} g/cm³")
```

Let's examine the generated structure:

```python
# Print atomic composition
element_counts = {}
for atom in material_structure.atoms:
    elem = atom.element_symbol
    element_counts[elem] = element_counts.get(elem, 0) + 1

print("\n📊 Atomic Composition:")
for element, count in element_counts.items():
    print(f"   {element}: {count} atoms")

# Check for exotic elements
exotic_elements = [atom for atom in material_structure.atoms if atom.exotic_properties]
print(f"\n🦄 Exotic atoms found: {len(exotic_elements)}")

for i, atom in enumerate(exotic_elements[:3]):  # Show first 3
    print(f"   Atom {i+1} ({atom.element_symbol}):")
    for prop, value in atom.exotic_properties.items():
        print(f"     • {prop}: {value}")
```

### Step 5: Optimize Assembly

```python
# Initialize the Entropic Assembly Optimizer
eao_optimizer = EntropicAssemblyOptimizer()

# Define synthesis environment
environment = EnvironmentalParameters(
    temperature=300.0,  # Room temperature
    pressure=1.0,       # Atmospheric pressure
    magnetic_field=(0.0, 0.0, 1.0)  # 1 Tesla vertical field
)

print("⚗️  Optimizing assembly pathway...")

# Find optimal assembly pathway
assembly_pathway = eao_optimizer.optimize_assembly(
    material_structure,
    environment,
    n_initial_configs=5,  # Start with 5 different configurations
    n_mc_steps=5000      # 5000 Monte Carlo steps (reduced for demo)
)

print(f"🛤️  Assembly pathway with {len(assembly_pathway.states)} states")
print(f"🎲 Formation probability: {assembly_pathway.formation_probability:.2%}")
print(f"⚡ Kinetic accessibility: {assembly_pathway.kinetic_accessibility:.3f}")
print(f"🔒 Overall stability: {assembly_pathway.overall_stability:.3f} eV")
```

### Step 6: Predict Bulk Properties

```python
# Predict how the material will behave in bulk
bulk_properties = eao_optimizer.predict_bulk_properties(assembly_pathway, environment)

print("\n🔮 Predicted Bulk Properties:")
print(f"   • Bulk modulus: {bulk_properties['bulk_modulus']:.1f} GPa")
print(f"   • Melting point: {bulk_properties['melting_point']:.0f} K")
print(f"   • Electrical resistivity: {bulk_properties['electrical_resistivity']:.2e} Ω⋅m")
print(f"   • Formation energy: {bulk_properties['formation_energy_per_atom']:.3f} eV/atom")
```

### Step 7: Generate Synthesis Protocol

```python
# Optimize synthesis conditions
optimal_conditions = eao_optimizer.optimize_synthesis_conditions(
    assembly_pathway,
    target_properties={'formation_probability': 0.8, 'kinetic_accessibility': 0.5},
    condition_ranges={'temperature': (250, 400), 'pressure': (0.5, 5.0)}
)

# Generate detailed synthesis protocol
protocol = eao_optimizer.generate_synthesis_protocol(
    assembly_pathway, 
    optimal_conditions
)

print("\n📋 Synthesis Protocol Generated:")
print(f"   Title: {protocol['title']}")
print(f"   Temperature: {protocol['conditions']['temperature']}")
print(f"   Pressure: {protocol['conditions']['pressure']}")
print(f"   Expected yield: {protocol['expected_yield']}")
print(f"   Timeline: {protocol['timeline']}")

print(f"\n📝 Synthesis steps:")
for step in protocol['steps']:
    print(f"   {step['step_number']}. {step['description']} (Energy: {step['energy']})")
```

### Step 8: Validate Everything

```python
# Comprehensive validation
validator = HyperPropertiesValidator()
validation_report = validator.validate_complete_system(
    field_config,
    material_structure,
    assembly_pathway
)

# Print validation summary
print("\n🔍 Validation Results:")
print(f"   Overall Status: {validation_report.overall_status.value.upper()}")
print(f"   Confidence: {validation_report.confidence_score:.1%}")
print(f"   Physical Consistency: {validation_report.physical_consistency:.1%}")

# Show test results
print(f"\n📊 Individual Tests:")
for test_name, result in validation_report.individual_tests.items():
    status_symbol = {"pass": "✅", "warning": "⚠️", "fail": "❌"}.get(result.value, "❓")
    print(f"   {status_symbol} {test_name}: {result.value}")

if validation_report.recommendations:
    print(f"\n💡 Recommendations:")
    for rec in validation_report.recommendations[:3]:  # Show top 3
        print(f"   • {rec}")
```

## Understanding the Results

### What We Just Created

Congratulations! You've just designed a **theoretically impossible material** using HMAI:

1. **Quantum Field**: Generated novel physics rules that can sustain negative mass
2. **Atomic Structure**: Translated those rules into a real atomic lattice
3. **Assembly Pathway**: Found how these atoms can actually come together
4. **Synthesis Protocol**: Created a recipe to make this material in the lab

### Key Insights

The material we created has several remarkable features:

- **Negative Effective Mass**: Some atoms have negative gravitational mass
- **Room Temperature Magnetism**: Stable magnetic moments at 300K
- **Exotic Bonding**: Novel interactions not found in nature
- **Thermodynamic Stability**: Despite exotic properties, it's stable

## Export and Visualization

### Save Your Material

```python
# Export structure to standard formats
cif_structure = mqb_compiler.export_structure(material_structure, format='cif')
json_structure = mqb_compiler.export_structure(material_structure, format='json')

# Save to files
with open('negative_mass_material.cif', 'w') as f:
    f.write(cif_structure)

with open('material_data.json', 'w') as f:
    f.write(json_structure)

print("💾 Material exported to files!")
```

### Visualization

```python
import matplotlib.pyplot as plt

# Plot assembly energy vs time
energies = [state.energy for state in assembly_pathway.states]
plt.figure(figsize=(10, 6))
plt.plot(energies)
plt.title('Assembly Energy Evolution')
plt.xlabel('Assembly Step')
plt.ylabel('Energy (eV)')
plt.grid(True)
plt.savefig('assembly_energy.png', dpi=300)
plt.show()

print("📊 Assembly plot saved!")
```

## What's Next?

Now that you've created your first hyper-material, explore more advanced features:

### Try Different Properties

```python
# Experiment with other impossible properties
exotic_properties = [
    HyperProperty("light_bending", -2.1, 0.2, "refractive_index", "Negative refraction"),
    HyperProperty("quantum_coherence", 0.95, 0.05, "coherence", "Room temp coherence"),
    HyperProperty("zero_resistance", 0.0, 1e-10, "ohm_meters", "Perfect conductor")
]

# Generate new materials with these properties
new_field = gqft_engine.generate_hyper_material_field(exotic_properties)
```

### Advanced Features

- **Multi-scale Optimization**: Optimize from atomic to bulk scale
- **Synthesis Planning**: Generate step-by-step lab protocols
- **Property Tuning**: Fine-tune materials for specific applications
- **Experimental Validation**: Compare with real synthesis attempts

### Learning Resources

- [Basic Examples](examples.md) - More simple examples
- [Tutorials](../tutorials/) - Detailed walkthroughs
- [Theory Guide](../theory/foundation.md) - Understand the science
- [API Reference](../api/) - Complete technical documentation

## Common Issues

### Low Formation Probability

If your material has very low formation probability:

```python
# Try different environmental conditions
high_temp_env = EnvironmentalParameters(temperature=800.0, pressure=10.0)
new_pathway = eao_optimizer.optimize_assembly(material_structure, high_temp_env)
```

### Validation Failures

If validation fails:

```python
# Check specific failed tests
for test_name, result in validation_report.individual_tests.items():
    if result == ValidationResult.FAIL:
        print(f"Failed test: {test_name}")
        # Adjust parameters based on failed test
```

### Performance Issues

For faster computation:

```python
# Use fewer Monte Carlo steps for initial exploration
quick_pathway = eao_optimizer.optimize_assembly(
    material_structure, environment, n_mc_steps=1000
)
```

Ready to invent the future of matter? Let's explore more advanced tutorials! 🚀

---

**Need Help?** Check our [troubleshooting guide](installation.md#troubleshooting) or ask in our [community discussions](https://github.com/hmai/framework/discussions).
