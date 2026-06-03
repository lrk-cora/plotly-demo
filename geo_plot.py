"""
项目: Plotly基础可视化
数据路径：data/earthquakes.csv
实现: 热力地图
处理: Pandas数据清洗 + Plotly交互式绘图
数据源: 开源CSV(README标注来源)
"""

# 导入数据分析与可视化所需依赖库
import pandas as pd
import plotly.graph_objects as go

data = pd.read_csv('data/earthquakes.csv')

# 热力地图：经纬度定位点位，震级Magnitude作为热力强度，radius设置热力扩散半径
my_map = go.Densitymapbox(lat=data['Latitude'], lon=data['Longitude'], z=data['Magnitude'], radius = 4)
fig = go.Figure(my_map)

# 配置OSM开源地图底图，加载陆地、街道路网
fig.update_layout(mapbox_style='open-street-map')
fig.show()