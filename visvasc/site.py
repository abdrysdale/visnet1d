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

app = Dash(__name__)

# Simple  function
def foobar(x, t, a=2, b=3):
    A = a * np.random.rand(1) - 0.5
    B = b * np.random.rand(1) - 0.5
    return A * np.sin(x) + B * np.cos(t)

@app.callback(
    Output('slider-x-label', 'children'),
    Input('slider-x', 'value')
)
def update_slider(value):
    return 'x = {}'.format(value)

@app.callback(
    Output('graph-x', 'figure'),
    Input('slider-x', 'value'),
)
def get_figure(value):
    t = np.linspace(0, 2*np.pi, 100)
    y = foobar(value, t)
    df = pd.DataFrame({
        "Time (s)" : t,
        "Predicted" : y,
    })
    fig = px.line(df, x="Time (s)", y="Predicted", title="Output")
    return fig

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

app.layout = html.Div([
    visvasc.layout.inputs_from_dict_list(input_dict_list, style={'padding':10, 'flex':1}),
    html.Div([
        html.Div(
            children=[
                html.Label('Slider'),
                dcc.Slider(
                    min=0, 
                    max=2 * np.pi, 
                    value=0,
                    vertical=False,
                    id="slider-x",
                ),
                html.Div(id="slider-x-label"),
            ],
        ),
        html.Div(
            children=[
                html.H1(
                    children='Simple plot',
                    style={
                        'textAlign': 'center',
                    },
                ),
                dcc.Graph( id='graph-x'),
            ],
        ),
    ],
    style={'padding':10, 'flex':1},
    ),
], 
style={'display': 'flex', 'flex-direction': 'row'},
)


if __name__ == "__main__":
    app.run_server(debug=True)
