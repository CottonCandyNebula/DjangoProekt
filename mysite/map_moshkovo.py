import folium
from folium import plugins
import geopandas as gpd

#forest = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Лес (исправленный).shp')
#paved_roads = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Асфальтированные дороги.shp')
#another_land = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Другие_земли (исправленный).shp')
#settlement = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Населенные_пункты (исправленный).shp')
#pond = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Озера (исправленный).shp')
#trees = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Отдельные деревья.shp')
#arable = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Пашни (исправленный).shp')
#track = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Просёлочные дороги.shp')
#other = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Прочие_объекты (исправленный).shp')
#rivers = gpd.read_file(r'C:\Users\user\Desktop\Web_map\Реки.shp')
forest = gpd.read_file(r'Project:\mysite\map\Лес (исправленный).shp')
paved_roads = gpd.read_file(r'Project:\mysite\map\Асфальтированные дороги.shp')
another_land = gpd.read_file(r'Project:\mysite\map\Другие_земли (исправленный).shp')
settlement = gpd.read_file(r'Project:\mysite\map\Населенные_пункты (исправленный).shp')
pond = gpd.read_file(r'Project:\mysite\map\Озера (исправленный).shp')
trees = gpd.read_file(r'Project:\mysite\map\Отдельные деревья.shp')
arable = gpd.read_file(r'Project:\mysite\map\Пашни (исправленный).shp')
track = gpd.read_file(r'Project:\mysite\map\Просёлочные дороги.shp')
other = gpd.read_file(r'Project:\mysite\map\Прочие_объекты (исправленный).shp')
rivers = gpd.read_file(r'Project:\mysite\map\Реки.shp')


m = folium.Map(
    location=[55.35, 83.5],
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


m.add_child(folium.LatLngPopup())

minimap=plugins.MiniMap(toggle_display=True)
m.add_child(minimap)

folium.raster_layers.TileLayer('Open Street Map').add_to(m)
#folium.raster_layers.TileLayer('Stamen Terrain').add_to(m)
#folium.raster_layers.TileLayer('Stamen Toner').add_to(m)
#folium.raster_layers.TileLayer('Stamen Watercolor').add_to(m)
#folium.raster_layers.TileLayer('CartoDB Positron').add_to(m)

m.add_child(folium.LatLngPopup())
plugins.ScrollZoomToggler().add_to(m)
folium.LayerControl().add_to(m)
plugins.MeasureControl(position='topright', primary_length_unit='Метры', secondary_length_unit='Мили', primary_area_unit='м2', secondary_area_unit='acres').add_to(m)


m.save('map.html')