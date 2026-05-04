// AJAX form submission & UI enhancements for Laptop Predictor
document.addEventListener('DOMContentLoaded', function() {
  const form = document.getElementById('predictForm');
  const resultCard = document.getElementById('resultCard');
  const errorCard = document.getElementById('errorCard');
  const defaultMessage = document.getElementById('defaultMessage');
  const predictBtn = document.getElementById('predictBtn');
  const loadingSpinner = document.getElementById('loadingSpinner');

  form.addEventListener('submit', async function(e) {
    e.preventDefault();

    // Show loading
    predictBtn.disabled = true;
    predictBtn.textContent = 'Predicting...';
    loadingSpinner.classList.remove('hidden');
    resultCard.classList.add('hidden');
    errorCard.classList.add('hidden');
    defaultMessage.classList.add('hidden');

    const formData = new FormData(form);

    try {
      const response = await fetch('', {
        method: 'POST',
        body: formData,
        headers: {
          'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
          'X-Requested-With': 'XMLHttpRequest'
        }
      });

      const data = await response.json();

      if (data.price) {
        document.getElementById('predictedPrice').textContent = `₹${data.price.toLocaleString('en-IN')}`;
        resultCard.classList.remove('hidden');
        resultCard.classList.add('animate-fade-in-up');
      } else if (data.error) {
        document.getElementById('errorMessage').textContent = data.error;
        errorCard.classList.remove('hidden');
        errorCard.classList.add('animate-fade-in-up');
      }
    } catch (error) {
      console.error('Prediction error:', error);
      document.getElementById('errorMessage').textContent = 'Prediction failed. System error occurred.';
      errorCard.classList.remove('hidden');
      errorCard.classList.add('animate-fade-in-up');
    } finally {
      predictBtn.disabled = false;
      predictBtn.textContent = 'Predict Price';
      loadingSpinner.classList.add('hidden');
    }
  });

  // Dropdown change animations
  document.querySelectorAll('select').forEach(select => {
    select.addEventListener('change', function() {
      this.classList.add('ring-2', 'ring-indigo-500');
      setTimeout(() => this.classList.remove('ring-2', 'ring-indigo-500'), 1000);
    });
  });
});

