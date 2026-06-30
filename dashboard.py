import os
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# ===== LOAD DATA =====
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "superstore.csv")
df = pd.read_csv(csv_path, encoding='cp1252')
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
df = df.dropna(subset=['Order Date', 'Sales', 'Profit'])
df['Month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()

categories = ['All'] + sorted(df['Category'].dropna().unique().tolist())
regions = ['All'] + sorted(df['Region'].dropna().unique().tolist())

app = Dash(__name__)
app.title = 'Superstore Sales Dashboard'

card_style = {
    'border': '1px solid #dddddd',
    'borderRadius': '10px',
    'padding': '18px',
    'width': '23%',
    'boxShadow': '0 2px 8px rgba(0, 0, 0, 0.08)',
    'backgroundColor': '#ffffff',
    'marginBottom': '16px',
    'textAlign': 'center'
}


def filter_data(category, region, start_date, end_date):
    filtered = df.copy()
    if category != 'All':
        filtered = filtered[filtered['Category'] == category]
    if region != 'All':
        filtered = filtered[filtered['Region'] == region]
    if start_date:
        filtered = filtered[filtered['Order Date'] >= pd.to_datetime(start_date)]
    if end_date:
        filtered = filtered[filtered['Order Date'] <= pd.to_datetime(end_date)]
    return filtered


def build_sales_trend(filtered):
    monthly = filtered.groupby(pd.Grouper(key='Order Date', freq='ME'))['Sales'].sum().reset_index()
    fig = px.line(
        monthly,
        x='Order Date',
        y='Sales',
        title='Monthly Sales Trend',
        labels={'Order Date': 'Month', 'Sales': 'Sales (USD)'}
    )
    fig.update_layout(transition_duration=300)
    return fig


def build_top_products(filtered):
    top = filtered.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
    fig = px.bar(
        top,
        x='Sales',
        y='Product Name',
        orientation='h',
        title='Top 10 Products by Sales',
        labels={'Sales': 'Sales (USD)', 'Product Name': 'Product'}
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'}, transition_duration=300)
    return fig


def build_category_share(filtered):
    category_sales = filtered.groupby('Category')['Sales'].sum().reset_index()
    fig = px.pie(
        category_sales,
        names='Category',
        values='Sales',
        title='Sales Share by Category'
    )
    fig.update_layout(transition_duration=300)
    return fig


def build_profit_by_region(filtered):
    region_profit = filtered.groupby('Region')['Profit'].sum().reset_index()
    fig = px.bar(
        region_profit,
        x='Region',
        y='Profit',
        title='Profit by Region',
        labels={'Profit': 'Profit (USD)'}
    )
    fig.update_layout(transition_duration=300)
    return fig


def build_profit_by_category(filtered):
    category_profit = filtered.groupby('Category')['Profit'].sum().reset_index()
    fig = px.bar(
        category_profit,
        x='Category',
        y='Profit',
        title='Profit by Category',
        labels={'Profit': 'Profit (USD)', 'Category': 'Category'}
    )
    fig.update_layout(transition_duration=300)
    return fig


app.layout = html.Div([
    html.Div([
        html.H1('Superstore Sales Dashboard', style={'marginBottom': '4px'}),
        html.P(
            'Interactive business dashboard for revenue, profit, product, category, and regional performance.',
            style={'marginTop': '0', 'color': '#555'}
        ),
    ], style={'textAlign': 'center', 'padding': '24px 0'}),

    html.Div([
        html.Div([
            html.Label('Category'),
            dcc.Dropdown(id='category-filter', options=[{'label': c, 'value': c} for c in categories], value='All')
        ], style={'width': '32%', 'paddingRight': '10px'}),

        html.Div([
            html.Label('Region'),
            dcc.Dropdown(id='region-filter', options=[{'label': r, 'value': r} for r in regions], value='All')
        ], style={'width': '32%', 'paddingRight': '10px'}),

        html.Div([
            html.Label('Date Range'),
            dcc.DatePickerRange(
                id='date-range',
                start_date=df['Order Date'].min().date(),
                end_date=df['Order Date'].max().date(),
                min_date_allowed=df['Order Date'].min().date(),
                max_date_allowed=df['Order Date'].max().date(),
                display_format='MMM D, YYYY'
            )
        ], style={'width': '36%'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'gap': '10px', 'marginBottom': '24px'}),

    html.Div([
        html.Div([html.H4('Total Sales'), html.H2(id='kpi-sales')], style=card_style),
        html.Div([html.H4('Total Profit'), html.H2(id='kpi-profit')], style=card_style),
        html.Div([html.H4('Total Orders'), html.H2(id='kpi-orders')], style=card_style),
        html.Div([html.H4('Profit Margin'), html.H2(id='kpi-margin')], style=card_style),
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'gap': '10px'}),

    html.Div([
        dcc.Graph(id='sales-trend', config={'displayModeBar': False}),
    ], style={'marginBottom': '24px'}),

    html.Div([
        html.Div(dcc.Graph(id='top-products', config={'displayModeBar': False}), style={'width': '50%'}),
        html.Div(dcc.Graph(id='category-share', config={'displayModeBar': False}), style={'width': '50%'}),
    ], style={'display': 'flex', 'gap': '10px', 'marginBottom': '24px'}),

    html.Div([
        html.Div(dcc.Graph(id='profit-by-region', config={'displayModeBar': False}), style={'width': '50%'}),
        html.Div(dcc.Graph(id='profit-by-category', config={'displayModeBar': False}), style={'width': '50%'}),
    ], style={'display': 'flex', 'gap': '10px', 'marginBottom': '24px'}),

    html.Div(id='summary-text', style={'marginTop': '12px', 'color': '#333', 'fontSize': '15px'})
], style={'fontFamily': 'Arial, sans-serif', 'padding': '0 30px', 'backgroundColor': '#f5f6fa'})


@app.callback(
    Output('kpi-sales', 'children'),
    Output('kpi-profit', 'children'),
    Output('kpi-orders', 'children'),
    Output('kpi-margin', 'children'),
    Output('sales-trend', 'figure'),
    Output('top-products', 'figure'),
    Output('category-share', 'figure'),
    Output('profit-by-region', 'figure'),
    Output('profit-by-category', 'figure'),
    Output('summary-text', 'children'),
    Input('category-filter', 'value'),
    Input('region-filter', 'value'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date')
)
def update_dashboard(category, region, start_date, end_date):
    filtered = filter_data(category, region, start_date, end_date)
    total_sales = filtered['Sales'].sum()
    total_profit = filtered['Profit'].sum()
    total_orders = filtered.shape[0]
    profit_margin = (total_profit / total_sales) if total_sales else 0

    summary = f"Showing {total_orders:,} orders for {category} / {region} from {start_date} to {end_date}."

    return (
        f'${total_sales:,.0f}',
        f'${total_profit:,.0f}',
        f'{total_orders:,}',
        f'{profit_margin:.1%}',
        build_sales_trend(filtered),
        build_top_products(filtered),
        build_category_share(filtered),
        build_profit_by_region(filtered),
        build_profit_by_category(filtered),
        summary
    )


if __name__ == '__main__':
    app.run(debug=True)
