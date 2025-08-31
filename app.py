import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

app = Dash(__name__)
df = pd.read_csv("data/nj_crash_sample.csv")

app.layout = html.Div([
    html.H3("NJ Traffic Accident Dashboard"),
    dcc.Dropdown(sorted(df['county'].unique()), id="county", multi=True, placeholder="Filter by county"),
    dcc.Graph(id="by_year"),
    dcc.Graph(id="severity_breakdown"),
])

@app.callback(
    Output("by_year", "figure"),
    Output("severity_breakdown", "figure"),
    Input("county", "value")
)
def update(counties):
    dff = df.copy()
    if counties:
        dff = dff[dff["county"].isin(counties)]
    by_year = dff.groupby("year", as_index=False).size()
    fig_year = px.bar(by_year, x="year", y="size", title="Crashes by Year")
    sev = dff.groupby(["severity"], as_index=False).size()
    fig_sev = px.pie(sev, names="severity", values="size", title="Severity Breakdown")
    return fig_year, fig_sev

if __name__ == "__main__":
    app.run_server(debug=True)
