import folium
from folium import plugins
import geopandas as gpd

paved_roads = gpd.read_file('E:\DjangoProekt\Project\maps\Асфальтированные дороги.shp')
another_land = gpd.read_file('E:\DjangoProekt\Project\maps\Другие_земли (исправленный).shp')
forest = gpd.read_file('E:\DjangoProekt\Project\maps\Лес (исправленный).shp')
settlement = gpd.read_file('E:\DjangoProekt\Project\maps\Населенные_пункты (исправленный).shp')
pond = gpd.read_file('E:\DjangoProekt\Project\maps\Озера (исправленный).shp')
trees = gpd.read_file('E:\DjangoProekt\Project\maps\Отдельные деревья.shp')
arable = gpd.read_file('E:\DjangoProekt\Project\maps\Пашни (исправленный).shp')
track = gpd.read_file('E:\DjangoProekt\Project\maps\Просёлочные дороги.shp')
other = gpd.read_file('E:\DjangoProekt\Project\maps\Прочие_объекты (исправленный).shp')
rivers = gpd.read_file('E:\DjangoProekt\Project\maps\Реки.shp')


m = folium.Map(
    location=[55.35, 83.48],
    zoom_start=12,
    width=600,
    height=600,
)
folium.GeoJson(
    paved_roads.to_json()
).add_to(m)
folium.GeoJson(
    another_land.to_json()
).add_to(m)
folium.GeoJson(
    forest.to_json()
).add_to(m)
folium.GeoJson(
    settlement.to_json()
).add_to(m)
folium.GeoJson(
    pond.to_json()
).add_to(m)
folium.GeoJson(
    trees.to_json()
).add_to(m)
folium.GeoJson(
    arable.to_json()
).add_to(m)
folium.GeoJson(
    track.to_json()
).add_to(m)
folium.GeoJson(
    other.to_json()
).add_to(m)
folium.GeoJson(
    rivers.to_json()
).add_to(m)


m.save('mymap.html')