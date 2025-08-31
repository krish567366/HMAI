# Validation API Reference

The Validation module provides comprehensive tools for validating quantum fields, material structures, and assembly results to ensure physical consistency and theoretical soundness.

## Overview

The validation system performs multi-level checks including quantum field consistency, thermodynamic stability, structural integrity, and physical property validation. It ensures that generated materials obey fundamental physical laws while supporting the desired exotic properties.

## Classes

### `ValidationEngine`

The main validation engine that coordinates all validation processes.

```python
from hmai.core import ValidationEngine

# Initialize validation engine
validator = ValidationEngine(
    strict_mode=True,
    physics_checks=True,
    thermodynamic_checks=True
)
```

#### Constructor Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `strict_mode` | bool | False | Enable strict validation (fail on warnings) |
| `physics_checks` | bool | True | Enable fundamental physics validation |
| `thermodynamic_checks` | bool | True | Enable thermodynamic consistency checks |
| `tolerance` | float | 1e-6 | Numerical tolerance for comparisons |
| `max_warnings` | int | 10 | Maximum warnings before failure |

#### Methods

##### `validate_field(field: QuantumField) -> FieldValidationResult`

Validates a quantum field for physical consistency and mathematical soundness.

**Parameters:**

- `field`: Quantum field to validate

**Returns:**

- `FieldValidationResult`: Comprehensive validation results

**Example:**
```python
from hmai.core import GQFTEngine, ValidationEngine

# Generate and validate field
engine = GQFTEngine()
validator = ValidationEngine()

field = engine.generate_field({'mass': -1.0})
result = validator.validate_field(field)

print(f"Field valid: {result.is_valid}")
print(f"Consistency score: {result.consistency_score:.3f}")
print(f"Warnings: {len(result.warnings)}")
```

##### `validate_structure(structure: MaterialStructure) -> StructureValidationResult`

Validates a material structure for physical realizability and stability.

**Parameters:**

- `structure`: Material structure to validate

**Returns:**

- `StructureValidationResult`: Structure validation results

##### `validate_assembly(assembly: AssemblyResult) -> AssemblyValidationResult`

Validates an assembly result for thermodynamic consistency and stability.

**Parameters:**

- `assembly`: Assembly result to validate

**Returns:**

- `AssemblyValidationResult`: Assembly validation results

##### `validate_pipeline(field: QuantumField, structure: MaterialStructure, assembly: AssemblyResult) -> PipelineValidationResult`

Performs end-to-end validation of the entire HMAI pipeline.

**Parameters:**

- `field`: Input quantum field
- `structure`: Compiled material structure  
- `assembly`: Assembly optimization result

**Returns:**

- `PipelineValidationResult`: Complete pipeline validation

### `FieldValidationResult`

Contains validation results for quantum fields.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `is_valid` | bool | Overall validation status |
| `consistency_score` | float | Consistency score (0-1) |
| `warnings` | List[str] | Warning messages |
| `errors` | List[str] | Error messages |
| `physics_checks` | Dict[str, bool] | Individual physics check results |
| `mathematical_checks` | Dict[str, bool] | Mathematical consistency results |
| `symmetry_analysis` | Dict[str, Any] | Symmetry preservation analysis |

#### Methods

##### `print_summary() -> None`

Prints a detailed validation summary.

##### `export_report(filepath: str) -> None`

Exports validation report to file.

##### `get_failed_checks() -> List[str]`

Returns list of failed validation checks.

### `StructureValidationResult`

Contains validation results for material structures.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `is_valid` | bool | Overall validation status |
| `structural_integrity` | float | Structural integrity score (0-1) |
| `chemical_validity` | bool | Chemical bonding validity |
| `geometric_consistency` | bool | Geometric consistency |
| `stability_analysis` | Dict[str, float] | Stability metrics |
| `defect_analysis` | Dict[str, int] | Defect analysis results |

### `AssemblyValidationResult`

Contains validation results for assembly processes.

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `is_valid` | bool | Overall validation status |
| `thermodynamic_consistency` | bool | Thermodynamic consistency |
| `equilibrium_reached` | bool | Whether equilibrium was reached |
| `energy_conservation` | bool | Energy conservation check |
| `temperature_stability` | bool | Temperature stability check |
| `convergence_analysis` | Dict[str, float] | Convergence metrics |

## Usage Examples

### Basic Field Validation

