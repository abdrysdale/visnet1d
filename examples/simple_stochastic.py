"""An example script showing the use of a custom plot for a stochastic function"""
#! /usr/bin/env python

# Python imports
import sys
import os

# Module imports
import numpy as np
import plotly.express as px
import pandas as pd

# Local imports
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
import visvasc

# Sets pandas plotting backend
pd.options.plotting.backend = "plotly"

# Defines a simple stochastic function
def foobar(x, t, **kwargs):     # pylint: disable=invalid-name
    """An example stochastic function"""

    # Gets keyword arguments
    a_mean = kwargs.get('a_mean', 1)
    a_stdev = kwargs.get('a_stdev', 1)
    b_mean = kwargs.get('b_mean', 2)
    b_stdev = kwargs.get('b_stdev', 2)
    c_mean = kwargs.get('c_mean', 3)
    c_stdev = kwargs.get('c_stdev', 3)

    # Gets a, b and c from a normal distribution
    rng = np.random.default_rng()
    a = rng.normal(loc=a_mean, scale=a_stdev)   # pylint: disable=invalid-name
    b = rng.normal(loc=b_mean, scale=b_stdev)   # pylint: disable=invalid-name
    c = rng.normal(loc=c_mean, scale=c_stdev)   # pylint: disable=invalid-name

    return a * np.sin(2 * np.pi * x / b + 2 * np.pi * t / c)

# Defines a wrapper function
def dist_foobar(x, t, num_iter=200, **kwargs):  # pylint: disable=invalid-name
    """Wrapper function that gets a distribution of results from foobar """

    if isinstance(x, np.ndarray):
        output_shape = [x.size, num_iter]
    else:   # Lazily assumes that if x isn't an array then t must be <- fine for an example?
        output_shape = [t.size, num_iter]

    y_dist = np.zeros(output_shape)
    for i in range(num_iter):
        y_dist[:, i] = foobar(x, t, **kwargs)

    y_mean = np.mean(y_dist, axis=1)
    y_stdev = np.std(y_dist, axis=1)

    return y_mean, y_stdev


# Defines a function for plotting x
def plot_x(site):
    """ Plots the graph with fixed x """

    t = np.linspace(0, site.t_max, 100)     # pylint: disable=invalid-name
    y_mean, y_stdev = site.function(site.x, t, **site.function_kwargs) 
    data = pd.DataFrame({
        "Time (s)" : t,
        "Predicted" : y_mean,
        "+Stdev" : y_mean + y_stdev,
        "-Stdev" : y_mean - y_stdev,
    })
    fig = data.plot(
        x="Time (s)", y=["Predicted", "-Stdev", "+Stdev"], title="Fixed x",
    )
    return fig


# Defines a function for plotting t
def plot_t(site):
    """A function for plotting the static t graph"""

    x = np.linspace(*site.vessel_locs[site.vessel_key])         # pylint: disable=invalid-name
    y_mean, y_stdev = site.function(x, site.t, **site.function_kwargs)
    x_rel = np.linspace(
        *visvasc.site.get_relative_x(*site.vessel_locs[site.vessel_key][:2]),
        len(x),
    )
    data = pd.DataFrame({
        "Axial position (cm)" : x_rel,
        "Predicted" : y_mean,
        "+Stdev" : y_mean + y_stdev,
        "-Stdev" : y_mean - y_stdev,
    })
    fig = data.plot(
        x="Axial position (cm)", y=["Predicted", "-Stdev", "+Stdev"], title="Fixed x",
    )
    return fig


# Lists the inputs for the function
input_dict_list = [
    {
        "name" : "Number of Samples",   # Name to be displayed on the web app.
        "id" : "num_iter",              # Internal id and keyword argument for the function (dist_foobar).
        "value" : 1000,                 # Initial value.
        "type" : "number",              # Used by Dash to determine the input type.
    },
    {
        "name" : "Amplitude Mean",
        "id" : "a_mean",
        "value" : 1,
        "type" : "number",
    },
    {
        "name" : "Amplitude Stdev",
        "id" : "a_stdev",
        "value" : .1,
        "type" : "number",
    },
    {
        "name" : "x Period Mean",
        "id" : "b_mean",
        "value" : 2,
        "type" : "number",
    },
    {
        "name" : "x Period Stdev",
        "id" : "b_stdev",
        "value" : .2,
        "type" : "number",
    },
    {
        "name" : "t Period Mean",
        "id" : "c_mean",
        "value" : 3,
        "type" : "number",
    },
    {
        "name" : "t Period Stdev",
        "id" : "c_stdev",
        "value" : .3,
        "type" : "number",
    },
]

vessel_locs = {     # Vessel locations can be selected from a drop-down menu
        "Vessel 1" : [0, np.pi, 1000],          # [Start, End, Number of Steps]
        "Vessel 2" : [np.pi, 3 * np.pi, 1000],  # Number of steps are optional.
        "Vessel 3" : [3 * np.pi, 7 * np.pi, 1000],
}

site = visvasc.site.Site(
        input_dict_list,    # List of function inputs (each input has it's own dictionary).
        dist_foobar,        # Function to plot.
        vessel_locs,        # Vessel locations to select.
        t_max=10,           # Evaluates function from 0 to t_max.
        x_plot=plot_x,      # Function for plotting with static x.
        t_plot=plot_t,      # Function for plotting with static t.
)

# Runs the server with the default arguments - same as site.run()
site.run(host="127.0.0.1", port="8050", debug=False)
