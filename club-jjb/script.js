// =============================================
// CHARGEMENT DES DONNÉES DEPUIS CONFIG.JS
// =============================================

function chargerConfig() {
    // Nom du club
    document.getElementById('nav-logo').textContent = CONFIG.nomClub;
    document.getElementById('hero-titre').textContent = CONFIG.nomClub;
    document.getElementById('footer-logo').textContent = CONFIG.nomClub;
    document.getElementById('hero-slogan').textContent = CONFIG.slogan;
    document.getElementById('hero-description').textContent = CONFIG.description;
    document.title = CONFIG.nomClub + " - Club de Jiu-Jitsu Brésilien";

    // Contact
    document.getElementById('contact-adresse').innerHTML = CONFIG.contact.adresse;
    document.getElementById('contact-email').textContent = CONFIG.contact.email;
    document.getElementById('contact-telephone').textContent = CONFIG.contact.telephone;
    document.getElementById('link-facebook').href = CONFIG.contact.facebook;
    document.getElementById('link-instagram').href = CONFIG.contact.instagram;

    // Footer
    const annee = new Date().getFullYear();
    document.getElementById('footer-copyright').textContent = `© ${annee} ${CONFIG.nomClub} - Tous droits réservés`;

    // Présentation / Discipline
    const disciplineGrid = document.getElementById('discipline-grid');
    disciplineGrid.innerHTML = CONFIG.presentation.map(item => `
        <div class="discipline-card">
            <div class="card-icon">${item.icone}</div>
            <h3>${item.titre}</h3>
            <p>${item.texte}</p>
        </div>
    `).join('');

    // Horaires
    const scheduleTable = document.getElementById('schedule-table');
    const horairesHTML = CONFIG.horaires.map(h => `
        <div class="schedule-row">
            <div class="schedule-cell">${h.jour}</div>
            <div class="schedule-cell">${h.cours}</div>
            <div class="schedule-cell">${h.horaire}</div>
            <div class="schedule-cell"><span class="badge ${h.niveau}">${h.niveauTexte}</span></div>
        </div>
    `).join('');
    scheduleTable.innerHTML += horairesHTML;

    // Tarifs
    const pricingGrid = document.getElementById('pricing-grid');
    pricingGrid.innerHTML = CONFIG.tarifs.map(t => `
        <div class="pricing-card ${t.populaire ? 'featured' : ''}">
            ${t.populaire ? '<div class="featured-badge">Populaire</div>' : ''}
            <h3>${t.nom}</h3>
            <div class="price">${t.prix}€</div>
            <p class="price-period">${t.periode}</p>
            <ul>
                ${t.avantages.map(a => `<li>${a}</li>`).join('')}
            </ul>
            <a href="#contact" class="${t.populaire ? 'btn-primary' : 'btn-secondary'}">${t.prix === '0' ? 'Réserver' : "S'inscrire"}</a>
        </div>
    `).join('');
}

// Charger la config au démarrage
document.addEventListener('DOMContentLoaded', chargerConfig);

// =============================================
// INTERACTIONS
// =============================================

// Menu burger pour mobile
const burger = document.querySelector('.burger');
const navLinks = document.querySelector('.nav-links');

burger.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    burger.classList.toggle('active');
});

// Fermer le menu au clic sur un lien
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
        navLinks.classList.remove('active');
        burger.classList.remove('active');
    });
});

// Navbar scroll effect
const navbar = document.querySelector('.navbar');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(26, 26, 46, 0.98)';
        navbar.style.padding = '15px 50px';
    } else {
        navbar.style.background = 'rgba(26, 26, 46, 0.95)';
        navbar.style.padding = '20px 50px';
    }
});

// Animation au scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Appliquer l'animation aux sections
document.querySelectorAll('section').forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(30px)';
    section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(section);
});

// Hero toujours visible
document.querySelector('.hero').style.opacity = '1';
document.querySelector('.hero').style.transform = 'translateY(0)';

// Gestion du formulaire
const form = document.querySelector('.contact-form');
form.addEventListener('submit', (e) => {
    e.preventDefault();
    alert('Merci pour votre message ! Nous vous recontacterons rapidement.');
    form.reset();
});

// Smooth scroll pour les ancres
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            const offsetTop = target.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});
