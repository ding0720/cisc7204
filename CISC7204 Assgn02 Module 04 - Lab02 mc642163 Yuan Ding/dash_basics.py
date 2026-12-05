import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc

# 读取航空数据集
airline_data = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv',
    encoding="ISO-8859-1",
    dtype={
        'Div1Airport': str,
        'Div1TailNum': str,
        'Div2Airport': str,
        'Div2TailNum': str
    }
)

# 随机抽取500条样本，固定随机种子保证结果不变
data = airline_data.sample(n=500, random_state=42)

# 生成饼图
fig = px.pie(
    data,
    values='Flights',
    names='DistanceGroup',
    title='Distance group proportion by flights'
)

# 创建Dash应用
app = Dash(__name__)

# 设置页面布局
app.layout = html.Div(children=[
    html.H1(
        'Airline Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}
    ),
    html.P(
        'Proportion of distance group (250 mile distance interval group) by flights.',
        style={'textAlign': 'center', 'color': '#F57241'}
    ),
    dcc.Graph(figure=fig),
])

# ✅ 这里改成 app.run()
if __name__ == '__main__':
    app.run()
