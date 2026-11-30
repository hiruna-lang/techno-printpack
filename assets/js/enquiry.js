'use strict';

// A short enquiry opens the visitor's chosen messaging app; nothing is stored.
{
  const form = document.querySelector('#enquiry-form');
  if (form) {
    form.noValidate = true;
    const status = document.querySelector('#enquiry-status');
    const whatsapp = document.querySelector('#enquiry-whatsapp');
    const config = window.TECHNO_CONFIG || {};
    const email = config.enquiryEmail || 'info@technoind.biz';
    const whatsappNumber = config.whatsappNumber || '';
    const hasWhatsApp = /^\d{8,15}$/.test(whatsappNumber);
    const fields = [...form.querySelectorAll('input, textarea')];
    const selectedProduct = (new URLSearchParams(location.search).get('type') || '')
      .replace(/[\u0000-\u001f]/g, '').trim().slice(0, 120);

    if (selectedProduct) form.elements.message.value = `I would like to enquire about ${selectedProduct}.\n\n`;
    whatsapp.hidden = !hasWhatsApp;
    if (!hasWhatsApp) document.querySelector('#enquiry-send-note').textContent = 'Review and send your enquiry in your email app.';

    function validate(field) {
      let error = '';
      const value = field.value.trim();
      field.setCustomValidity('');
      if (field.required && !value) error = 'Please complete this field.';
      else if (field.type === 'email' && !field.validity.valid) error = 'Enter a valid email address.';
      else if (field.name === 'phone' && value &&
        (!/^[+()\d\s.-]{7,24}$/.test(value) || !/^\d{7,15}$/.test(value.replace(/\D/g, '')))) {
        error = 'Enter a valid contact number, or leave this field blank.';
      }
      field.setAttribute('aria-invalid', String(Boolean(error)));
      document.querySelector(`#enquiry-${field.name}-error`).textContent = error;
      return !error;
    }

    function openEnquiry(channel) {
      const results = fields.map(validate);
      const firstError = results.indexOf(false);
      if (firstError !== -1) {
        fields[firstError].focus();
        status.textContent = 'Please check the highlighted fields.';
        return;
      }
      const data = new FormData(form);
      const subject = selectedProduct ? `Packaging enquiry - ${selectedProduct}` : 'Website enquiry - Techno Industries';
      const message = [
        'Enquiry - Techno Industries',
        '',
        `Name: ${String(data.get('name')).trim()}`,
        `Email: ${String(data.get('email')).trim()}`,
        `Contact number: ${String(data.get('phone') || '').trim() || 'Not provided'}`,
        '',
        String(data.get('message')).trim()
      ].join('\n');
      const link = document.createElement('a');
      if (channel === 'whatsapp' && hasWhatsApp) {
        link.href = `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(message)}`;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        status.textContent = 'Continue in WhatsApp to review and send your enquiry.';
      } else {
        link.href = `mailto:${email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(message)}`;
        status.textContent = 'Continue in your email app to review and send your enquiry.';
      }
      document.body.append(link);
      link.click();
      link.remove();
    }

    form.addEventListener('submit', event => {
      event.preventDefault();
      openEnquiry('email');
    });
    whatsapp.addEventListener('click', () => openEnquiry('whatsapp'));
    fields.forEach(field => {
      field.addEventListener('blur', () => validate(field));
      field.addEventListener('input', () => {
        if (field.getAttribute('aria-invalid') === 'true') validate(field);
        status.textContent = '';
      });
    });
  }
}
