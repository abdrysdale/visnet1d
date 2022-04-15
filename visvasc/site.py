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
        )
        def _get_figure(value):
            t = np.linspace(0, 2*np.pi, 100)
            y = self.function(value, t)
            df = pd.DataFrame({
                "Time (s)" : t,
                "Predicted" : y,
            })
            fig = px.line(df, x="Time (s)", y="Predicted", title="Output")
            return fig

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
        A = a * np.random.rand(1) - 0.5
        B = b * np.random.rand(1) - 0.5
        return A * np.sin(x) + B * np.cos(t)

    site = Site(input_dict_list, foobar)
    site.app.run_server(debug=True)
