from dash import Dash, html, dcc, callback, Output, Input #Requires Dash 2.17.0 or later
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px 

#Connecting to Data through CSV
df = pd.read_csv('EAS199 Dashboard_Fall2025.csv')
grade_map = { #Since grades are categorical, I had to manually assign a value to them using UB's grading scale
    "A": 4.0,
    "A-": 3.667,
    "B+": 3.333,
    "B": 3.0,
    "B-": 2.667,
    "C+": 2.333,
    "C": 2.0,
    "C-": 1.667,
    "D+": 1.333,
    "D": 1.0,
    "F": 0.0
}

app = Dash() #Initializes the app

# App Layout 
app.layout = [html.Div(children='EAS199Fall2025 Dashboard'),
dag.AgGrid( rowData=df.to_dict('records'),
           columnDefs=[{"field": i} for i in df.columns]
           ),
           dcc.Graph(figure=px.histogram(df, x='Class Number Section Sourcekey', y='Seminar Grade'))
]  
#Run the app
if __name__ == '__main__':
    app.run(debug=True)





# App Layout prototype
#app.layout = [html.Div(children='EAS199Fall2025 Dashboard'),
#dag.AgGrid( rowData=df.to_dict('records'),
#           columnDefs=[{"field": i} for i in df.columns]
#           ),
#           dcc.Graph(figure=px.histogram(df, x='Class Number Section Sourcekey', y='Seminar Grade'))
#]  