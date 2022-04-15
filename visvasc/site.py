#! /usr/bin/env python

# Python imports
import sys
import os

# Module imports
import numpy as np
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# Local imports
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_PATH)
import visvasc

class Site:

    def __init__(self, input_dict_list, function):
        """ Initialises a site to visualise a vasculature network.

        Args:
            input_list (list) : A list of dictionaries where each dictionary has the fields:
                name (str) : Name of variable to be displayed to site.
                id (str) : Name to be passed to the function (also used as ID).
                value (object) : Default value to be displayed to site.
                type (str) : Type of the value.

            function (object) : A function that takes a set of kwarg arguments and produces an
                output.
        """

        self.app = Dash(__name__)
        self.input_dict_list = input_dict_list
        self.function = function

        self.function_kwargs = self.get_kwargs(input_dict_list)

        self.app.layout = html.Div([
            visvasc.layout.inputs_from_dict_list(
                input_dict_list, style={'padding':10, 'flex':1}
            ),
            html.Div([
                html.Div([
                    html.Label('Slider'),
                    dcc.Slider(
                        min=0, 
                        max=2 * np.pi, 
                        value=0,
                        vertical=False,
                        id="slider-x",
                    ),
                    html.Div(id="slider-x-label"),
                ]),
                html.Div([
                    html.H1(
                        children='Simple plot',
                        style={
                            'textAlign': 'center',
                        },
                    ),
                    dcc.Graph( id='graph-x'),
                ]),
            ], style={'padding':10, 'flex':1}),
        ], style={'display': 'flex', 'flex-direction': 'row'})

        inputs = [Input(item["id"], 'value') for item in input_dict_list]
        input_kwarg_keys = [item["id"] for item in input_dict_list]

        ### Callback functions ###
        @self.app.callback(
            Output('slider-x-label', 'children'),
            Input('slider-x', 'value')
        )
        def _update_slider(value):
            return 'x = {}'.format(value)

        @self.app.callback(
            Output('graph-x', 'figure'),
            Input('slider-x', 'value'),
            *inputs,
        )
        def _get_figure(x, *input_kwarg_values):
            """Plots the figure with up to date values"""

            # Updates internal function_kwargs
            self.update_kwargs(input_kwarg_keys, input_kwarg_values) 

            t = np.linspace(0, 2*np.pi, 100)
            y = self.function(x, t, **self.function_kwargs)
            df = pd.DataFrame({
                "Time (s)" : t,
                "Predicted" : y,
            })
            fig = px.line(df, x="Time (s)", y="Predicted", title="Output")
            return fig

    def get_kwargs(self, input_dict_list):
        """Gets a dict of kwarg from a list of dictionaries

        Args:
            input_dict_list (list) : A list of dictionaries with the format "id" : "value".

        Returns:
            kwarg_dict (dict) : A dictionary of kwarg pairs.
        """

        kwarg_dict = {}
        for item in input_dict_list:
            key, value = item["id"], item["value"]
            kwarg_dict[key] = value

        return kwarg_dict

    def update_kwargs(self, keys, values):
        """Updates the function kwargs dictionary

        Also updates internal property `self.function_kwargs`.

        Args:
            keys (list) : A list of function key word arguments.
            values (list) : A list of associated values.
                Expected to be in the same order as keys.

        Returns:
            function_kwargs (dict) : A dictionary of kwarg pairs.
        """

        function_kwargs = {}
        for i, key in enumerate(keys):
           function_kwargs[key] = values[i] 

        self.function_kwargs = function_kwargs

        return function_kwargs

if __name__ == "__main__":

    input_dict_list = [
        {
            "name" : "Sine coef",
            "id" : "a",
            "value" : 1,
            "type" : "number",
        },
        {
            "name" : "Cosine coef",
            "id" : "b",
            "value" : 2,
            "type" : "number",
        },
    ]

    # Simple  function
    def foobar(x, t, a=2, b=3):
        return a * np.sin(x) + b * np.cos(t)

    site = Site(input_dict_list, foobar)
    site.app.run_server(debug=True)
