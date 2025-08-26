import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')


    # Create scatter plot
    X = pd.Series(df['Year'])
    y = pd.Series(df['CSIRO Adjusted Sea Level'])
    fig, ax = plt.subplots(figsize=(10,6))
    plt.scatter(X, y, label='original data')
    


    # Create first line of best fit
    years_extended = pd.Series(range(X.min(), 2051))
    slope, intercept, _, _, _ = linregress(X, y)
    plt.plot(years_extended, slope*years_extended + intercept, 'r', label='fitted line')

    # Create second line of best fit
    X = pd.Series(df[df['Year'] >= 2000]['Year'])
    y = pd.Series(df[df['Year'] >= 2000]['CSIRO Adjusted Sea Level'])
    slope, intercept, _, _, _ = linregress(X, y)
    years_extended = pd.Series(range(X.min(), 2051))
    plt.plot(years_extended, slope*years_extended + intercept, 'k', label='fitted line')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

draw_plot()