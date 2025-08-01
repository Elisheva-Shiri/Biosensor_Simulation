#!/usr/bin/env python3
"""
Visualization module for Levamisole Biosensor Simulation

This module provides comprehensive plotting functions for analyzing and visualizing
the calibration curve and performance metrics of the paper-based colorimetric
levamisole biosensor.
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.gridspec import GridSpec
import pandas as pd

# Set style for better-looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class BiosensorVisualizer:
    """
    Visualization class for biosensor calibration curve analysis.
    """
    
    def __init__(self, biosensor):
        """
        Initialize visualizer with biosensor object.
        
        Parameters:
        -----------
        biosensor : LevamisoleBiosensor
            Biosensor object containing model parameters
        """
        self.biosensor = biosensor
        
    def plot_calibration_curve(self, exp_concentrations, exp_signals, 
                              fitted_params, sim_concentrations=None, 
                              sim_signals=None, save_path=None):
        """
        Plot comprehensive calibration curve with experimental and simulated data.
        
        Parameters:
        -----------
        exp_concentrations : array-like
            Experimental concentrations
        exp_signals : array-like
            Experimental signals
        fitted_params : dict
            Dictionary containing fitted parameters
        sim_concentrations : array-like, optional
            Simulated concentrations for extended range
        sim_signals : array-like, optional
            Simulated signals for extended range
        save_path : str, optional
            Path to save the plot
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Main calibration curve
        ax1.scatter(exp_concentrations, exp_signals, color='red', s=100, 
                   label='Experimental Data', zorder=5)
        
        # Plot fitted Langmuir model
        if sim_concentrations is not None and sim_signals is not None:
            ax1.plot(sim_concentrations, sim_signals, 'b-', linewidth=2, 
                    label='Langmuir Model (Fitted)', alpha=0.8)
        
        # Plot linear approximation for low concentrations
        low_conc = np.linspace(0, 10, 100)
        linear_signal = fitted_params['slope'] * low_conc + fitted_params['intercept']
        ax1.plot(low_conc, linear_signal, 'g--', linewidth=2, 
                label='Linear Approximation', alpha=0.8)
        
        # Add saturation line
        max_signal = fitted_params['S_max'] + fitted_params['baseline']
        ax1.axhline(y=max_signal, color='orange', linestyle=':', linewidth=2, 
                   label=f'Saturation ({max_signal:.1f})', alpha=0.7)
        
        # Add K_D marker
        kd_signal = fitted_params['S_max'] / 2 + fitted_params['baseline']
        ax1.axhline(y=kd_signal, color='purple', linestyle=':', linewidth=1, 
                   alpha=0.5, label=f'K_D Signal ({kd_signal:.1f})')
        ax1.axvline(x=fitted_params['K_D'], color='purple', linestyle=':', 
                   linewidth=1, alpha=0.5, label=f'K_D = {fitted_params["K_D"]:.1f} μM')
        
        ax1.set_xlabel('Levamisole Concentration (μM)', fontsize=12)
        ax1.set_ylabel('Sensor Signal (Color Intensity)', fontsize=12)
        ax1.set_title('Levamisole Biosensor Calibration Curve', fontsize=14, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        
        # Log-scale plot for better visualization of low concentrations
        ax2.scatter(exp_concentrations, exp_signals, color='red', s=100, 
                   label='Experimental Data', zorder=5)
        
        if sim_concentrations is not None and sim_signals is not None:
            ax2.plot(sim_concentrations, sim_signals, 'b-', linewidth=2, 
                    label='Langmuir Model (Fitted)', alpha=0.8)
        
        ax2.set_xscale('log')
        ax2.set_xlabel('Levamisole Concentration (μM) - Log Scale', fontsize=12)
        ax2.set_ylabel('Sensor Signal (Color Intensity)', fontsize=12)
        ax2.set_title('Calibration Curve (Log Scale)', fontsize=14, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_performance_analysis(self, exp_concentrations, exp_signals, 
                                metrics, linearity, fitted_params=None, save_path=None):
        """
        Plot performance analysis including residuals and linearity assessment.
        
        Parameters:
        -----------
        exp_concentrations : array-like
            Experimental concentrations
        exp_signals : array-like
            Experimental signals
        metrics : dict
            Performance metrics dictionary
        linearity : dict
            Linearity analysis results
        save_path : str, optional
            Path to save the plot
        """
        fig = plt.figure(figsize=(16, 12))
        gs = GridSpec(3, 3, figure=fig)
        
        # Residuals plot
        ax1 = fig.add_subplot(gs[0, :2])
        predicted_linear = metrics['sensitivity'] * exp_concentrations + metrics.get('intercept', 0)
        residuals = exp_signals - predicted_linear
        
        ax1.scatter(exp_concentrations, residuals, color='blue', s=80, alpha=0.7)
        ax1.axhline(y=0, color='red', linestyle='--', alpha=0.7)
        ax1.set_xlabel('Concentration (μM)', fontsize=12)
        ax1.set_ylabel('Residuals', fontsize=12)
        ax1.set_title('Residuals vs Concentration', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        # Performance metrics summary
        ax2 = fig.add_subplot(gs[0, 2])
        ax2.axis('off')
        
        metrics_text = f"""
        Performance Metrics:
        
        Sensitivity: {metrics['sensitivity']:.3f} units/μM
        R-squared: {metrics['r_squared']:.3f}
        LOD: {metrics['LOD']:.2f} units
        LOQ: {metrics['LOQ']:.2f} units
        Dynamic Range: {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM
        Baseline: {metrics['baseline']:.2f} units
        Noise (σ): {metrics['noise_std']:.2f} units
        """
        
        ax2.text(0.1, 0.9, metrics_text, transform=ax2.transAxes, 
                fontsize=10, verticalalignment='top', 
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
        
        # Linearity analysis by concentration range
        ax3 = fig.add_subplot(gs[1, :])
        ranges = list(linearity['linearity_by_range'].keys())
        r_squared_values = [linearity['linearity_by_range'][r]['r_squared'] for r in ranges]
        slopes = [linearity['linearity_by_range'][r]['slope'] for r in ranges]
        
        x_pos = np.arange(len(ranges))
        width = 0.35
        
        ax3_twin = ax3.twinx()
        bars1 = ax3.bar(x_pos - width/2, r_squared_values, width, label='R²', color='skyblue')
        bars2 = ax3_twin.bar(x_pos + width/2, slopes, width, label='Slope', color='lightcoral')
        
        ax3.set_xlabel('Concentration Range', fontsize=12)
        ax3.set_ylabel('R-squared', fontsize=12, color='skyblue')
        ax3_twin.set_ylabel('Slope (units/μM)', fontsize=12, color='lightcoral')
        ax3.set_title('Linearity Analysis by Concentration Range', fontsize=14, fontweight='bold')
        ax3.set_xticks(x_pos)
        ax3.set_xticklabels(ranges, rotation=45)
        ax3.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar, value in zip(bars1, r_squared_values):
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{value:.3f}', ha='center', va='bottom', fontsize=9)
        
        for bar, value in zip(bars2, slopes):
            height = bar.get_height()
            ax3_twin.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                         f'{value:.2f}', ha='center', va='bottom', fontsize=9)
        
        # Model comparison
        ax4 = fig.add_subplot(gs[2, :])
        
        # Generate smooth curves for comparison
        conc_smooth = np.linspace(0, max(exp_concentrations), 1000)
        
        # We need to get fitted parameters from the biosensor or pass them as parameter
        # For now, use the metrics to create a simple linear model
        linear_signal = metrics['sensitivity'] * conc_smooth + metrics.get('intercept', 0)
        
        # Create a simple Langmuir-like curve using the biosensor model
        langmuir_signal = self.biosensor.langmuir_model(conc_smooth)
        
        ax4.plot(conc_smooth, langmuir_signal, 'b-', linewidth=3, 
                label='Langmuir Model', alpha=0.8)
        ax4.plot(conc_smooth, linear_signal, 'r--', linewidth=2, 
                label='Linear Model', alpha=0.8)
        ax4.scatter(exp_concentrations, exp_signals, color='green', s=100, 
                   label='Experimental Data', zorder=5)
        
        ax4.set_xlabel('Concentration (μM)', fontsize=12)
        ax4.set_ylabel('Sensor Signal', fontsize=12)
        ax4.set_title('Model Comparison: Langmuir vs Linear', fontsize=14, fontweight='bold')
        ax4.legend(fontsize=11)
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_saturation_analysis(self, sim_concentrations, sim_signals, 
                               fitted_params, save_path=None):
        """
        Plot saturation analysis showing where the sensor response plateaus.
        
        Parameters:
        -----------
        sim_concentrations : array-like
            Simulated concentrations
        sim_signals : array-like
            Simulated signals
        fitted_params : dict
            Fitted parameters dictionary
        save_path : str, optional
            Path to save the plot
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Saturation curve
        ax1.plot(sim_concentrations, sim_signals, 'b-', linewidth=2, 
                label='Langmuir Model')
        
        # Mark key points
        max_signal = fitted_params['S_max'] + fitted_params['baseline']
        kd_signal = fitted_params['S_max'] / 2 + fitted_params['baseline']
        
        # Find concentration at 90% saturation
        saturation_90 = 0.9 * fitted_params['S_max'] + fitted_params['baseline']
        conc_90 = fitted_params['K_D'] * 9  # At 90% saturation, [C] = 9*K_D
        
        ax1.axhline(y=max_signal, color='red', linestyle='--', 
                   label=f'100% Saturation ({max_signal:.1f})')
        ax1.axhline(y=saturation_90, color='orange', linestyle='--', 
                   label=f'90% Saturation ({saturation_90:.1f})')
        ax1.axhline(y=kd_signal, color='green', linestyle='--', 
                   label=f'50% Saturation ({kd_signal:.1f})')
        
        ax1.axvline(x=fitted_params['K_D'], color='green', linestyle=':', alpha=0.7)
        ax1.axvline(x=conc_90, color='orange', linestyle=':', alpha=0.7)
        
        ax1.set_xlabel('Concentration (μM)', fontsize=12)
        ax1.set_ylabel('Sensor Signal', fontsize=12)
        ax1.set_title('Saturation Analysis', fontsize=14, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        
        # Sensitivity vs concentration
        # Calculate local sensitivity (derivative)
        sensitivity = fitted_params['S_max'] * fitted_params['K_D'] / (fitted_params['K_D'] + sim_concentrations)**2
        
        ax2.plot(sim_concentrations, sensitivity, 'purple', linewidth=2, 
                label='Local Sensitivity')
        
        # Mark maximum sensitivity
        max_sensitivity = fitted_params['S_max'] / fitted_params['K_D']
        ax2.axhline(y=max_sensitivity, color='red', linestyle='--', 
                   label=f'Max Sensitivity ({max_sensitivity:.3f})')
        
        ax2.set_xscale('log')
        ax2.set_xlabel('Concentration (μM) - Log Scale', fontsize=12)
        ax2.set_ylabel('Local Sensitivity (units/μM)', fontsize=12)
        ax2.set_title('Sensitivity vs Concentration', fontsize=14, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def create_summary_report(self, exp_concentrations, exp_signals, 
                            fitted_params, metrics, linearity, save_path=None):
        """
        Create a comprehensive summary report with all plots.
        
        Parameters:
        -----------
        exp_concentrations : array-like
            Experimental concentrations
        exp_signals : array-like
            Experimental signals
        fitted_params : dict
            Fitted parameters
        metrics : dict
            Performance metrics
        linearity : dict
            Linearity analysis
        save_path : str, optional
            Path to save the report
        """
        fig = plt.figure(figsize=(20, 16))
        gs = GridSpec(4, 3, figure=fig)
        
        # Title
        fig.suptitle('Levamisole Biosensor Calibration Analysis Report', 
                    fontsize=20, fontweight='bold', y=0.98)
        
        # 1. Main calibration curve
        ax1 = fig.add_subplot(gs[0, :2])
        ax1.scatter(exp_concentrations, exp_signals, color='red', s=100, 
                   label='Experimental Data', zorder=5)
        
        # Add fitted curve
        conc_smooth = np.linspace(0, max(exp_concentrations), 1000)
        fitted_signal = (fitted_params['S_max'] * conc_smooth / 
                        (fitted_params['K_D'] + conc_smooth) + fitted_params['baseline'])
        ax1.plot(conc_smooth, fitted_signal, 'b-', linewidth=2, 
                label='Fitted Langmuir Model')
        
        ax1.set_xlabel('Concentration (μM)', fontsize=12)
        ax1.set_ylabel('Sensor Signal', fontsize=12)
        ax1.set_title('Calibration Curve', fontsize=14, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        
        # 2. Performance summary
        ax2 = fig.add_subplot(gs[0, 2])
        ax2.axis('off')
        
        summary_text = f"""
        Model Parameters:
        S_max = {fitted_params['S_max']:.1f} units
        K_D = {fitted_params['K_D']:.1f} μM
        Baseline = {fitted_params['baseline']:.1f} units
        
        Performance Metrics:
        Sensitivity = {metrics['sensitivity']:.3f} units/μM
        R² = {metrics['r_squared']:.3f}
        LOD = {metrics['LOD']:.2f} units
        LOQ = {metrics['LOQ']:.2f} units
        Dynamic Range = {metrics['dynamic_range'][0]:.1f} - {metrics['dynamic_range'][1]:.1f} μM
        """
        
        ax2.text(0.05, 0.95, summary_text, transform=ax2.transAxes, 
                fontsize=11, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
        
        # 3. Residuals
        ax3 = fig.add_subplot(gs[1, 0])
        predicted = fitted_params['slope'] * exp_concentrations + fitted_params['intercept']
        residuals = exp_signals - predicted
        
        ax3.scatter(exp_concentrations, residuals, color='blue', s=80)
        ax3.axhline(y=0, color='red', linestyle='--')
        ax3.set_xlabel('Concentration (μM)', fontsize=10)
        ax3.set_ylabel('Residuals', fontsize=10)
        ax3.set_title('Residuals', fontsize=12, fontweight='bold')
        ax3.grid(True, alpha=0.3)
        
        # 4. Linearity analysis
        ax4 = fig.add_subplot(gs[1, 1])
        ranges = list(linearity['linearity_by_range'].keys())
        r_squared_values = [linearity['linearity_by_range'][r]['r_squared'] for r in ranges]
        
        bars = ax4.bar(range(len(ranges)), r_squared_values, color='skyblue')
        ax4.set_xticks(range(len(ranges)))
        ax4.set_xticklabels(ranges, rotation=45, fontsize=9)
        ax4.set_ylabel('R²', fontsize=10)
        ax4.set_title('Linearity by Range', fontsize=12, fontweight='bold')
        ax4.grid(True, alpha=0.3)
        
        # 5. Log-scale calibration
        ax5 = fig.add_subplot(gs[1, 2])
        ax5.scatter(exp_concentrations, exp_signals, color='red', s=100)
        ax5.plot(conc_smooth, fitted_signal, 'b-', linewidth=2)
        ax5.set_xscale('log')
        ax5.set_xlabel('Concentration (μM)', fontsize=10)
        ax5.set_ylabel('Sensor Signal', fontsize=10)
        ax5.set_title('Log-Scale Calibration', fontsize=12, fontweight='bold')
        ax5.grid(True, alpha=0.3)
        
        # 6. Sensitivity analysis
        ax6 = fig.add_subplot(gs[2, :])
        sensitivity = fitted_params['S_max'] * fitted_params['K_D'] / (fitted_params['K_D'] + conc_smooth)**2
        ax6.plot(conc_smooth, sensitivity, 'purple', linewidth=2)
        ax6.set_xscale('log')
        ax6.set_xlabel('Concentration (μM)', fontsize=12)
        ax6.set_ylabel('Local Sensitivity', fontsize=12)
        ax6.set_title('Sensitivity vs Concentration', fontsize=14, fontweight='bold')
        ax6.grid(True, alpha=0.3)
        
        # 7. Model comparison
        ax7 = fig.add_subplot(gs[3, :])
        linear_signal = metrics['sensitivity'] * conc_smooth + metrics.get('intercept', 0)
        
        ax7.plot(conc_smooth, fitted_signal, 'b-', linewidth=3, label='Langmuir Model')
        ax7.plot(conc_smooth, linear_signal, 'r--', linewidth=2, label='Linear Model')
        ax7.scatter(exp_concentrations, exp_signals, color='green', s=100, label='Experimental Data')
        
        ax7.set_xlabel('Concentration (μM)', fontsize=12)
        ax7.set_ylabel('Sensor Signal', fontsize=12)
        ax7.set_title('Model Comparison', fontsize=14, fontweight='bold')
        ax7.legend(fontsize=11)
        ax7.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()

def main():
    """
    Example usage of the visualization module.
    """
    # This would typically be called from the main simulation script
    print("Visualization module loaded successfully!")
    print("Use this module to create comprehensive plots of biosensor calibration data.")

if __name__ == "__main__":
    main() 