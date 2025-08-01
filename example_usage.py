#!/usr/bin/env python3
"""
Example Usage of Levamisole Biosensor Simulation

This script demonstrates how to use the biosensor simulation with different
parameters and scenarios.
"""

import numpy as np
import matplotlib.pyplot as plt
from levamisole_biosensor_simulation import LevamisoleBiosensor
from visualization import BiosensorVisualizer

def example_high_sensitivity_biosensor():
    """
    Example: High sensitivity biosensor (low K_D)
    """
    print("=" * 60)
    print("EXAMPLE: HIGH SENSITIVITY BIOSENSOR")
    print("=" * 60)
    
    # Create biosensor with high sensitivity (low K_D)
    biosensor = LevamisoleBiosensor(S_max=100, K_D=5, baseline=5, noise_level=1)
    
    # Generate data
    concentrations = np.array([0, 0.1, 0.5, 1, 2.5, 5, 10, 25, 50])
    concentrations, signals, noise = biosensor.generate_calibration_data(concentrations)
    
    # Fit models
    fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov = biosensor.fit_langmuir_model(concentrations, signals)
    slope, intercept, r_squared, std_err = biosensor.fit_linear_model(concentrations, signals)
    
    fitted_params = {
        'S_max': fitted_S_max,
        'K_D': fitted_K_D,
        'baseline': fitted_baseline,
        'slope': slope,
        'intercept': intercept,
        'r_squared': r_squared
    }
    
    # Calculate metrics
    metrics = biosensor.calculate_performance_metrics(concentrations, signals)
    
    print(f"High Sensitivity Biosensor Results:")
    print(f"  - K_D: {fitted_K_D:.2f} μM (low = high sensitivity)")
    print(f"  - Sensitivity: {metrics['sensitivity']:.3f} units/μM")
    print(f"  - R²: {r_squared:.3f}")
    print(f"  - Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    
    # Create visualization
    visualizer = BiosensorVisualizer(biosensor)
    visualizer.plot_calibration_curve(concentrations, signals, fitted_params)
    
    return biosensor, concentrations, signals, fitted_params, metrics

def example_low_sensitivity_biosensor():
    """
    Example: Low sensitivity biosensor (high K_D)
    """
    print("\n" + "=" * 60)
    print("EXAMPLE: LOW SENSITIVITY BIOSENSOR")
    print("=" * 60)
    
    # Create biosensor with low sensitivity (high K_D)
    biosensor = LevamisoleBiosensor(S_max=100, K_D=100, baseline=5, noise_level=2)
    
    # Generate data
    concentrations = np.array([0, 1, 5, 10, 25, 50, 100, 250, 500])
    concentrations, signals, noise = biosensor.generate_calibration_data(concentrations)
    
    # Fit models
    fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov = biosensor.fit_langmuir_model(concentrations, signals)
    slope, intercept, r_squared, std_err = biosensor.fit_linear_model(concentrations, signals)
    
    fitted_params = {
        'S_max': fitted_S_max,
        'K_D': fitted_K_D,
        'baseline': fitted_baseline,
        'slope': slope,
        'intercept': intercept,
        'r_squared': r_squared
    }
    
    # Calculate metrics
    metrics = biosensor.calculate_performance_metrics(concentrations, signals)
    
    print(f"Low Sensitivity Biosensor Results:")
    print(f"  - K_D: {fitted_K_D:.2f} μM (high = low sensitivity)")
    print(f"  - Sensitivity: {metrics['sensitivity']:.3f} units/μM")
    print(f"  - R²: {r_squared:.3f}")
    print(f"  - Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    
    # Create visualization
    visualizer = BiosensorVisualizer(biosensor)
    visualizer.plot_calibration_curve(concentrations, signals, fitted_params)
    
    return biosensor, concentrations, signals, fitted_params, metrics

def example_noisy_biosensor():
    """
    Example: Noisy biosensor with high measurement noise
    """
    print("\n" + "=" * 60)
    print("EXAMPLE: NOISY BIOSENSOR")
    print("=" * 60)
    
    # Create biosensor with high noise
    biosensor = LevamisoleBiosensor(S_max=100, K_D=25, baseline=5, noise_level=10)
    
    # Generate data
    concentrations = np.array([0, 0.1, 0.5, 1, 2.5, 5, 10, 25, 50, 100])
    concentrations, signals, noise = biosensor.generate_calibration_data(concentrations)
    
    # Fit models
    fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov = biosensor.fit_langmuir_model(concentrations, signals)
    slope, intercept, r_squared, std_err = biosensor.fit_linear_model(concentrations, signals)
    
    fitted_params = {
        'S_max': fitted_S_max,
        'K_D': fitted_K_D,
        'baseline': fitted_baseline,
        'slope': slope,
        'intercept': intercept,
        'r_squared': r_squared
    }
    
    # Calculate metrics
    metrics = biosensor.calculate_performance_metrics(concentrations, signals)
    
    print(f"Noisy Biosensor Results:")
    print(f"  - Noise level: {biosensor.noise_level} units")
    print(f"  - R²: {r_squared:.3f} (lower due to noise)")
    print(f"  - Sensitivity: {metrics['sensitivity']:.3f} units/μM")
    print(f"  - Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    
    # Create visualization
    visualizer = BiosensorVisualizer(biosensor)
    visualizer.plot_calibration_curve(concentrations, signals, fitted_params)
    
    return biosensor, concentrations, signals, fitted_params, metrics

def compare_biosensors():
    """
    Compare different biosensor configurations
    """
    print("\n" + "=" * 60)
    print("BIOSENSOR COMPARISON")
    print("=" * 60)
    
    # Create different biosensor configurations
    configs = [
        {"name": "High Sensitivity", "K_D": 5, "noise": 1},
        {"name": "Standard", "K_D": 25, "noise": 2},
        {"name": "Low Sensitivity", "K_D": 100, "noise": 2},
        {"name": "Noisy", "K_D": 25, "noise": 10}
    ]
    
    results = {}
    
    for config in configs:
        biosensor = LevamisoleBiosensor(
            S_max=100, 
            K_D=config["K_D"], 
            baseline=5, 
            noise_level=config["noise"]
        )
        
        # Generate data
        concentrations = np.array([0, 0.1, 0.5, 1, 2.5, 5, 10, 25, 50, 100])
        concentrations, signals, noise = biosensor.generate_calibration_data(concentrations)
        
        # Fit models
        slope, intercept, r_squared, std_err = biosensor.fit_linear_model(concentrations, signals)
        metrics = biosensor.calculate_performance_metrics(concentrations, signals)
        
        results[config["name"]] = {
            "K_D": config["K_D"],
            "noise": config["noise"],
            "sensitivity": metrics['sensitivity'],
            "r_squared": r_squared,
            "dynamic_range": metrics['dynamic_range']
        }
    
    # Print comparison table
    print(f"{'Biosensor':<15} {'K_D (μM)':<10} {'Noise':<8} {'Sensitivity':<12} {'R²':<8} {'Dynamic Range':<15}")
    print("-" * 80)
    
    for name, data in results.items():
        print(f"{name:<15} {data['K_D']:<10.1f} {data['noise']:<8.1f} {data['sensitivity']:<12.3f} {data['r_squared']:<8.3f} {data['dynamic_range'][0]:.1f}-{data['dynamic_range'][1]:.1f} μM")
    
    return results

def saturation_analysis_example():
    """
    Example: Detailed saturation analysis
    """
    print("\n" + "=" * 60)
    print("SATURATION ANALYSIS EXAMPLE")
    print("=" * 60)
    
    biosensor = LevamisoleBiosensor(S_max=100, K_D=25, baseline=5, noise_level=2)
    
    # Generate extended range data
    concentrations = np.logspace(-2, 3, 1000)  # 0.01 to 1000 μM
    signals = biosensor.langmuir_model(concentrations)
    
    # Find saturation levels
    saturation_levels = [0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99]
    print("Saturation Analysis:")
    print(f"{'Saturation':<12} {'Concentration (μM)':<20} {'Signal (units)':<15}")
    print("-" * 50)
    
    for level in saturation_levels:
        target_signal = level * biosensor.S_max + biosensor.baseline
        conc_at_level = biosensor.K_D * level / (1 - level)
        print(f"{int(level*100):<12}% {conc_at_level:<20.2f} {target_signal:<15.1f}")
    
    # Create saturation plot
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 2, 1)
    plt.plot(concentrations, signals, 'b-', linewidth=2, label='Langmuir Model')
    plt.axhline(y=biosensor.S_max + biosensor.baseline, color='red', linestyle='--', label='100% Saturation')
    plt.axhline(y=biosensor.S_max/2 + biosensor.baseline, color='green', linestyle='--', label='50% Saturation')
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Sensor Signal')
    plt.title('Saturation Behavior')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(2, 2, 2)
    sensitivity = biosensor.S_max * biosensor.K_D / (biosensor.K_D + concentrations)**2
    plt.plot(concentrations, sensitivity, 'purple', linewidth=2)
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Local Sensitivity')
    plt.title('Sensitivity vs Concentration')
    plt.grid(True, alpha=0.3)
    
    plt.subplot(2, 2, 3)
    saturation_percentage = (signals - biosensor.baseline) / biosensor.S_max * 100
    plt.plot(concentrations, saturation_percentage, 'orange', linewidth=2)
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Saturation (%)')
    plt.title('Saturation Percentage')
    plt.grid(True, alpha=0.3)
    
    plt.subplot(2, 2, 4)
    # Show linear vs non-linear regions
    linear_mask = concentrations < biosensor.K_D / 10
    plt.plot(concentrations[linear_mask], signals[linear_mask], 'g-', linewidth=2, label='Linear Region')
    plt.plot(concentrations[~linear_mask], signals[~linear_mask], 'r-', linewidth=2, label='Non-linear Region')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Sensor Signal')
    plt.title('Linear vs Non-linear Regions')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('saturation_analysis_example.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nSaturation analysis plot saved to 'saturation_analysis_example.png'")

def main():
    """
    Run all examples
    """
    print("LEVAMISOLE BIOSENSOR SIMULATION EXAMPLES")
    print("=" * 60)
    
    # Run different examples
    example_high_sensitivity_biosensor()
    example_low_sensitivity_biosensor()
    example_noisy_biosensor()
    compare_biosensors()
    saturation_analysis_example()
    
    print("\n" + "=" * 60)
    print("ALL EXAMPLES COMPLETED")
    print("=" * 60)
    print("Check the generated plots to see the different biosensor behaviors.")
    print("Key insights:")
    print("- Lower K_D values give higher sensitivity")
    print("- Higher noise levels reduce R² values")
    print("- Saturation occurs at concentrations >> K_D")
    print("- Linear region extends to ~K_D/10")

if __name__ == "__main__":
    main() 