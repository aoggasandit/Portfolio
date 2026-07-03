document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('contact-form');
  const statusElement = document.getElementById('form-status');

  form.addEventListener('submit', async function (event) {
    event.preventDefault();

    const formData = new FormData(form);
    const payload = Object.fromEntries(formData.entries());

    statusElement.textContent = 'Sending your message...';
    statusElement.style.color = '#2563eb';

    try {
      const response = await fetch('/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      const result = await response.json();

      if (response.ok && result.success) {
        statusElement.textContent = result.message || 'Thank you! Your message has been sent.';
        statusElement.style.color = '#16a34a';
        form.reset();
      } else {
        statusElement.textContent = result.message || 'Unable to send your message right now.';
        statusElement.style.color = '#dc2626';
      }
    } catch (error) {
      statusElement.textContent = 'Unable to send your message right now.';
      statusElement.style.color = '#dc2626';
    }
  });

  const links = document.querySelectorAll('a[href^="#"]');
  links.forEach((link) => {
    link.addEventListener('click', function (event) {
      const targetId = link.getAttribute('href');
      if (targetId.length > 1) {
        event.preventDefault();
        const target = document.querySelector(targetId);
        if (target) {
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }
    });
  });
});
