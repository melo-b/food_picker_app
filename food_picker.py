from osm_api import search_restaurants
import customtkinter as ctk
import random

# Import our database tools and the Restaurant blueprint we just made
from database import SessionLocal, Restaurant  

# --- 1. APP SETUP ---
ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("400x600")
app.title("Where to Eat?")

# We need a fixed list of categories for our dropdown menus
CATEGORIES = ["Italian", "Mexican", "Asian", "Fast Food"]

# --- 2. THE LOGIC (Database Queries instead of Dictionary) ---

def pick_random():
    # 1. Open a session to talk to the database
    db = SessionLocal()
    # 2. Ask the assistant to grab ALL restaurants from the cabinet
    all_restaurants = db.query(Restaurant).all()
    # 3. Always close the session when done!
    db.close()

    if not all_restaurants:
        result_label.configure(text="❌ The database is empty!\nAdd some restaurants first.", text_color="#dc3545")
        return

    # Pick a random one and show the name
    winner = random.choice(all_restaurants)
    result_label.configure(text=f"🎉 You are eating at:\n{winner.name}", text_color="#28a745")

def pick_category():
    cat = category_dropdown.get()
    
    db = SessionLocal()
    # Ask the assistant to grab ONLY restaurants that match the chosen category
    category_restaurants = db.query(Restaurant).filter(Restaurant.category == cat).all()
    db.close()

    if not category_restaurants:
         result_label.configure(text=f"❌ No {cat} restaurants found!\nAdd some below.", text_color="#dc3545")
         return

    winner = random.choice(category_restaurants)
    result_label.configure(text=f"🎉 Great choice!\nGo to: {winner.name}", text_color="#28a745")

def add_restaurant():
    cat = add_category_dropdown.get()
    new_rest_name = new_rest_entry.get().strip()
    
    if not new_rest_name:
        result_label.configure(text="❌ Please type a name first!", text_color="#dc3545")
        return
    
    db = SessionLocal()
    
    # Check if this exact restaurant already exists
    existing = db.query(Restaurant).filter(Restaurant.name == new_rest_name).first()
    if existing:
        db.close()
        result_label.configure(text=f"⚠️ '{new_rest_name}' is already in the database!", text_color="#ffc107") # Yellow text
        return

    # Create a new Restaurant object (filling out the blank form)
    new_restaurant = Restaurant(name=new_rest_name, category=cat)
    
    # Add it to the session and commit (save) it to the database
    db.add(new_restaurant)
    db.commit()
    db.close()

    result_label.configure(text=f"✅ Saved '{new_rest_name}'\npermanently to {cat}!", text_color="#28a745")
    new_rest_entry.delete(0, 'end') 


def discover_new_places():
    cat = add_category_dropdown.get()
    
    # We use our new OSM script to find real restaurants
    found_names = search_restaurants(cat.lower())
    
    if not found_names:
        result_label.configure(text=f"🧐 No new {cat} spots found nearby.", text_color="#ffc107")
        return

    db = SessionLocal()
    added_count = 0
    
    for name in found_names:
        # Check if we already have it in our DB
        exists = db.query(Restaurant).filter(Restaurant.name == name).first()
        if not exists:
            new_entry = Restaurant(name=name, category=cat)
            db.add(new_entry)
            added_count += 1
    
    db.commit()
    db.close()
    
    result_label.configure(text=f"✨ Success! Found and saved {added_count}\nnew {cat} restaurants!", text_color="#28a745")



def open_manage_window():
    # 1. Create the popup window
    manage_window = ctk.CTkToplevel()
    manage_window.title("Manage Database")
    manage_window.geometry("400x500")
    manage_window.focus() # Bring to front
    
    # 2. Create a scrollable list container
    list_frame = ctk.CTkScrollableFrame(manage_window, width=350, height=400)
    list_frame.pack(pady=20, padx=20, fill="both", expand=True)

    def load_restaurants():
        # Clear out the frame before loading (prevents duplicates when refreshing)
        for widget in list_frame.winfo_children():
            widget.destroy()
            
        db = SessionLocal()
        restaurants = db.query(Restaurant).all()
        
        if not restaurants:
            empty_label = ctk.CTkLabel(list_frame, text="Database is empty.")
            empty_label.pack(pady=20)
        else:
            for r in restaurants:
                # Create a row for each restaurant
                row = ctk.CTkFrame(list_frame)
                row.pack(fill="x", pady=5, padx=5)
                
                name_label = ctk.CTkLabel(row, text=f"{r.name} ({r.category})")
                name_label.pack(side="left", padx=10, pady=5)
                
                # We use a lambda to pass the specific ID to the delete function
                # The rest_id=r.id trick prevents Python from only passing the last ID in the loop
                del_btn = ctk.CTkButton(
                    row, 
                    text="❌ Delete", 
                    width=60, 
                    fg_color="#dc3545", 
                    hover_color="#c82333",
                    command=lambda rest_id=r.id: delete_restaurant(rest_id)
                )
                del_btn.pack(side="right", padx=10, pady=5)
                
        db.close()

    def delete_restaurant(rest_id):
        # Connect to DB, find the record, and delete it
        db = SessionLocal()
        record = db.query(Restaurant).filter(Restaurant.id == rest_id).first()
        if record:
            db.delete(record)
            db.commit()
        db.close()
        
        # Refresh the UI list after deleting
        load_restaurants()

    # Initial load when the window opens
    load_restaurants()


# --- 3. THE USER INTERFACE (No changes here, just using the fixed CATEGORIES list) ---
title = ctk.CTkLabel(app, text="🍽️ Restaurant Picker", font=("Arial", 24, "bold"))
title.pack(pady=(20, 10))

result_label = ctk.CTkLabel(app, text="Click a button below to decide!", font=("Arial", 18))
result_label.pack(pady=10)

btn_random = ctk.CTkButton(app, text="🎲 Pick Completely Random", command=pick_random)
btn_random.pack(pady=15)

frame_cat = ctk.CTkFrame(app)
frame_cat.pack(pady=15, padx=20, fill="x")

ctk.CTkLabel(frame_cat, text="Craving something specific?").pack(pady=5)
category_dropdown = ctk.CTkOptionMenu(frame_cat, values=CATEGORIES)
category_dropdown.pack(pady=5)

btn_category = ctk.CTkButton(frame_cat, text="Pick from Category", command=pick_category)
btn_category.pack(pady=10)

frame_add = ctk.CTkFrame(app)
frame_add.pack(pady=15, padx=20, fill="x")

ctk.CTkLabel(frame_add, text="Add a New Restaurant:").pack(pady=5)
add_category_dropdown = ctk.CTkOptionMenu(frame_add, values=CATEGORIES)
add_category_dropdown.pack(pady=5)

new_rest_entry = ctk.CTkEntry(frame_add, placeholder_text="Type restaurant name...")
new_rest_entry.pack(pady=5)

btn_add = ctk.CTkButton(frame_add, text="➕ Save to Database", command=add_restaurant, fg_color="#28a745", hover_color="#218838")
btn_add.pack(pady=10)

btn_discover = ctk.CTkButton(frame_add, text="🌍 Discover Nearby", command=discover_new_places, fg_color="#17a2b8", hover_color="#138496")
btn_discover.pack(pady=10)

btn_manage = ctk.CTkButton(
    app, 
    text="⚙️ Manage Database", 
    command=open_manage_window, 
    fg_color="#6c757d", 
    hover_color="#5a6268"
)

btn_manage.pack(pady=10)

# --- 4. RUN THE APP ---
app.mainloop()