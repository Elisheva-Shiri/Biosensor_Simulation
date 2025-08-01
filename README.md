# Paper-based Colorimetric Levamisole Biosensor Simulation

## Overview

This project simulates the calibration curve and dose-response behavior of a paper-based, colorimetric, portable levamisole biosensor. The biosensor utilizes monoamine oxidase (MAO) as the biological recognition element and wax-printed paper microfluidics as the platform.

## Biosensor Concept

### Working Principle
The biosensor operates on the principle of enzymatic inhibition, where:
- **Biological Recognition Element**: Monoamine oxidase (MAO) enzyme immobilized on paper
- **Target Analyte**: Levamisole (a veterinary drug and cutting agent)
- **Detection Mechanism**: Colorimetric detection of enzymatic activity inhibition
- **Platform**: Wax-printed paper microfluidics (μPADs)

### Sensor Architecture
1. **Paper Substrate**: Cellulose-based paper with wax-printed hydrophobic barriers
2. **Microfluidic Channels**: Defined by wax barriers for controlled fluid flow
3. **Enzyme Immobilization**: MAO enzyme immobilized in detection zones
4. **Colorimetric Detection**: Enzyme activity produces colored products
5. **Inhibition Detection**: Levamisole inhibits MAO, reducing color intensity

## Mathematical Model

### Langmuir Binding Model
The sensor response follows a Langmuir adsorption isotherm:

```
S = S_max * [C] / (K_D + [C])
```

Where:
- `S`: Sensor signal (color intensity)
- `S_max`: Maximum signal at saturation
- `[C]`: Levamisole concentration
- `K_D`: Dissociation constant (concentration at half-maximum response)

### Linear Region Approximation
At low concentrations ([C] << K_D):
```
S ≈ (S_max / K_D) * [C]
```

The slope `m = S_max / K_D` represents the sensor sensitivity.

## Simulation Objectives

1. **Calibration Curve Generation**: Simulate sensor response across concentration range
2. **Parameter Estimation**: Determine S_max and K_D from experimental data
3. **Sensitivity Analysis**: Calculate detection limits and dynamic range
4. **Non-linearity Assessment**: Identify concentration ranges where response deviates from linearity
5. **Performance Prediction**: Forecast sensor behavior beyond measured concentrations

## Expected Results

### Calibration Curve Characteristics
- **Linear Region**: 0.1 - 10 μM (approximate)
- **Transition Region**: 10 - 100 μM
- **Saturation Region**: > 100 μM
- **Detection Limit**: ~0.05 μM (3σ above baseline)

### Key Performance Metrics
- **Sensitivity**: Signal change per unit concentration (μM⁻¹)
- **Dynamic Range**: Concentration range with measurable response
- **Limit of Detection (LOD)**: Minimum detectable concentration
- **Limit of Quantification (LOQ)**: Minimum quantifiable concentration

### Model Parameters (Simulated)
- **S_max**: 100 (arbitrary units)
- **K_D**: 25 μM
- **Baseline Signal**: 5 (arbitrary units)
- **Noise Level**: ±2 (arbitrary units)

## Files Structure

- `levamisole_biosensor_simulation.py`: Main simulation script
- `data_generation.py`: Synthetic data generation
- `calibration_analysis.py`: Model fitting and analysis
- `visualization.py`: Plotting and visualization functions
- `README.md`: This documentation file

## Usage

1. Run the main simulation script to generate calibration data
2. Fit the Langmuir model to experimental data
3. Analyze sensor performance metrics
4. Visualize results and generate reports

## Applications

This simulation framework can be used for:
- Biosensor design optimization
- Performance prediction
- Experimental planning
- Quality control assessment
- Educational purposes

## References

- Paper-based microfluidic analytical devices (μPADs)
- Monoamine oxidase inhibition assays
- Langmuir adsorption isotherm
- Colorimetric biosensor principles 