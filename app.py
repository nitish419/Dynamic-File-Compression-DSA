import streamlit as st
import osmnx as ox
import networkx as nx
import folium
from streamlit_folium import st_folium

# --- PAGE SETUP ---
st.set_page_config(page_title="Intelligent Route Planner", page_icon="🗺️", layout="wide")
st.title("🗺️ Intelligent Route Planner")
st.markdown("An advanced graph-algorithm visualizer finding the optimal path using real OpenStreetMap data.")

# --- CACHED BACKEND LOGIC ---
@st.cache_resource(show_spinner="Downloading city network... (This takes a minute, but only happens once!)")
def load_graph(center_coords, radius_meters=15000):
    return ox.graph_from_point(center_coords, dist=radius_meters, network_type='drive')

def find_shortest_route(graph, start_coords, end_coords):
    # Snap to nearest nodes
    start_node = ox.distance.nearest_nodes(graph, X=start_coords[1], Y=start_coords[0])
    end_node = ox.distance.nearest_nodes(graph, X=end_coords[1], Y=end_coords[0])

    # Calculate Dijkstra's path
    shortest_path_nodes = nx.shortest_path(graph, source=start_node, target=end_node, weight='length')
    distance_meters = nx.shortest_path_length(graph, source=start_node, target=end_node, weight='length')
    
    return shortest_path_nodes, distance_meters / 1000

def create_folium_map(graph, route_nodes):
    route_coords = [(graph.nodes[node]['y'], graph.nodes[node]['x']) for node in route_nodes]
    
    start_coord = route_coords[0]
    route_map = folium.Map(location=start_coord, zoom_start=13, tiles="cartodbpositron")
    
    folium.PolyLine(route_coords, color="#00ff00", weight=6, opacity=0.8).add_to(route_map)
    folium.Marker(route_coords[0], popup="Start", icon=folium.Icon(color="green", icon="play")).add_to(route_map)
    folium.Marker(route_coords[-1], popup="Destination", icon=folium.Icon(color="red", icon="stop")).add_to(route_map)

    return route_map

# --- FRONTEND UI ---
with st.sidebar:
    st.header("📍 Route Settings")
    start_input = st.text_input("Start Coordinates (Lat, Lon):", value="18.6277, 73.8488")
    end_input = st.text_input("Destination Coordinates (Lat, Lon):", value="18.5528, 73.8248")
    calculate_btn = st.button("Calculate Optimal Route", type="primary")

# --- MAIN DISPLAY AREA ---

# 1. Initialize Streamlit Memory
if "map_ready" not in st.session_state:
    st.session_state.map_ready = False
if "final_map" not in st.session_state:
    st.session_state.final_map = None
if "route_distance" not in st.session_state:
    st.session_state.route_distance = 0.0

# 2. ONLY run the heavy math when the button is actively clicked
if calculate_btn:
    try:
        start_str = start_input.split(",")
        end_str = end_input.split(",")
        start_point = (float(start_str[0].strip()), float(start_str[1].strip()))
        end_point = (float(end_str[0].strip()), float(end_str[1].strip()))

        G = load_graph(center_coords=start_point, radius_meters=15000)
        
        with st.spinner("Calculating Dijkstra's shortest path..."):
            route, distance_km = find_shortest_route(G, start_point, end_point)
            
        with st.spinner("Rendering map..."):
            # SAVE the finished map and distance permanently into memory
            st.session_state.final_map = create_folium_map(G, route)
            st.session_state.route_distance = distance_km
            st.session_state.map_ready = True
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")

# 3. Always display whatever is stored in the memory
if st.session_state.map_ready:
    st.success(f"✅ Route Found! Total Distance: **{st.session_state.route_distance:.2f} km**")
    
    # returned_objects=[] is the magic command that stops the map from auto-refreshing the page!
    st_folium(st.session_state.final_map, width=800, height=500, returned_objects=[])
else:
    st.info("👈 Enter your coordinates in the sidebar and click calculate to start.")