```python
from hmai.core import GQFTEngine, ValidationEngine

# Create and validate exotic field
engine = GQFTEngine()
validator = ValidationEngine(strict_mode=True)

# Generate field with negative mass
field = engine.generate_field({
    'effective_mass': -0.8,
    'charge': 0.0,
    'spin': 0.5
})

# Comprehensive validation
result = validator.validate_field(field)

if result.is_valid:
    print("✅ Field validation passed!")
    print(f"Consistency score: {result.consistency_score:.3f}")
else:
    print("❌ Field validation failed!")
    for error in result.errors:
        print(f"Error: {error}")
    for warning in result.warnings:
        print(f"Warning: {warning}")

# Check specific physics constraints
print("\nPhysics Checks:")
for check, passed in result.physics_checks.items():
    status = "✅" if passed else "❌"
    print(f"{status} {check}")
```

### Structure Validation Pipeline

```python
from hmai.core import MQBCompiler, ValidationEngine

# Compile and validate structure
compiler = MQBCompiler()
validator = ValidationEngine()

structure = compiler.compile_field_to_structure(field, {
    'density': 2.5,
    'mechanical_strength': 400.0
})

# Validate structure
struct_result = validator.validate_structure(structure)

print(f"Structure valid: {struct_result.is_valid}")
print(f"Structural integrity: {struct_result.structural_integrity:.3f}")
print(f"Chemical validity: {struct_result.chemical_validity}")

# Detailed stability analysis
stability = struct_result.stability_analysis
print("\nStability Analysis:")
for metric, value in stability.items():
    print(f"  {metric}: {value:.4f}")
```

### Complete Pipeline Validation

```python
from hmai.core import GQFTEngine, MQBCompiler, EAOOptimizer, ValidationEngine

# Full pipeline with validation
engine = GQFTEngine()
compiler = MQBCompiler()
optimizer = EAOOptimizer()
validator = ValidationEngine()

# Generate materials
field = engine.generate_field({'mass': -1.0, 'charge': 0.0})
structure = compiler.compile_field_to_structure(field, {'density': 3.0})
assembly = optimizer.optimize_assembly(structure)

# End-to-end validation
pipeline_result = validator.validate_pipeline(field, structure, assembly)

print("=== Pipeline Validation Summary ===")
print(f"Overall valid: {pipeline_result.is_valid}")
print(f"Field validation: {pipeline_result.field_valid}")
print(f"Structure validation: {pipeline_result.structure_valid}")
print(f"Assembly validation: {pipeline_result.assembly_valid}")
print(f"Pipeline consistency: {pipeline_result.pipeline_consistency:.3f}")

# Export detailed report
pipeline_result.export_report('validation_report.html')
```

### Advanced Validation with Custom Checks

```python
# Define custom validation checks
custom_checks = {
    'negative_mass_stability': lambda field: field.effective_mass < 0,
    'exotic_properties': lambda field: any(
        prop < 0 for prop in field.properties.values()
    ),
    'field_normalization': lambda field: abs(
        tf.reduce_sum(tf.square(field.field_tensor)) - 1.0
    ) < 1e-6
}

# Add custom checks to validator
validator.add_custom_field_checks(custom_checks)

# Validate with custom checks
result = validator.validate_field(field)
print("Custom validation results:")
for check_name, passed in result.custom_checks.items():
    print(f"  {check_name}: {'✅' if passed else '❌'}")
```

## Validation Categories

### 1. Quantum Field Validation

```python
# Specific field validation checks
field_validator = validator.get_field_validator()

# Check Lorentz invariance
lorentz_result = field_validator.check_lorentz_invariance(field)

# Check gauge invariance
gauge_result = field_validator.check_gauge_invariance(field)

# Check unitarity
unitarity_result = field_validator.check_unitarity(field)

# Check causality
causality_result = field_validator.check_causality(field)

print(f"Lorentz invariance: {lorentz_result.preserved}")
print(f"Gauge invariance: {gauge_result.preserved}")
print(f"Unitarity: {unitarity_result.satisfied}")
print(f"Causality: {causality_result.preserved}")
```

### 2. Thermodynamic Validation

```python
# Thermodynamic consistency checks
thermo_validator = validator.get_thermodynamic_validator()

# Check Maxwell relations
maxwell_result = thermo_validator.check_maxwell_relations(assembly)

# Check entropy increase
entropy_result = thermo_validator.check_entropy_increase(assembly)

# Check energy conservation
energy_result = thermo_validator.check_energy_conservation(assembly)

print(f"Maxwell relations: {maxwell_result.satisfied}")
print(f"Entropy increase: {entropy_result.satisfied}")
print(f"Energy conservation: {energy_result.satisfied}")
```

### 3. Structural Validation

```python
# Detailed structural checks
struct_validator = validator.get_structure_validator()

# Check bond lengths
bond_result = struct_validator.check_bond_lengths(structure)

# Check coordination environments
coord_result = struct_validator.check_coordination(structure)

# Check crystallographic validity
crystal_result = struct_validator.check_crystallography(structure)

print(f"Bond lengths valid: {bond_result.valid}")
print(f"Coordination valid: {coord_result.valid}")
print(f"Crystal structure valid: {crystal_result.valid}")
```

