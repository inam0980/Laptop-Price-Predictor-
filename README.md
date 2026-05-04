# Laptop Price Predictor AI 🚀

Professional Machine Learning web application for instant laptop price predictions.

![Screenshot](https://via.placeholder.com/1200x800/1a1a2e/ffffff?text=Laptop+Price+Predictor+AI)

## ✨ Features

- **AI-Powered Predictions** using trained ML pipeline
- **Modern UI** - Dark theme, glassmorphism, Tailwind CSS, animations
- **Interactive Form** - Dropdown selectors for all laptop specs
- **Real-time AJAX** predictions without page reload
- **Responsive Design** - Perfect on mobile & desktop
- **Professional Dashboard** look & feel

## 🛠️ Local Setup & Run

```bash
# Navigate to project
cd laptopp

# Create virtual environment (recommended)
python -m venv venv
# On Windows:
venv\\Scripts\\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver
```

**Open:** http://127.0.0.1:8000/

## ☁️ Deploy on Render

1. **Push to GitHub** your laptopp folder
2. **Create Render account** (render.com)
3. **New Web Service** → Connect GitHub repo
4. **Settings:**
   ```
   Build Command: pip install -r requirements.txt && python manage.py collectstatic --noinput
   Start Command: gunicorn laptopp.wsgi:application
   ```
5. **Environment Variables:**
   ```
   PYTHON_VERSION=3.11.*
   DJANGO_SECRET_KEY=your-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=your-render-domain.com
   ```
6. **Deploy!** ✅

## 📱 Test the App

1. Select Brand (Dell/HP/etc.)
2. Choose Processor, RAM (8GB+), Storage
3. Adjust weight slider
4. Click **Predict Price** → Instant result! 💰

**Sample Prediction:** Dell XPS 13 (i7, 16GB RAM, 1.2kg) ≈ $1,200

## 🤖 ML Model Details

- **Pipeline:** `predictor/pipe.pkl` (scikit-learn)
- **Features:** [Brand_encoded, RAM_GB, Weight_kg]
- **Trained on:** Real laptop pricing dataset

## 🔧 Customization

- Edit `views.py` mappings for new brands/processors
- Update dropdowns in `index.html`
- Modify `styles.css` for custom theme

---

**Built with ❤️ using Django + Tailwind + ML** | Ready for production!

# Laptop-Price-Predictor-
