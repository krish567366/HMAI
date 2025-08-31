"""
Negative Mass Material Example

This example demonstrates how to create a material with stable negative mass
using the HMAI framework. Negative mass materials could revolutionize
propulsion systems and gravitational shielding.
"""

import numpy as np
from hmai.core import (
    GenerativeQuantumFieldEngine,
    MaterialsQuantumBridge,
    EntropicAssemblyOptimizer,
    HyperPropertiesValidator,
    HyperProperty,
    EnvironmentalParameters
)

def create_negative_mass_material():
    """Create a material with negative effective mass."""
    
    print("🌀 Creating Negative Mass Material...")
    print("=" * 50)
    
    # Define target properties for negative mass material
    properties = [
        HyperProperty(
            name="negative_effective_mass",
            target_value=-1.2,  # 1.2 times electron mass, but negative
            tolerance=0.2,
            units="electron_masses",
            description="Stable negative gravitational mass"
        ),
        HyperProperty(
            name="structural_stability",
            target_value=0.85,
            tolerance=0.10,
            units="stability_factor",
            description="High structural stability despite exotic mass"
        ),
        HyperProperty(
            name="binding_energy",
            target_value=3.5,
            tolerance=0.8,
            units="eV_per_atom",
            description="Strong binding to maintain structure"
        )
    ]
    
    # Step 1: Generate quantum field
    print("\n🔬 Step 1: Generating quantum field for negative mass...")
    
    gqft_engine = GenerativeQuantumFieldEngine()
    field_config = gqft_engine.generate_hyper_material_field(properties)
    
    print(f"   ✓ Generated field with confidence: {field_config['confidence_score']:.3f}")
    print(f"   ✓ Validation: {'PASSED' if field_config['validation_passed'] else 'FAILED'}")
    
    # Step 2: Compile to material structure
    print("\n🌉 Step 2: Translating to atomic structure...")
    
    mqb_compiler = MaterialsQuantumBridge()
    material_structure = mqb_compiler.compile_field_to_material(field_config)
    
    print(f"   ✓ Generated structure with {len(material_structure.atoms)} atoms")
    print(f"   ✓ Lattice type: {material_structure.lattice.lattice_type.value}")
    print(f"   ✓ Density: {material_structure.density:.3f} g/cm³")
    
    # Analyze atomic composition
    element_counts = {}
    negative_mass_atoms = 0
    
    for atom in material_structure.atoms:
        elem = atom.element_symbol
        element_counts[elem] = element_counts.get(elem, 0) + 1
        
        # Check for negative mass property
        if 'effective_mass' in atom.exotic_properties:
            if atom.exotic_properties['effective_mass'] < 0:
                negative_mass_atoms += 1
    
    print(f"\n📊 Composition Analysis:")
    for element, count in element_counts.items():
        print(f"   • {element}: {count} atoms")
    
    print(f"   🌀 Negative mass atoms: {negative_mass_atoms}/{len(material_structure.atoms)}")
    
    # Step 3: Optimize assembly
    print("\n⚗️  Step 3: Optimizing assembly pathway...")
    
    eao_optimizer = EntropicAssemblyOptimizer()
    
    # Negative mass materials might need special conditions
    environment = EnvironmentalParameters(
        temperature=200.0,  # Lower temperature for stability
        pressure=0.1,       # Low pressure (vacuum-like)
        magnetic_field=(0.0, 0.0, 0.5),  # Weak magnetic field for control
        electric_field=(0.0, 0.0, 100.0)  # Electric field might help assembly
    )
    
    assembly_pathway = eao_optimizer.optimize_assembly(
        material_structure,
        environment,
        n_initial_configs=8,
        n_mc_steps=8000
    )
    
    print(f"   ✓ Assembly pathway: {len(assembly_pathway.states)} states")
    print(f"   ✓ Formation probability: {assembly_pathway.formation_probability:.2%}")
    print(f"   ✓ Stability: {assembly_pathway.overall_stability:.3f} eV")
    
    # Step 4: Predict properties
    print("\n🔮 Step 4: Predicting bulk properties...")
    
    bulk_properties = eao_optimizer.predict_bulk_properties(assembly_pathway, environment)
    
    print(f"   • Bulk modulus: {bulk_properties['bulk_modulus']:.1f} GPa")
    print(f"   • Thermal conductivity: {bulk_properties['thermal_conductivity']:.2f} W/m⋅K")
    print(f"   • Formation energy: {bulk_properties['formation_energy_per_atom']:.3f} eV/atom")
    
    # Step 5: Generate synthesis protocol
    print("\n📋 Step 5: Generating synthesis protocol...")
    
    # Optimize conditions for negative mass material
    optimal_conditions = eao_optimizer.optimize_synthesis_conditions(
        assembly_pathway,
        target_properties={
            'formation_probability': 0.7,
            'thermodynamic_stability': 0.5
        },
        condition_ranges={
            'temperature': (150, 250),  # Very low temperature
            'pressure': (0.001, 1.0)   # Vacuum to atmospheric
        }
    )
    
    protocol = eao_optimizer.generate_synthesis_protocol(
        assembly_pathway,
        optimal_conditions
    )
    
    print(f"   ✓ Protocol generated: {protocol['title']}")
    print(f"   ✓ Optimal temperature: {protocol['conditions']['temperature']}")
    print(f"   ✓ Optimal pressure: {protocol['conditions']['pressure']}")
    print(f"   ✓ Expected yield: {protocol['expected_yield']}")
    
    # Step 6: Comprehensive validation
    print("\n🔍 Step 6: Validating negative mass material...")
    
    validator = HyperPropertiesValidator()
    validation_report = validator.validate_complete_system(
        field_config,
        material_structure,
        assembly_pathway
    )
    
    print(f"   Overall validation: {validation_report.overall_status.value.upper()}")
    print(f"   Confidence score: {validation_report.confidence_score:.1%}")
    print(f"   Physical consistency: {validation_report.physical_consistency:.1%}")
    
    # Check for specific negative mass validation
    negative_mass_valid = True
    if negative_mass_atoms == 0:
        negative_mass_valid = False
        print("   ⚠️  Warning: No negative mass atoms found in structure!")
    
    if assembly_pathway.formation_probability < 0.01:
        negative_mass_valid = False
        print("   ⚠️  Warning: Very low formation probability!")
    
    if negative_mass_valid:
        print("   ✅ Negative mass material validation: PASSED")
    else:
        print("   ❌ Negative mass material validation: FAILED")
    
    # Step 7: Applications and implications
    print("\n🚀 Applications of Negative Mass Material:")
    print("   • Gravitational shielding for spacecraft")
    print("   • Reactionless propulsion systems")
    print("   • Exotic matter for wormhole stabilization")
    print("   • Anti-gravity levitation devices")
    print("   • Novel energy storage mechanisms")
    
    # Return results for further analysis
    return {
        'field_config': field_config,
        'material_structure': material_structure,
        'assembly_pathway': assembly_pathway,
        'synthesis_protocol': protocol,
        'validation_report': validation_report,
        'bulk_properties': bulk_properties,
        'negative_mass_atoms': negative_mass_atoms
    }