## Error Analysis and Debugging

### Diagnostic Tools

```python
# Enable detailed diagnostics
validator.enable_diagnostics(level='verbose')

# Validate with diagnostics
result = validator.validate_field(field)

# Access diagnostic information
diagnostics = result.diagnostics
print(f"Computation time: {diagnostics.computation_time:.2f}s")
print(f"Memory usage: {diagnostics.memory_usage:.1f} MB")
print(f"Numerical precision: {diagnostics.precision_loss:.2e}")
```

### Validation Visualization

```python
# Visualize validation results
from hmai.validation.visualization import ValidationPlotter

plotter = ValidationPlotter()

# Plot field consistency metrics
plotter.plot_field_consistency(result)

# Plot structure stability analysis
plotter.plot_stability_metrics(struct_result)

# Create validation dashboard
dashboard = plotter.create_dashboard([
    result, struct_result, assembly_result
])
dashboard.show()
```

### Automated Error Correction

```python
# Enable automatic error correction
validator.enable_auto_correction(
    max_attempts=3,
    correction_methods=['renormalization', 'symmetrization']
)

# Validate with auto-correction
corrected_result = validator.validate_field(field, auto_correct=True)

if corrected_result.was_corrected:
    print("Field was automatically corrected")
    corrected_field = corrected_result.corrected_field
    print(f"Corrections applied: {corrected_result.corrections_applied}")
```

## Performance and Optimization

### Parallel Validation

```python
# Enable parallel validation for large systems
validator.set_parallel_mode(num_cores=8)

# Batch validate multiple structures
structures = [struct1, struct2, struct3, struct4]
results = validator.validate_structure_batch(structures)

for i, result in enumerate(results):
    print(f"Structure {i+1}: {'✅' if result.is_valid else '❌'}")
```

### Caching and Incremental Validation

```python
# Enable validation caching
validator.enable_caching(cache_dir='./validation_cache')

# Incremental validation for iterative design
base_result = validator.validate_field(base_field)
validator.save_validation_state('base_state')

# Validate modifications incrementally
modified_field = modify_field(base_field, small_change)
incremental_result = validator.validate_field_incremental(
    modified_field, base_state='base_state'
)
```

### Custom Validation Metrics

```python
# Define custom validation metrics
def custom_stability_metric(structure):
    """Custom stability metric for exotic materials."""
    # Implementation here
    return stability_score

def custom_consistency_metric(field):
    """Custom field consistency metric."""
    # Implementation here
    return consistency_score

# Register custom metrics
validator.register_metric('exotic_stability', custom_stability_metric)
validator.register_metric('field_consistency', custom_consistency_metric)

# Use in validation
result = validator.validate_structure(structure)
print(f"Exotic stability: {result.metrics['exotic_stability']:.3f}")
```

## Integration with External Tools

### Export to Standard Formats

```python
# Export validation results for external analysis
result.export_to_json('validation.json')
result.export_to_xml('validation.xml')
result.export_to_hdf5('validation.h5')

# Export for specific software packages
result.export_for_vasp('vasp_validation/')
result.export_for_quantum_espresso('qe_validation/')
```

### Integration with Testing Frameworks

```python
# Use with pytest for automated testing
import pytest
from hmai.validation import ValidationEngine

def test_field_generation():
    engine = GQFTEngine()
    validator = ValidationEngine()
    
    field = engine.generate_field({'mass': -1.0})
    result = validator.validate_field(field)
    
    assert result.is_valid, f"Validation failed: {result.errors}"
    assert result.consistency_score > 0.8, "Low consistency score"

def test_structure_compilation():
    # Similar validation tests for structures
    pass
```

## Configuration and Customization

```yaml
# validation_config.yaml
validation:
  strict_mode: true
  tolerance: 1e-8
  max_warnings: 5
  
physics_checks:
  lorentz_invariance: true
  gauge_invariance: true
  unitarity: true
  causality: true
  
thermodynamic_checks:
  maxwell_relations: true
  entropy_increase: true
  energy_conservation: true
  
structural_checks:
  bond_lengths: true
  coordination: true
  crystallography: true
  defects: true
  
output:
  verbose: true
  export_format: html
  include_diagnostics: true
```

```python
validator = ValidationEngine.from_config('validation_config.yaml')
```

## See Also

- [GQFT Engine API](gqft.md) - For quantum field generation
- [MQB Compiler API](mqb.md) - For structure compilation
- [EAO Optimizer API](eao.md) - For assembly optimization
- [Examples](../examples/validation.md) - Validation examples
