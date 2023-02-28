#! /usr/bin/env python

# Python imports
import sys
import os

# Module imports
import numpy as np
import pandas

# Local imports
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_PATH)
import visvasc

# Defines a simple function that takes a spatial and temporal argument
# along with other keyword arguments
def foobar(x, t, a=2, b=3):
    return a * np.sin(x + 2 * np.pi * t / b)

# Defines a list for the function input arguments
input_dict_list = [
    {
        "name" : "Amplitude",   # Name to be displayed on the web app.
        "id" : "a",             # Internal id and keyword argument for the function (foobar).
        "value" : 1,            # Initial value.
        "type" : "number",      # Used by Dash to determine the input type.
    },
    {
        "name" : "Period",
        "id" : "b",
        "value" : 2,
        "type" : "number",
    },
]

vessel_locs = {     # Vessel locations can be selected from a drop-down menu
        "Vessel 1" : [0, np.pi, 1000],          # [Start, End, Number of Steps]
        "Vessel 2" : [np.pi, 3 * np.pi, 1000],  # Number of steps are optional.
}

site = visvasc.site.Site(
        input_dict_list,    # List of function inputs (each input has it's own dictionary).
        foobar,             # Function to plot.
        vessel_locs,        # Vessel locations to select.
        t_max=10,           # Evaluates function from 0 to t_max.
)

# Runs the server with the default arguments - same as site.run()
site.run(host="127.0.0.1", port="8050", debug=False)
