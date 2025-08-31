# Development Guide

This guide covers how to contribute to HMAI development, including setting up the development environment, coding standards, and contribution workflow.

## Development Environment Setup

### Prerequisites

- Python 3.8 or higher
- Git
- CUDA-capable GPU (recommended)
- 16GB+ RAM for large-scale materials

### Clone and Setup

```bash
# Clone the repository
git clone https://github.com/hmai/framework.git
cd framework

# Create virtual environment
python -m venv hmai-dev
source hmai-dev/bin/activate  # Linux/Mac
# or
hmai-dev\Scripts\activate     # Windows

# Install in development mode
pip install -e .[dev]
```

### Development Dependencies

```bash
# Install additional development tools
pip install pytest pytest-cov black flake8 mypy sphinx
pip install jupyter notebook ipython
pip install pre-commit
```

## Project Structure

```
hmai/
├── core/                    # Core HMAI components
│   ├── gqft_engine.py      # Generative QFT Engine
│   ├── mqb_compiler.py     # Materials-Quantum Bridge
│   ├── eao_optimizer.py    # Entropic Assembly Optimizer
│   └── validation.py       # Validation framework
├── utils/                   # Utility functions
│   ├── analysis.py         # Material analysis tools
│   ├── visualization.py    # Plotting and visualization
│   └── io.py              # File I/O operations
├── tests/                   # Test suite
├── docs/                    # Documentation
├── examples/                # Example scripts
└── simulations/            # Simulation notebooks
```

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

```python
# Use type hints
def generate_field(properties: Dict[str, float]) -> QuantumField:
    """Generate quantum field with specified properties."""
    pass

# Use descriptive variable names
target_properties = {"mass": -1.0, "charge": 0.0}
quantum_field = gqft_engine.generate_field(target_properties)

# Add comprehensive docstrings
class GQFTEngine:
    """Generative Quantum Field Theory Engine.
    
    This engine uses deep learning to generate quantum field configurations
    that support specified exotic material properties.
    
    Args:
        field_dimensions: Dimensionality of spacetime (typically 4)
        hidden_layers: Architecture of neural network layers
        learning_rate: Training learning rate
    
    Example:
        >>> engine = GQFTEngine(field_dimensions=4)
        >>> field = engine.generate_field({"mass": -1.0})
    """
```

### Code Formatting

Use Black for code formatting:

```bash
# Format all Python files
black .

# Check formatting
black --check .
```

### Import Organization

```python
# Standard library imports
import os
import sys
from typing import Dict, List, Optional, Tuple

# Third-party imports
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

# Local imports
from hmai.core import GQFTEngine, MQBCompiler
from hmai.utils import MaterialAnalyzer
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=hmai

# Run specific test file
pytest tests/test_gqft_engine.py

# Run with verbose output
pytest -v
```

### Writing Tests

```python
# tests/test_gqft_engine.py
import pytest
import tensorflow as tf
from hmai.core import GQFTEngine

class TestGQFTEngine:
    def test_initialization(self):
        """Test GQFT engine initialization."""
        engine = GQFTEngine(field_dimensions=4)
        assert engine.field_dimensions == 4
        assert engine.model is not None
    
    def test_field_generation(self):
        """Test basic field generation."""
        engine = GQFTEngine()
        properties = {"mass": 1.0, "charge": 0.0}
        
        field = engine.generate_field(properties)
        
        assert field is not None
        assert field.dimensions == 4
        assert hasattr(field, 'field_tensor')
    
    @pytest.mark.parametrize("mass", [-1.0, 0.0, 1.0])
    def test_different_masses(self, mass):
        """Test field generation with different masses."""
        engine = GQFTEngine()
        field = engine.generate_field({"mass": mass})
        assert field is not None
```

## Documentation

### Building Documentation

```bash
# Install documentation dependencies
pip install mkdocs mkdocs-material

# Serve documentation locally
mkdocs serve

# Build documentation
mkdocs build
```

### Writing Documentation

- Use clear, concise language
- Include code examples for all functions
- Add theoretical background where relevant
- Update API documentation when changing interfaces

### Docstring Format

```python
def compile_field_to_structure(
    self, 
    field: QuantumField, 
    target_properties: Dict[str, float]
) -> MaterialStructure:
    """Compile quantum field into material structure.
    
    Translates a quantum field configuration into a concrete atomic/molecular
    structure that can manifest the field's properties in physical matter.
    
    Args:
        field: Quantum field from GQFT Engine
        target_properties: Dictionary of desired material properties
            including density, mechanical strength, etc.
    
    Returns:
        MaterialStructure: Compiled atomic structure with positioned atoms,
            lattice vectors, and calculated properties.
    
    Raises:
        CompilationError: If field cannot be compiled to valid structure
        ValidationError: If resulting structure fails physical validation
    
    Example:
        >>> compiler = MQBCompiler()
        >>> structure = compiler.compile_field_to_structure(
        ...     field, {"density": 2.5, "strength": 400.0}
        ... )
        >>> print(f"Generated {len(structure.atoms)} atoms")
    """
```

## Contributing Workflow

### 1. Create Feature Branch

```bash
# Create new feature branch
git checkout -b feature/negative-mass-optimization

# Make your changes
# ... code changes ...

# Commit changes
git add .
git commit -m "Add optimization for negative mass fields"
```

### 2. Testing and Quality Checks

```bash
# Run all tests
pytest

# Check code formatting  
black --check .

# Run linting
flake8 .

# Type checking
mypy hmai/
```

### 3. Submit Pull Request

