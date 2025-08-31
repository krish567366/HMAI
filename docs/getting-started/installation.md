# Installation Guide

This guide will help you install and set up the HMAI framework on your system.

## System Requirements

### Hardware Requirements

**Minimum:**
- CPU: 4-core processor (Intel i5 or AMD equivalent)
- RAM: 8 GB
- Storage: 10 GB free space
- GPU: Optional (CUDA-compatible for accelerated training)

**Recommended:**
- CPU: 8-core processor (Intel i7/i9 or AMD Ryzen)
- RAM: 16 GB or more
- Storage: 50 GB SSD
- GPU: NVIDIA GPU with 8GB VRAM (RTX 3070 or better)

### Software Requirements

- Python 3.8 or later
- pip package manager
- Git (for development)

## Installation Methods

### Method 1: Using pip (Recommended)

```bash
# Install from PyPI (when available)
pip install hmai

# Verify installation
python -c "import hmai; print(hmai.__version__)"
```

### Method 2: From Source

```bash
# Clone the repository
git clone https://github.com/hmai/framework.git
cd framework

# Create virtual environment
python -m venv hmai-env
source hmai-env/bin/activate  # On Windows: hmai-env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Method 3: Using Docker

```bash
# Pull the official HMAI image
docker pull hmai/framework:latest

# Run interactive container
docker run -it --rm -v $(pwd):/workspace hmai/framework:latest

# Or use docker-compose for development
docker-compose up -d
```

## GPU Support

### CUDA Setup

For GPU acceleration, install CUDA and cuDNN:

```bash
# Check CUDA compatibility
nvidia-smi

# Install CUDA toolkit (Ubuntu/Debian)
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/cuda-ubuntu2004.pin
sudo mv cuda-ubuntu2004.pin /etc/apt/preferences.d/cuda-repository-pin-600
wget https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda-repo-ubuntu2004-11-8-local_11.8.0-520.61.05-1_amd64.deb
sudo dpkg -i cuda-repo-ubuntu2004-11-8-local_11.8.0-520.61.05-1_amd64.deb
sudo cp /var/cuda-repo-ubuntu2004-11-8-local/cuda-*-keyring.gpg /usr/share/keyrings/
sudo apt-get update
sudo apt-get -y install cuda
```

### Verify GPU Installation

```python
import tensorflow as tf
print("GPU Available: ", tf.config.list_physical_devices('GPU'))

# Test HMAI with GPU
from hmai.core import GenerativeQuantumFieldEngine
engine = GenerativeQuantumFieldEngine()
print("HMAI GPU setup successful!")
```

## Environment Setup

### Virtual Environment

```bash
# Create isolated environment
python -m venv hmai-env
source hmai-env/bin/activate  # Linux/macOS
# or
hmai-env\Scripts\activate  # Windows

# Install HMAI
pip install hmai
```

### Conda Environment

```bash
# Create conda environment
conda create -n hmai python=3.9
conda activate hmai

# Install dependencies
conda install numpy scipy matplotlib pandas
conda install tensorflow-gpu  # or tensorflow for CPU-only

# Install HMAI
pip install hmai
```

## Configuration

### Environment Variables

Add these to your `.bashrc` or `.env` file:

```bash
# HMAI Configuration
export HMAI_DATA_DIR="/path/to/hmai/data"
export HMAI_MODEL_DIR="/path/to/hmai/models"
export HMAI_LOG_LEVEL="INFO"
export HMAI_CUDA_VISIBLE_DEVICES="0"  # GPU device ID
```

### Configuration File

Create `~/.hmai/config.yaml`:

```yaml
# HMAI Configuration
core:
  data_directory: "~/hmai/data"
  model_directory: "~/hmai/models"
  log_level: "INFO"
  
compute:
  use_gpu: true
  gpu_memory_limit: 8192  # MB
  n_cores: -1  # Use all available cores
  
gqft:
  default_field_dimensions: 4
  max_lagrangian_coeffs: 1000
  training_epochs: 100
  
mqb:
  max_atoms_per_cell: 200
  lattice_optimization_steps: 1000
  
eao:
  mc_steps: 10000
  temperature_range: [200, 1000]  # Kelvin
  pressure_range: [0.1, 100]     # atm
```

## Verification

### Quick Test

```python
# Test installation
import hmai
from hmai.core import *

# Create a simple test
properties = [
    HyperProperty(
        name="test_property",
        target_value=1.0,
        tolerance=0.1,
        units="eV",
        description="Test property"
    )
]

# Test GQFT engine
gqft = GenerativeQuantumFieldEngine()
field_config = gqft.generate_hyper_material_field(properties)
print("GQFT Test: PASSED")

# Test MQB compiler
mqb = MaterialsQuantumBridge()
material = mqb.compile_field_to_material(field_config)
print("MQB Test: PASSED")

# Test EAO optimizer
eao = EntropicAssemblyOptimizer()
print("EAO Test: PASSED")

print("✅ HMAI installation verified successfully!")
```

### Performance Benchmark

```python
import time
import numpy as np
from hmai.core import GenerativeQuantumFieldEngine

# Benchmark GQFT performance
def benchmark_gqft():
    engine = GenerativeQuantumFieldEngine()
    
    properties = [
        HyperProperty(f"prop_{i}", np.random.rand(), 0.1, "eV", f"Property {i}")
        for i in range(5)
    ]
    
    start_time = time.time()
    field_config = engine.generate_hyper_material_field(properties)
    end_time = time.time()
    
    return end_time - start_time

# Run benchmark
duration = benchmark_gqft()
print(f"GQFT Generation Time: {duration:.2f} seconds")

if duration < 30:  # Should complete in under 30 seconds
    print("✅ Performance test: PASSED")
else:
    print("⚠️  Performance test: SLOW (check GPU setup)")
```

## Troubleshooting

### Common Issues

#### ImportError: No module named 'tensorflow'

```bash
# Solution: Install TensorFlow
pip install tensorflow>=2.8.0
# or for GPU:
pip install tensorflow-gpu>=2.8.0
```

#### CUDA/GPU Issues

```bash
# Check NVIDIA driver
nvidia-smi

# Reinstall CUDA-compatible TensorFlow
pip uninstall tensorflow
pip install tensorflow-gpu==2.8.0
```

#### Memory Errors

```python
# Reduce batch size in configuration
from hmai.core import GenerativeQuantumFieldEngine

engine = GenerativeQuantumFieldEngine()
# Reduce memory usage
engine.generator.model.compile(optimizer='adam', lr=1e-5)
```

#### Slow Performance

1. **Enable GPU**: Follow GPU setup instructions
2. **Increase Memory**: Close other applications
3. **Reduce Problem Size**: Use fewer atoms/properties
4. **Optimize Settings**: Adjust configuration parameters

### Getting Help

If you encounter issues:

1. **Check Documentation**: [HMAI Docs](https://hmai.dev/docs)
2. **Search Issues**: [GitHub Issues](https://github.com/hmai/framework/issues)
3. **Ask Community**: [GitHub Discussions](https://github.com/hmai/framework/discussions)
4. **Contact Support**: research@hmai.dev

## Next Steps

Once installation is complete:

1. **Try the Quick Start**: [Quick Start Guide](quickstart.md)
2. **Run Examples**: [Basic Examples](examples.md)
3. **Explore Tutorials**: [Tutorials Section](../tutorials/)
4. **Read Theory**: [Theoretical Foundation](../theory/foundation.md)

Congratulations! You're now ready to start inventing new classes of matter with HMAI! 🚀
