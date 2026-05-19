import requests

def search_restaurants(category, lat=33.7879, lon=-117.8531):
    """
    Queries OpenStreetMap for restaurants near Orange, CA.
    """
    url = "https://overpass-api.de/api/interpreter"
    
    query = f"""
    [out:json];
    nwr(around:5000, {lat}, {lon})["amenity"="restaurant"]["cuisine"~"{category}", i];
    out center 10;
    """
    
    # 1. Create a custom nametag so OSM doesn't block us as a generic bot
    headers = {
        "User-Agent": "FoodPickerApp/1.0 (Personal Portfolio Project)"
    }
    
    try:
        print(f"📡 Requesting {category} spots nearby...")
        # 2. Add the headers to the request
        response = requests.post(url, data={'data': query}, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            elements = data.get("elements", [])
            
            names = []
            for e in elements:
                name = e.get("tags", {}).get("name")
                if name and name not in names:
                    names.append(name)
                    
            return names
        else:
            print(f"❌ OSM Error: {response.status_code}")
            return []
            
    except Exception as e:
        print(f"❌ Network Error: {e}")
        return []

# Quick Test
if __name__ == "__main__":
    test_results = search_restaurants("Mexican")
    print(f"✅ Found: {test_results}")