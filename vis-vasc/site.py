#! /usr/bin/env python

# Module imports
import numpy as np
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

app = Dash(__name__)

# Simple  function
def foobar(x, t, a=2, b=3):
    A = a * np.random.rand(1) - 0.5
    B = b * np.random.rand(1) - 0.5
    return A * np.sin(x) + B * np.cos(t)

def inputs_from_dict_list(input_list, style=None):
    """Gets an input layout from a list of dictionary

    Args: 
        input_list (list) : A list of dictionaries where each dictionary has the fields:
            name (str) : Name of variable to be displayed to site.
            id (str) : Name to be passed to the function (also used as ID).
            value (object) : Default value to be displayed to site.
            type (str) : Type of the value.
        style (dict) : The default style for the dash.html.Div object.
            Default to None.

    Returns:
        input_layout (Dash html object) : A Dash html div object.
    """

    input_fields = []
    for dict_item in input_list:
        field = html.Div([
            f"{dict_item['name']}: ",
            dcc.Input(id=dict_item["id"], value=dict_item["value"], type=dict_item["type"]),
        ])
        input_fields.append(field)

    return html.Div(input_fields, style=style)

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
    inputs_from_dict_list(input_dict_list, style={'padding':10, 'flex':1}),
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
