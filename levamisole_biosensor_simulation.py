#!/usr/bin/env python3
"""
Paper-based Colorimetric Levamisole Biosensor Simulation

This script simulates the calibration curve and dose-response behavior of a 
paper-based, colorimetric, portable levamisole biosensor using monoamine 
oxidase (MAO) as the biological recognition element.

Author: Biosensor Simulation Team
Date: 2024
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy import stats
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

class LevamisoleBiosensor:
    """
    Simulates a paper-based colorimetric levamisole biosensor using MAO inhibition.
    """
    
    def __init__(self, S_max=100, K_D=25, baseline=5, noise_level=2):
        """
        Initialize the biosensor with model parameters.
        
        Parameters:
        -----------
        S_max : float
            Maximum signal at saturation (arbitrary units)
        K_D : float
            Dissociation constant (μM) - concentration at half-maximum response
        baseline : float
            Baseline signal in the absence of analyte
        noise_level : float
            Standard deviation of measurement noise
        """
        self.S_max = S_max
        self.K_D = K_D
        self.baseline = baseline
        self.noise_level = noise_level
        
    def langmuir_model(self, concentration):
        """
        Langmuir adsorption isotherm model.
        
        Parameters:
        -----------
        concentration : array-like
            Levamisole concentration (μM)
            
        Returns:
        --------
        array-like
            Sensor signal (color intensity)
        """
        return self.S_max * concentration / (self.K_D + concentration) + self.baseline
    
    def linear_approximation(self, concentration):
        """
        Linear approximation for low concentrations.
        
        Parameters:
        -----------
        concentration : array-like
            Levamisole concentration (μM)
            
        Returns:
        --------
        array-like
            Linear approximation of sensor signal
        """
        sensitivity = self.S_max / self.K_D
        return sensitivity * concentration + self.baseline
    
    def generate_calibration_data(self, concentrations, add_noise=True):
        """
        Generate synthetic calibration data.
        
        Parameters:
        -----------
        concentrations : array-like
            Levamisole concentrations to test (μM)
        add_noise : bool
            Whether to add measurement noise
            
        Returns:
        --------
        tuple
            (concentrations, signals, noise)
        """
        # Generate true signals using Langmuir model
        true_signals = self.langmuir_model(concentrations)
        
        if add_noise:
            # Add Gaussian noise
            noise = np.random.normal(0, self.noise_level, len(concentrations))
            signals = true_signals + noise
        else:
            signals = true_signals
            noise = np.zeros_like(signals)
            
        return concentrations, signals, noise
    
    def fit_langmuir_model(self, concentrations, signals):
        """
        Fit Langmuir model to experimental data.
        
        Parameters:
        -----------
        concentrations : array-like
            Experimental concentrations
        signals : array-like
            Experimental signals
            
        Returns:
        --------
        tuple
            (fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov)
        """
        def langmuir_func(x, S_max, K_D, baseline):
            return S_max * x / (K_D + x) + baseline
        
        # Initial parameter guesses
        p0 = [self.S_max, self.K_D, self.baseline]
        
        # Fit the model
        popt, pcov = curve_fit(langmuir_func, concentrations, signals, p0=p0)
        
        fitted_S_max, fitted_K_D, fitted_baseline = popt
        
        return fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov
    
    def fit_linear_model(self, concentrations, signals):
        """
        Fit linear model to experimental data.
        
        Parameters:
        -----------
        concentrations : array-like
            Experimental concentrations
        signals : array-like
            Experimental signals
            
        Returns:
        --------
        tuple
            (slope, intercept, r_squared, std_err)
        """
        slope, intercept, r_value, p_value, std_err = stats.linregress(concentrations, signals)
        r_squared = r_value**2
        
        return slope, intercept, r_squared, std_err
    
    def calculate_performance_metrics(self, concentrations, signals):
        """
        Calculate key performance metrics.
        
        Parameters:
        -----------
        concentrations : array-like
            Experimental concentrations
        signals : array-like
            Experimental signals
            
        Returns:
        --------
        dict
            Dictionary containing performance metrics
        """
        # Calculate baseline and noise
        baseline = np.mean(signals[concentrations == 0]) if 0 in concentrations else np.min(signals)
        noise_std = np.std(signals[concentrations == 0]) if 0 in concentrations else np.std(signals[:3])
        
        # Limit of Detection (3σ above baseline)
        LOD = 3 * noise_std
        
        # Limit of Quantification (10σ above baseline)
        LOQ = 10 * noise_std
        
        # Dynamic range (concentration range with measurable response)
        measurable_signals = signals[signals > (baseline + LOD)]
        measurable_concentrations = concentrations[signals > (baseline + LOD)]
        
        if len(measurable_concentrations) > 0:
            dynamic_range = (np.min(measurable_concentrations), np.max(measurable_concentrations))
        else:
            dynamic_range = (0, 0)
        
        # Sensitivity (slope of linear region)
        slope, intercept, r_squared, std_err = self.fit_linear_model(concentrations, signals)
        
        return {
            'baseline': baseline,
            'noise_std': noise_std,
            'LOD': LOD,
            'LOQ': LOQ,
            'dynamic_range': dynamic_range,
            'sensitivity': slope,
            'r_squared': r_squared,
            'std_err': std_err
        }
    
    def simulate_extended_range(self, max_concentration=1000):
        """
        Simulate sensor response across extended concentration range.
        
        Parameters:
        -----------
        max_concentration : float
            Maximum concentration to simulate (μM)
            
        Returns:
        --------
        tuple
            (concentrations, signals)
        """
        # Generate extended concentration range
        concentrations = np.logspace(-2, np.log10(max_concentration), 1000)
        
        # Generate signals
        signals = self.langmuir_model(concentrations)
        
        return concentrations, signals
    
    def analyze_linearity(self, concentrations, signals):
        """
        Analyze linearity of the sensor response.
        
        Parameters:
        -----------
        concentrations : array-like
            Experimental concentrations
        signals : array-like
            Experimental signals
            
        Returns:
        --------
        dict
            Linearity analysis results
        """
        # Fit linear model
        slope, intercept, r_squared, std_err = self.fit_linear_model(concentrations, signals)
        
        # Calculate residuals
        predicted_linear = slope * concentrations + intercept
        residuals = signals - predicted_linear
        
        # Calculate R-squared for different concentration ranges
        linearity_analysis = {}
        
        # Test different concentration ranges
        concentration_ranges = [
            (0, 5, "Low (0-5 μM)"),
            (0, 10, "Medium (0-10 μM)"),
            (0, 25, "High (0-25 μM)"),
            (0, 50, "Full (0-50 μM)")
        ]
        
        for min_conc, max_conc, label in concentration_ranges:
            mask = (concentrations >= min_conc) & (concentrations <= max_conc)
            if np.sum(mask) > 2:
                conc_subset = concentrations[mask]
                sig_subset = signals[mask]
                slope_sub, intercept_sub, r_sq_sub, _ = self.fit_linear_model(conc_subset, sig_subset)
                linearity_analysis[label] = {
                    'r_squared': r_sq_sub,
                    'slope': slope_sub,
                    'concentration_range': (min_conc, max_conc)
                }
        
        return {
            'overall_r_squared': r_squared,
            'overall_slope': slope,
            'residuals': residuals,
            'linearity_by_range': linearity_analysis
        }

def main():
    """
    Main simulation function.
    """
    print("Paper-based Colorimetric Levamisole Biosensor Simulation")
    print("=" * 60)
    
    # Initialize biosensor
    biosensor = LevamisoleBiosensor(S_max=100, K_D=25, baseline=5, noise_level=2)
    
    # Generate experimental data
    print("\n1. Generating experimental calibration data...")
    exp_concentrations = np.array([0, 0.1, 0.5, 1, 2.5, 5, 10, 25, 50, 100])
    exp_concentrations, exp_signals, noise = biosensor.generate_calibration_data(exp_concentrations)
    
    # Fit models
    print("2. Fitting Langmuir model to experimental data...")
    fitted_S_max, fitted_K_D, fitted_baseline, popt, pcov = biosensor.fit_langmuir_model(exp_concentrations, exp_signals)
    
    print("3. Fitting linear model to experimental data...")
    slope, intercept, r_squared, std_err = biosensor.fit_linear_model(exp_concentrations, exp_signals)
    
    # Calculate performance metrics
    print("4. Calculating performance metrics...")
    metrics = biosensor.calculate_performance_metrics(exp_concentrations, exp_signals)
    
    # Analyze linearity
    print("5. Analyzing linearity...")
    linearity = biosensor.analyze_linearity(exp_concentrations, exp_signals)
    
    # Simulate extended range
    print("6. Simulating extended concentration range...")
    sim_concentrations, sim_signals = biosensor.simulate_extended_range(1000)
    
    # Print results
    print("\n" + "=" * 60)
    print("SIMULATION RESULTS")
    print("=" * 60)
    
    print(f"\nModel Parameters:")
    print(f"  True S_max: {biosensor.S_max:.1f}")
    print(f"  Fitted S_max: {fitted_S_max:.1f}")
    print(f"  True K_D: {biosensor.K_D:.1f} μM")
    print(f"  Fitted K_D: {fitted_K_D:.1f} μM")
    print(f"  True baseline: {biosensor.baseline:.1f}")
    print(f"  Fitted baseline: {fitted_baseline:.1f}")
    
    print(f"\nPerformance Metrics:")
    print(f"  Sensitivity (slope): {metrics['sensitivity']:.3f} units/μM")
    print(f"  R-squared: {metrics['r_squared']:.3f}")
    print(f"  Limit of Detection (LOD): {metrics['LOD']:.2f} units")
    print(f"  Limit of Quantification (LOQ): {metrics['LOQ']:.2f} units")
    print(f"  Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM")
    
    print(f"\nLinearity Analysis:")
    for range_label, data in linearity['linearity_by_range'].items():
        print(f"  {range_label}: R² = {data['r_squared']:.3f}, Slope = {data['slope']:.3f}")
    
    # Save results
    results = {
        'experimental_data': {
            'concentrations': exp_concentrations,
            'signals': exp_signals,
            'noise': noise
        },
        'fitted_parameters': {
            'S_max': fitted_S_max,
            'K_D': fitted_K_D,
            'baseline': fitted_baseline,
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_squared
        },
        'performance_metrics': metrics,
        'linearity_analysis': linearity,
        'simulation_data': {
            'concentrations': sim_concentrations,
            'signals': sim_signals
        }
    }
    
    # Save to file
    import json
    with open('biosensor_simulation_results.json', 'w') as f:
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
    
    print(f"\nResults saved to 'biosensor_simulation_results.json'")
    
    return results

if __name__ == "__main__":
    results = main() 