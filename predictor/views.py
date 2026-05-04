import pickle
import json
import warnings
import pandas as pd
import numpy as np
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

warnings.filterwarnings('ignore', category=UserWarning)
warnings.filterwarnings('ignore', message='.*InconsistentVersionWarning.*')

model = pickle.load(open("predictor/pipe.pkl", "rb"))

# Feature mappings for dropdowns
BRANDS = ['Apple', 'HP', 'Acer', 'Asus', 'Dell', 'Lenovo', 'Chuwi', 'MSI', 
          'Microsoft', 'Toshiba', 'Huawei', 'Xiaomi', 'Vero', 'Razer', 
          'Mediacom', 'Samsung', 'Google', 'Fujitsu', 'LG']

TYPES = ['Ultrabook', 'Notebook', 'Gaming', '2 in 1 Convertible', 'Workstation', 'Netbook']

CPUS = ['Intel Core i3', 'Intel Core i5', 'Intel Core i7', 'AMD Processor', 'Other Intel Processor']

GPUS = ['Intel', 'AMD', 'Nvidia']

OSS = ['Windows', 'Mac', 'Others/No OS/Linux']

RAM_OPTIONS = [2, 4, 6, 8, 12, 16, 24, 32, 64]

RESOLUTIONS = [
    '1920x1080', '1366x768', '1600x900', '3840x2160', '3200x1800', 
    '2880x1800', '2560x1600', '2560x1440', '2304x1440'
]

# Pass to template for dropdowns
context = {
    'brands': BRANDS,
    'types': TYPES,
    'cpus': CPUS,
    'gpus': GPUS,
    'oss': OSS,
    'ram_options': RAM_OPTIONS,
    'resolutions': RESOLUTIONS,
    'screen_sizes': [13.3, 14.0, 15.4, 15.6, 17.3],
}

@require_http_methods(["GET", "POST"])
def home(request):
    if request.method == "POST":
        try:
            # Get data from POST
            company = request.POST.get('brand')
            type_name = request.POST.get('type')
            ram = int(request.POST.get('ram'))
            weight = float(request.POST.get('weight'))
            touchscreen = 1 if request.POST.get('touchscreen') == 'Yes' else 0
            ips = 1 if request.POST.get('ips') == 'Yes' else 0
            screen_size = float(request.POST.get('screen'))
            resolution = request.POST.get('resolution')
            cpu = request.POST.get('processor')
            hdd = int(request.POST.get('hdd', 0))
            ssd = int(request.POST.get('ssd', 0))
            gpu = request.POST.get('gpu')
            os_name = request.POST.get('os')

            # Calculate PPI
            X_res = int(resolution.split('x')[0])
            Y_res = int(resolution.split('x')[1])
            ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size

            # Create query DataFrame with correct column names for ColumnTransformer
            query_data = {
                'Company': [company],
                'TypeName': [type_name],
                'Ram': [ram],
                'Weight': [weight],
                'Touchscreen': [touchscreen],
                'Ips': [ips],
                'ppi': [ppi],
                'Cpu brand': [cpu],
                'HDD': [hdd],
                'SSD': [ssd],
                'Gpu brand': [gpu],
                'os': [os_name]
            }
            query = pd.DataFrame(query_data)

            # Debug log
            print("Prediction Query:")
            print(query)

            prediction = model.predict(query)[0]
            
            # Check if prediction is log-transformed (usually < 15 for laptop prices)
            if prediction < 20: 
                price = int(np.exp(prediction))
            else:
                price = int(prediction)

            if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'price': price})
            
            context['price'] = price
            return render(request, "index.html", context)
        
        except Exception as e:
            print(f"Prediction Error: {str(e)}")
            import traceback
            traceback.print_exc()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'error': str(e)}, status=400)
            context['error'] = str(e)
    
    return render(request, "index.html", context)
