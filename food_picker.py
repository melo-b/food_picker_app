import customtkinter as ctk
import random

# --- 1. THE DATA ---
restaurants = {
    "Italian": ["Luigi's", "Pasta Palace", "Buca di Beppo"],
    "Mexican": ["El Camino", "Taco Stand", "Chipotle"],
    "Asian": ["Sushi Zen", "Thai Basil", "Panda Express"],
    "Fast Food": ["In-N-Out", "Wendy's", "McDonald's"]
}

# --- 2. APP SETUP ---
# This automatically uses your computer's Dark/Light mode!
ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("400x600")
app.title("Where to Eat?")

# --- 3. THE LOGIC (Functions) ---
def pick_random():
    all_restaurants = [rest for sublist in restaurants.values() for rest in sublist]
    winner = random.choice(all_restaurants)
    result_label.configure(text=f"🎉 You are eating at:\n{winner}", text_color="#28a745") # Green text

def pick_category():
    cat = category_dropdown.get()
    winner = random.choice(restaurants[cat])
    result_label.configure(text=f"🎉 Great choice!\nGo to: {winner}", text_color="#28a745")

def add_restaurant():
    cat = add_category_dropdown.get()
    new_rest = new_rest_entry.get()
    
    if new_rest.strip() == "":
        result_label.configure(text="❌ Please type a name first!", text_color="#dc3545") # Red text
        return
    
    restaurants[cat].append(new_rest)
    result_label.configure(text=f"✅ Added '{new_rest}'\nto {cat}!", text_color="#28a745")
    new_rest_entry.delete(0, 'end') # Clear the text box after adding

# --- 4. THE USER INTERFACE (Buttons & Labels) ---
# Title
title = ctk.CTkLabel(app, text="🍽️ Restaurant Picker", font=("Arial", 24, "bold"))
title.pack(pady=(20, 10))

# The Big Result Text
result_label = ctk.CTkLabel(app, text="Click a button below to decide!", font=("Arial", 18))
result_label.pack(pady=10)

# Option 1: Completely Random
btn_random = ctk.CTkButton(app, text="🎲 Pick Completely Random", command=pick_random)
btn_random.pack(pady=15)

# Option 2: Pick by Category
frame_cat = ctk.CTkFrame(app)
frame_cat.pack(pady=15, padx=20, fill="x")

ctk.CTkLabel(frame_cat, text="Craving something specific?").pack(pady=5)
categories = list(restaurants.keys())
category_dropdown = ctk.CTkOptionMenu(frame_cat, values=categories)
category_dropdown.pack(pady=5)

btn_category = ctk.CTkButton(frame_cat, text="Pick from Category", command=pick_category)
btn_category.pack(pady=10)

# Option 3: Add New Restaurant
frame_add = ctk.CTkFrame(app)
frame_add.pack(pady=15, padx=20, fill="x")

ctk.CTkLabel(frame_add, text="Add a New Restaurant:").pack(pady=5)
add_category_dropdown = ctk.CTkOptionMenu(frame_add, values=categories)
add_category_dropdown.pack(pady=5)

new_rest_entry = ctk.CTkEntry(frame_add, placeholder_text="Type restaurant name...")
new_rest_entry.pack(pady=5)

btn_add = ctk.CTkButton(frame_add, text="➕ Add to List", command=add_restaurant, fg_color="#28a745", hover_color="#218838")
btn_add.pack(pady=10)

# --- 5. RUN THE APP ---
app.mainloop()