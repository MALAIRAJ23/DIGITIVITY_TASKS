from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load model and columns
model = joblib.load('airbnb_price_model.pkl')
columns = joblib.load('columns.pkl')

# Mappings
neighbourhood_group_map = {
    "Brooklyn": 0,
    "Manhattan": 1,
    "Queens": 2,
    "Bronx": 3,
    "Staten Island": 4
}

room_type_map = {
    "Entire home/apt": 0,
    "Private room": 1,
    "Shared room": 2
}

# Auto lat/lon
location_coords = {
    "Brooklyn": (40.67, -73.94),
    "Manhattan": (40.78, -73.96),
    "Queens": (40.75, -73.85),
    "Bronx": (40.85, -73.87),
    "Staten Island": (40.58, -74.15)
}

@app.route('/')
def home():
    return render_template('index.html', form_data=None)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        form_data = request.form.to_dict()

        location = form_data['neighbourhood_group']
        ng = neighbourhood_group_map[location]
        room = room_type_map[form_data['room_type']]

        lat, lon = location_coords[location]


        neighbourhood = 50        
        minimum_nights = float(form_data['minimum_nights'])
        number_of_reviews = float(form_data['number_of_reviews'])
        reviews_per_month = float(form_data['reviews_per_month'])
        host_listings = float(form_data['calculated_host_listings_count'])
        availability = float(form_data['availability_365'])
        # ADD THIS INSIDE predict()

        sample = pd.DataFrame([[ 
            ng,
            neighbourhood,
            room,
            lat,
            lon,
            minimum_nights,
            number_of_reviews,
            reviews_per_month,
            host_listings,
            availability
        ]], columns=columns)

        prediction = model.predict(sample)[0]

        return render_template(
            'index.html',
            prediction_text=f"Predicted Price: {round(prediction, 2)}",
            form_data=form_data
        )

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)