from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

car=pd.read_csv('Data\Processed\cleaned_car.csv')

@app.route('/')
def index():
    companies = sorted(car['company'].unique())
    Fuel_Type = sorted(car['fuel_type'].unique())
    car_model = sorted(car['name'].unique())
    year= sorted(car['year'].unique())

    return render_template('index.html', companies=companies, Fuel_Type=Fuel_Type, car_model=car_model, year=year  )

if __name__ == '__main__':
    app.run(debug=True)
