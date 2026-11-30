'use strict';

const whatsappNumber = '5583988511026';
const quoteDialog = document.querySelector('#quote-dialog');
const imageDialog = document.querySelector('#image-dialog');
const menuToggle = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
let quoteTrigger;

function closeMenu() {
  navigation.classList.remove('open');
  menuToggle.setAttribute('aria-expanded', 'false');
  menuToggle.setAttribute('aria-label', 'Abrir menu');
}

menuToggle.addEventListener('click', () => {
  const isOpen = navigation.classList.toggle('open');
  menuToggle.setAttribute('aria-expanded', String(isOpen));
  menuToggle.setAttribute('aria-label', isOpen ? 'Fechar menu' : 'Abrir menu');
});
navigation.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => { if (event.key === 'Escape') closeMenu(); });

function openDialog(dialog) {
  dialog.showModal();
  document.body.classList.add('modal-open');
}

document.querySelectorAll('[data-quote]').forEach(button => {
  button.addEventListener('click', () => {
    quoteTrigger = button;
    if (imageDialog.open) {
      document.querySelector('#finish').value = 'Ainda quero conhecer as opções';
      const title = document.querySelector('#image-title').textContent;
      if (title.includes('amadeirada')) document.querySelector('#finish').value = 'Amadeirado';
      else if (title.includes('vidro')) document.querySelector('#finish').value = 'Composição com vidro';
      else if (title.includes('branca')) document.querySelector('#finish').value = 'Branco';
      else if (title.includes('grafite')) document.querySelector('#finish').value = 'Grafite / preto';
      imageDialog.close();
    }
    openDialog(quoteDialog);
  });
});

document.querySelectorAll('dialog').forEach(dialog => {
  dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    const bounds = dialog.getBoundingClientRect();
    if (event.target === dialog && (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom)) dialog.close();
  });
  dialog.addEventListener('close', () => {
    if (!document.querySelector('dialog[open]')) document.body.classList.remove('modal-open');
  });
});

document.querySelectorAll('[data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelectorAll('[data-filter]').forEach(filter => {
      const active = filter === button;
      filter.classList.toggle('active', active);
      filter.setAttribute('aria-pressed', String(active));
    });
    let count = 0;
    document.querySelectorAll('.project').forEach(project => {
      const visible = button.dataset.filter === 'all' || project.dataset.category === button.dataset.filter;
      project.hidden = !visible;
      if (visible) count++;
    });
    document.querySelector('#filter-status').textContent = `${count} modelos exibidos.`;
  });
});

document.querySelectorAll('[data-image]').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelector('#expanded-image').src = button.dataset.image;
    document.querySelector('#expanded-image').alt = button.querySelector('img').alt;
    document.querySelector('#image-title').textContent = button.dataset.title;
    openDialog(imageDialog);
  });
});

document.querySelector('#quote-form').addEventListener('submit', event => {
  event.preventDefault();
  const form = event.currentTarget;
  const city = form.elements.city.value.trim();
  if (!city) {
    form.elements.city.setCustomValidity('Informe a cidade da obra.');
    form.elements.city.reportValidity();
    return;
  }
  form.elements.city.setCustomValidity('');
  const width = form.elements.width.value;
  const height = form.elements.height.value;
  const measurement = value => value ? `${value.replace('.', ',')} m` : 'a definir';
  const message = [
    'Olá, Mega Portas! Gostaria de um orçamento para uma porta em ACM sob medida.',
    '',
    `Cidade da obra: ${city}`,
    `Largura aproximada: ${measurement(width)}`,
    `Altura aproximada: ${measurement(height)}`,
    `Acabamento: ${form.elements.finish.value}`,
    '',
    'Podemos conversar sobre o meu projeto?'
  ].join('\n');
  // A navegação é iniciada pelo visitante; o envio da mensagem acontece no WhatsApp.
  const link = document.createElement('a');
  link.href = `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(message)}`;
  link.target = '_blank';
  link.rel = 'noopener noreferrer';
  document.body.append(link);
  link.click();
  link.remove();
  quoteDialog.close();
  if (quoteTrigger?.isConnected && !quoteTrigger.closest('dialog')) quoteTrigger.focus();
});
document.querySelector('#city').addEventListener('input', event => event.target.setCustomValidity(''));
document.querySelector('#year').textContent = new Date().getFullYear();