def analyze_gravitational_effects(results):
    """Analyze the gravitational effects of the negative mass material."""
    
    print("\n🌍 Gravitational Effects Analysis:")
    print("=" * 40)
    
    material = results['material_structure']
    negative_mass_atoms = results['negative_mass_atoms']
    
    if negative_mass_atoms == 0:
        print("   No negative mass atoms to analyze.")
        return
    
    # Calculate total negative mass contribution
    total_mass = 0
    total_negative_mass = 0
    
    for atom in material.atoms:
        if 'effective_mass' in atom.exotic_properties:
            mass = atom.exotic_properties['effective_mass']
            if mass < 0:
                total_negative_mass += abs(mass)
            else:
                total_mass += mass
        else:
            total_mass += 1.0  # Default mass
    
    net_mass = total_mass - total_negative_mass
    
    print(f"   • Total positive mass: {total_mass:.3f} electron masses")
    print(f"   • Total negative mass: {total_negative_mass:.3f} electron masses")
    print(f"   • Net gravitational mass: {net_mass:.3f} electron masses")
    
    # Calculate gravitational anomaly
    if total_mass > 0:
        gravitational_anomaly = total_negative_mass / total_mass
        print(f"   • Gravitational anomaly factor: {gravitational_anomaly:.3f}")
        
        if gravitational_anomaly > 0.5:
            print("   🌀 Strong anti-gravitational effects expected!")
        elif gravitational_anomaly > 0.1:
            print("   ⚡ Moderate gravitational anomalies expected")
        else:
            print("   📏 Weak gravitational effects")
    
    # Potential applications based on mass ratio
    if net_mass < 0:
        print("   🚀 NET NEGATIVE MASS - Levitation possible!")
    elif net_mass < 0.1 * total_mass:
        print("   🪶 ULTRA-LIGHT - Reduced weight applications")
    else:
        print("   ⚖️  Modified gravitational interactions")

def export_negative_mass_material(results, filename_prefix="negative_mass"):
    """Export the negative mass material data."""
    
    print(f"\n💾 Exporting negative mass material data...")
    
    mqb_compiler = MaterialsQuantumBridge()
    
    # Export structure
    cif_content = mqb_compiler.export_structure(results['material_structure'], 'cif')
    json_content = mqb_compiler.export_structure(results['material_structure'], 'json')
    
    # Save files
    with open(f"{filename_prefix}.cif", 'w') as f:
        f.write(cif_content)
    
    with open(f"{filename_prefix}.json", 'w') as f:
        f.write(json_content)
    
    # Save synthesis protocol
    import json
    with open(f"{filename_prefix}_protocol.json", 'w') as f:
        json.dump(results['synthesis_protocol'], f, indent=2)
    
    # Save validation report
    from hmai.core import HyperPropertiesValidator
    validator = HyperPropertiesValidator()
    validation_summary = validator.generate_validation_summary(results['validation_report'])
    with open(f"{filename_prefix}_validation.txt", 'w') as f:
        f.write(validation_summary)
    
    print(f"   ✓ Exported to {filename_prefix}.{{cif,json}}")
    print(f"   ✓ Synthesis protocol: {filename_prefix}_protocol.json")
    print(f"   ✓ Validation report: {filename_prefix}_validation.txt")

def main():
    """Main function to demonstrate negative mass material creation."""
    
    print("🌀 HMAI Negative Mass Material Demo")
    print("===================================")
    print("Creating materials with impossible negative mass properties!")
    print()
    
    try:
        # Create the negative mass material
        results = create_negative_mass_material()
        
        # Analyze gravitational effects
        analyze_gravitational_effects(results)
        
        # Export results
        export_negative_mass_material(results)
        
        print("\n✅ Negative mass material demo completed successfully!")
        print("\n🎉 You've just designed a material that could revolutionize:")
        print("   • Space propulsion")
        print("   • Anti-gravity technology") 
        print("   • Exotic matter physics")
        print("   • Energy storage systems")
        
        return results
        
    except Exception as e:
        print(f"\n❌ Error in negative mass material creation: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    results = main()