1. Push your branch to GitHub
2. Create pull request with clear description
3. Ensure all CI checks pass
4. Request review from maintainers
5. Address feedback and iterate

### Pull Request Template

```markdown
## Description
Brief description of changes and motivation.

## Changes Made
- Added new optimization algorithm for negative mass fields
- Updated validation to handle exotic mass configurations  
- Added comprehensive tests and documentation

## Testing
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Manual testing performed
- [ ] Performance impact evaluated

## Documentation
- [ ] API documentation updated
- [ ] Examples updated if needed
- [ ] Theory documentation updated if needed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Breaking changes documented
```

## Performance Optimization

### Profiling

```python
# Profile code performance
import cProfile
import pstats

def profile_field_generation():
    engine = GQFTEngine()
    properties = {"mass": -1.0, "charge": 0.0}
    field = engine.generate_field(properties)

# Run profiling
cProfile.run('profile_field_generation()', 'profile_results.prof')
stats = pstats.Stats('profile_results.prof')
stats.sort_stats('cumulative').print_stats(10)
```

### Memory Management

```python
# Monitor memory usage
import psutil
import gc

def monitor_memory_usage():
    process = psutil.Process()
    print(f"Memory usage: {process.memory_info().rss / 1024 / 1024:.1f} MB")
    
    # Force garbage collection
    gc.collect()
    
    # Clear TensorFlow session
    tf.keras.backend.clear_session()
```

### GPU Optimization

```python
# Configure GPU memory growth
physical_devices = tf.config.experimental.list_physical_devices('GPU')
if physical_devices:
    tf.config.experimental.set_memory_growth(physical_devices[0], True)

# Use mixed precision for faster training
policy = tf.keras.mixed_precision.Policy('mixed_float16')
tf.keras.mixed_precision.set_global_policy(policy)
```

## Release Process

### Version Management

We use semantic versioning (MAJOR.MINOR.PATCH):

- **MAJOR**: Breaking changes
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes, backward compatible

### Release Checklist

1. **Update version numbers** in `setup.py` and `__init__.py`
2. **Update CHANGELOG.md** with new features and fixes
3. **Run complete test suite** on multiple environments
4. **Build and test documentation**
5. **Create release branch** and submit PR
6. **Tag release** after PR merge
7. **Build and upload** to PyPI
8. **Update documentation** website

### Creating Releases

```bash
# Update version
echo "1.1.0" > VERSION

# Create release commit
git add VERSION setup.py CHANGELOG.md
git commit -m "Release version 1.1.0"

# Create and push tag
git tag v1.1.0
git push origin v1.1.0

# Build distribution
python setup.py sdist bdist_wheel

# Upload to PyPI (maintainers only)
twine upload dist/*
```

## Development Best Practices

### Error Handling

```python
# Use specific exceptions
from hmai.exceptions import FieldGenerationError, ValidationError

try:
    field = engine.generate_field(properties)
except FieldGenerationError as e:
    logger.error(f"Field generation failed: {e}")
    raise
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    raise
```

### Logging

```python
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use appropriate log levels
logger.debug("Detailed debugging information")
logger.info("General information about program execution")
logger.warning("Something unexpected happened")
logger.error("A serious problem occurred")
logger.critical("The program cannot continue")
```

### Configuration Management

```python
# Use configuration classes
@dataclass
class GQFTConfig:
    field_dimensions: int = 4
    hidden_layers: List[int] = field(default_factory=lambda: [512, 256, 128])
    learning_rate: float = 0.001
    batch_size: int = 32
    epochs: int = 100

# Load from files
def load_config(config_path: str) -> GQFTConfig:
    with open(config_path) as f:
        config_dict = yaml.safe_load(f)
    return GQFTConfig(**config_dict)
```

## Debugging Tips

### Common Issues

1. **CUDA out of memory**: Reduce batch size or use gradient checkpointing
2. **Field generation fails**: Check property compatibility and constraints
3. **Structure compilation hangs**: Increase iteration limits or adjust tolerances
4. **Assembly doesn't converge**: Review thermodynamic parameters

### Debug Mode

```python
# Enable debug mode
import os
os.environ['HMAI_DEBUG'] = '1'

# Enable TensorFlow debug mode
tf.config.run_functions_eagerly(True)
tf.debugging.enable_check_numerics()

# Use debug logging
logging.getLogger('hmai').setLevel(logging.DEBUG)
```

### Interactive Debugging

```python
# Use IPython for interactive debugging
import IPython; IPython.embed()

# Use pdb for step-by-step debugging
import pdb; pdb.set_trace()

# Use VS Code debugger breakpoints
breakpoint()  # Python 3.7+
```

## Community Guidelines

### Code of Conduct

We are committed to providing a welcoming and inclusive environment:

- Be respectful and considerate
- Welcome newcomers and help them learn
- Focus on what is best for the community
- Show empathy towards other community members

### Getting Help

- **GitHub Issues**: Bug reports and feature requests
- **Discussions**: General questions and community discussion
- **Discord**: Real-time chat with developers and users
- **Stack Overflow**: Technical questions (tag with `hmai`)

### Contributing Ideas

We welcome contributions in many forms:

- **Code**: Bug fixes, features, optimizations
- **Documentation**: Tutorials, examples, API docs
- **Testing**: Test cases, validation examples
- **Theory**: Physics insights, mathematical improvements
- **Applications**: Real-world use cases and examples

---

*Ready to contribute? Check out our [good first issues](https://github.com/hmai/framework/labels/good%20first%20issue) on GitHub!*
