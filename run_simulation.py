#!/usr/bin/env python3
"""
Comprehensive Levamisole Biosensor Simulation Runner

This script runs the complete simulation pipeline including:
1. Data generation
2. Model fitting
3. Performance analysis
4. Visualization
5. Report generation

Author: Biosensor Simulation Team
Date: 2024
"""

import numpy as np
import matplotlib.pyplot as plt
import json
import os
from datetime import datetime

# Import our custom modules
from levamisole_biosensor_simulation import LevamisoleBiosensor
from visualization import BiosensorVisualizer

def run_complete_simulation():
    """
    Run the complete biosensor simulation pipeline.
    """
    print("=" * 80)
    print("PAPER-BASED COLORIMETRIC LEVAMISOLE BIOSENSOR SIMULATION")
    print("=" * 80)
    print(f"Simulation started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Step 1: Initialize biosensor
    print("Step 1: Initializing biosensor model...")
    biosensor = LevamisoleBiosensor(S_max=100, K_D=25, baseline=5, noise_level=2)
    print(f"  - S_max: {biosensor.S_max} units")
    print(f"  - K_D: {biosensor.K_D} μM")
    print(f"  - Baseline: {biosensor.baseline} units")
    print(f"  - Noise level: {biosensor.noise_level} units")
    print()
    
    # Step 2: Generate experimental data
    print("Step 2: Generating experimental calibration data...")
    exp_concentrations = np.array([0, 0.1, 0.5, 1, 2.5, 5, 10, 25, 50, 100])
    exp_concentrations, exp_signals, noise = biosensor.generate_calibration_data(exp_concentrations)
    
    print(f"  - Tested concentrations: {exp_concentrations}")
    print(f"  - Generated signals: {exp_signals}")
    print(f"  - Added noise: {noise}")
    print()
    
    # Step 3: Fit models
    print("Step 3: Fitting mathematical models...")
    
    # Fit Langmuir model
    fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov = biosensor.fit_langmuir_model(exp_concentrations, exp_signals)
    
    # Fit linear model
    slope, intercept, r_squared, std_err = biosensor.fit_linear_model(exp_concentrations, exp_signals)
    
    fitted_params = {
        'S_max': fitted_S_max,
        'K_D': fitted_K_D,
        'baseline': fitted_baseline,
        'slope': slope,
        'intercept': intercept,
        'r_squared': r_squared
    }
    
    print(f"  - Langmuir model fitted:")
    print(f"    * S_max: {fitted_S_max:.2f} units")
    print(f"    * K_D: {fitted_K_D:.2f} μM")
    print(f"    * Baseline: {fitted_baseline:.2f} units")
    print(f"  - Linear model fitted:")
    print(f"    * Slope: {slope:.3f} units/μM")
    print(f"    * Intercept: {intercept:.2f} units")
    print(f"    * R²: {r_squared:.3f}")
    print()
    
    # Step 4: Calculate performance metrics
    print("Step 4: Calculating performance metrics...")
    metrics = biosensor.calculate_performance_metrics(exp_concentrations, exp_signals)
    
    print(f"  - Sensitivity: {metrics['sensitivity']:.3f} units/μM")
    print(f"  - Limit of Detection (LOD): {metrics['LOD']:.2f} units")
    print(f"  - Limit of Quantification (LOQ): {metrics['LOQ']:.2f} units")
    print(f"  - Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    print(f"  - Baseline: {metrics['baseline']:.2f} units")
    print(f"  - Noise (σ): {metrics['noise_std']:.2f} units")
    print()
    
    # Step 5: Analyze linearity
    print("Step 5: Analyzing linearity...")
    linearity = biosensor.analyze_linearity(exp_concentrations, exp_signals)
    
    print("  - Linearity by concentration range:")
    for range_label, data in linearity['linearity_by_range'].items():
        print(f"    * {range_label}: R² = {data['r_squared']:.3f}, Slope = {data['slope']:.3f}")
    print()
    
    # Step 6: Simulate extended range
    print("Step 6: Simulating extended concentration range...")
    sim_concentrations, sim_signals = biosensor.simulate_extended_range(1000)
    print(f"  - Extended range: 0.01 - 1000 μM")
    print(f"  - Generated {len(sim_concentrations)} data points")
    print()
    
    # Step 7: Create visualizations
    print("Step 7: Creating visualizations...")
    visualizer = BiosensorVisualizer(biosensor)
    
    # Create output directory
    output_dir = "simulation_results"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate plots
    print("  - Generating calibration curve plots...")
    visualizer.plot_calibration_curve(
        exp_concentrations, exp_signals, fitted_params,
        sim_concentrations, sim_signals,
        save_path=f"{output_dir}/calibration_curve.png"
    )
    
    print("  - Generating performance analysis plots...")
    visualizer.plot_performance_analysis(
        exp_concentrations, exp_signals, metrics, linearity, fitted_params,
        save_path=f"{output_dir}/performance_analysis.png"
    )
    
    print("  - Generating saturation analysis plots...")
    visualizer.plot_saturation_analysis(
        sim_concentrations, sim_signals, fitted_params,
        save_path=f"{output_dir}/saturation_analysis.png"
    )
    
    print("  - Generating comprehensive summary report...")
    visualizer.create_summary_report(
        exp_concentrations, exp_signals, fitted_params, metrics, linearity,
        save_path=f"{output_dir}/summary_report.png"
    )
    
    # Step 8: Save results
    print("Step 8: Saving results...")
    results = {
        'simulation_info': {
            'date': datetime.now().isoformat(),
            'biosensor_type': 'Paper-based Colorimetric Levamisole Biosensor',
            'recognition_element': 'Monoamine oxidase (MAO)',
            'platform': 'Wax-printed paper microfluidics (μPADs)'
        },
        'model_parameters': {
            'true_S_max': biosensor.S_max,
            'true_K_D': biosensor.K_D,
            'true_baseline': biosensor.baseline,
            'fitted_S_max': fitted_S_max,
            'fitted_K_D': fitted_K_D,
            'fitted_baseline': fitted_baseline,
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_squared
        },
        'experimental_data': {
            'concentrations': exp_concentrations.tolist(),
            'signals': exp_signals.tolist(),
            'noise': noise.tolist()
        },
        'performance_metrics': metrics,
        'linearity_analysis': linearity,
        'simulation_data': {
            'concentrations': sim_concentrations.tolist(),
            'signals': sim_signals.tolist()
        }
    }
    
    # Save to JSON
    with open(f"{output_dir}/simulation_results.json", 'w') as f:
        # Convert numpy arrays to lists for JSON serialization
        json_results = {}
        for key, value in results.items():
            if isinstance(value, dict):
                json_results[key] = {}
                for sub_key, sub_value in value.items():
                    if isinstance(sub_value, np.ndarray):
                        json_results[key][sub_key] = sub_value.tolist()
                    else:
                        json_results[key][sub_key] = sub_value
            else:
                json_results[key] = value
        json.dump(json_results, f, indent=2)
    
    # Save to CSV for easy analysis
    import pandas as pd
    df = pd.DataFrame({
        'Concentration_μM': exp_concentrations,
        'Signal_units': exp_signals,
        'Noise_units': noise
    })
    df.to_csv(f"{output_dir}/experimental_data.csv", index=False)
    
    print(f"  - Results saved to '{output_dir}/' directory")
    print()
    
    # Step 9: Print summary
    print("=" * 80)
    print("SIMULATION SUMMARY")
    print("=" * 80)
    print(f"Biosensor Type: Paper-based Colorimetric Levamisole Biosensor")
    print(f"Recognition Element: Monoamine oxidase (MAO)")
    print(f"Platform: Wax-printed paper microfluidics (μPADs)")
    print()
    print(f"Key Performance Metrics:")
    print(f"  - Sensitivity: {metrics['sensitivity']:.3f} units/μM")
    print(f"  - Detection Limit: {metrics['LOD']:.2f} units")
    print(f"  - Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    print(f"  - Model Fit (R²): {r_squared:.3f}")
    print()
    print(f"Model Parameters:")
    print(f"  - S_max: {fitted_S_max:.1f} units")
    print(f"  - K_D: {fitted_K_D:.1f} μM")
    print(f"  - Baseline: {fitted_baseline:.1f} units")
    print()
    print(f"Files Generated:")
    print(f"  - calibration_curve.png")
    print(f"  - performance_analysis.png")
    print(f"  - saturation_analysis.png")
    print(f"  - summary_report.png")
    print(f"  - simulation_results.json")
    print(f"  - experimental_data.csv")
    print()
    print(f"Simulation completed successfully!")
    print(f"Check the '{output_dir}/' directory for all results and visualizations.")
    print("=" * 80)
    
    return results

def analyze_saturation_behavior():
    """
    Additional analysis focusing on saturation behavior.
    """
    print("\n" + "=" * 60)
    print("SATURATION BEHAVIOR ANALYSIS")
    print("=" * 60)
    
    biosensor = LevamisoleBiosensor(S_max=100, K_D=25, baseline=5, noise_level=2)
    
    # Generate extended simulation data
    concentrations = np.logspace(-2, 3, 1000)  # 0.01 to 1000 μM
    signals = biosensor.langmuir_model(concentrations)
    
    # Find key saturation points
    max_signal = biosensor.S_max + biosensor.baseline
    kd_signal = biosensor.S_max / 2 + biosensor.baseline
    
    # Find concentrations at different saturation levels
    saturation_levels = [0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99]
    saturation_points = {}
    
    for level in saturation_levels:
        target_signal = level * biosensor.S_max + biosensor.baseline
        # Find concentration that gives this signal
        conc_at_level = biosensor.K_D * level / (1 - level)
        saturation_points[f"{int(level*100)}%"] = {
            'concentration': conc_at_level,
            'signal': target_signal
        }
    
    print("Saturation Analysis Results:")
    print(f"  - Maximum signal: {max_signal:.1f} units")
    print(f"  - K_D signal (50% saturation): {kd_signal:.1f} units")
    print()
    print("Concentration at different saturation levels:")
    for level, data in saturation_points.items():
        print(f"  - {level} saturation: {data['concentration']:.2f} μM")
    
    # Create saturation plot
    plt.figure(figsize=(12, 8))
    
    # Main saturation curve
    plt.subplot(2, 2, 1)
    plt.plot(concentrations, signals, 'b-', linewidth=2, label='Langmuir Model')
    plt.axhline(y=max_signal, color='red', linestyle='--', label='100% Saturation')
    plt.axhline(y=kd_signal, color='green', linestyle='--', label='50% Saturation')
    plt.axvline(x=biosensor.K_D, color='green', linestyle=':', alpha=0.7, label=f'K_D = {biosensor.K_D} μM')
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Sensor Signal')
    plt.title('Saturation Behavior')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Sensitivity analysis
    plt.subplot(2, 2, 2)
    sensitivity = biosensor.S_max * biosensor.K_D / (biosensor.K_D + concentrations)**2
    plt.plot(concentrations, sensitivity, 'purple', linewidth=2)
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Local Sensitivity')
    plt.title('Sensitivity vs Concentration')
    plt.grid(True, alpha=0.3)
    
    # Linear region analysis
    plt.subplot(2, 2, 3)
    linear_mask = concentrations < biosensor.K_D / 10  # Linear region
    plt.plot(concentrations[linear_mask], signals[linear_mask], 'g-', linewidth=2, label='Linear Region')
    plt.plot(concentrations[~linear_mask], signals[~linear_mask], 'r-', linewidth=2, label='Non-linear Region')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Sensor Signal')
    plt.title('Linear vs Non-linear Regions')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Saturation percentage vs concentration
    plt.subplot(2, 2, 4)
    saturation_percentage = (signals - biosensor.baseline) / biosensor.S_max * 100
    plt.plot(concentrations, saturation_percentage, 'orange', linewidth=2)
    plt.xscale('log')
    plt.xlabel('Concentration (μM)')
    plt.ylabel('Saturation (%)')
    plt.title('Saturation Percentage')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('simulation_results/saturation_behavior.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nSaturation analysis plot saved to 'simulation_results/saturation_behavior.png'")

if __name__ == "__main__":
    # Run the complete simulation
    results = run_complete_simulation()
    
    # Run additional saturation analysis
    analyze_saturation_behavior() 