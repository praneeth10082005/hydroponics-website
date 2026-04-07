import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, 'data.csv')

def load_data():
    try:
        df = pd.read_csv(csv_path)
        df['Crop'] = df['Crop'].astype(str).str.strip().str.lower()
        df['GrowthStage'] = df['GrowthStage'].astype(str).str.strip().str.lower()
        return df
    except:
        return pd.DataFrame(columns=['Crop', 'GrowthStage', 'OptimalTDS'])

def get_nutrient_recommendation(pH, TDS, crop, growth_stage):
    data = load_data()
    recommendation = {}

    # pH Logic using data
    crop_data = data[(data['Crop'] == crop.lower().strip()) & 
                     (data['GrowthStage'] == growth_stage.lower().strip())]
    
    if not crop_data.empty:
        opt_ph = float(crop_data['OptimalPH'].values[0])
        opt_tds = float(crop_data['OptimalTDS'].values[0])
        ph_range = f"{opt_ph - 0.5:.1f}-{opt_ph + 0.5:.1f}"
        tds_range = f"{opt_tds - 100:.0f}-{opt_tds + 100:.0f}"
        if pH < (opt_ph - 0.5): recommendation['pH'] = f'⚠️ pH too low! Add pH Up. Target range: {ph_range}'
        elif pH > (opt_ph + 0.5): recommendation['pH'] = f'⚠️ pH too high! Add pH Down. Target range: {ph_range}'
        else: recommendation['pH'] = f'✅ pH is perfect. Target range: {ph_range}'

        # TDS Logic
        if TDS < (opt_tds - 100): recommendation['nutrient'] = f'🍴 Add nutrients. Target TDS range: {tds_range}'
        elif TDS > (opt_tds + 100): recommendation['nutrient'] = f'💧 Dilute. Target TDS range: {tds_range}'
        else: recommendation['nutrient'] = f'✅ Nutrients optimal. Target TDS range: {tds_range}'
    else:
        recommendation['pH'] = 'ℹ️ No crop match. Target pH range: 5.5-6.5.'
        recommendation['nutrient'] = 'ℹ️ No crop match. Target TDS range: 800-1200.'

    return recommendation

def get_growth_prediction(env_data):
    # Standard environmental health score
    t, h, p, tds = env_data.get('temperature', 0), env_data.get('humidity', 0), env_data.get('pH', 0), env_data.get('TDS', 0)
    score = sum([20<=t<=28, 50<=h<=70, 5.5<=p<=6.5, 1000<=tds<=1500])
    
    predictions = ["❌ Critical conditions", "⚠️ Poor conditions", "⚖️ Moderate conditions", "🌱 Good conditions", "🌟 Ideal conditions"]
    return {"prediction": predictions[score], "growth_score": score}