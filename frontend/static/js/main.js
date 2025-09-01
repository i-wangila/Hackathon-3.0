// Main JavaScript for Wellness Check

// Global error handler
window.addEventListener('error', function(e) {
    console.error('JavaScript Error:', e.error);
    console.error('Error details:', {
        message: e.message,
        filename: e.filename,
        lineno: e.lineno,
        colno: e.colno
    });
});

// Intersection Observer for section animations
document.addEventListener('DOMContentLoaded', function() {
    console.log('Wellness Check - Frontend initialized');
    
    // Section animations
    const sections = document.querySelectorAll('.section');
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const sectionObserver = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, observerOptions);

    sections.forEach(section => {
        sectionObserver.observe(section);
    });

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Navbar scroll effect
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 100) {
                navbar.classList.add('navbar-scrolled');
            } else {
                navbar.classList.remove('navbar-scrolled');
            }
        });
    }

    // Form validation enhancement
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;

            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                }
            });

            if (!isValid) {
                e.preventDefault();
                showAlert('Please fill in all required fields.', 'danger');
            }
        });
    });

    // Phone number formatting for Kenyan numbers
    const phoneInputs = document.querySelectorAll('input[type="tel"]');
    phoneInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.startsWith('254')) {
                value = '+' + value;
            } else if (value.startsWith('0')) {
                value = '+254' + value.substring(1);
            } else if (value.length > 0 && !value.startsWith('+')) {
                value = '+254' + value;
            }
            e.target.value = value;
        });
    });

    // Initialize tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }

    // Initialize popovers if Bootstrap is available
    if (typeof bootstrap !== 'undefined' && bootstrap.Popover) {
        const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
        popoverTriggerList.map(function (popoverTriggerEl) {
            return new bootstrap.Popover(popoverTriggerEl);
        });
    }

    console.log('Frontend initialization complete');
});

// Utility functions
function showAlert(message, type = 'info') {
    const alertContainer = document.querySelector('.container.mt-3') || document.querySelector('main');
    if (alertContainer) {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        `;
        alertContainer.insertBefore(alertDiv, alertContainer.firstChild);

        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    }
}

function formatCurrency(amount, currency = 'KES') {
    return `${currency} ${amount.toLocaleString()}`;
}

function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function showLoading(element) {
    if (element) {
        element.innerHTML = '<div class="loading-spinner mx-auto"></div>';
        element.disabled = true;
    }
}

function hideLoading(element, originalText) {
    if (element) {
        element.innerHTML = originalText;
        element.disabled = false;
    }
}

// Payment integration placeholder
function initializePayment(amount, description) {
    // This would integrate with Intasend API
    console.log('Payment initialization:', { amount, description });
    
    // For demo purposes, show a success message
    showAlert('Payment integration with Intasend would be implemented here. This is a demo.', 'info');
}

// Mobile menu enhancement
function toggleMobileMenu() {
    const navbarCollapse = document.querySelector('.navbar-collapse');
    if (navbarCollapse) {
        navbarCollapse.classList.toggle('show');
    }
}

// Search functionality placeholder
function searchServices(query) {
    // This would implement search functionality
    console.log('Searching for:', query);
    
    // For demo purposes, show results
    const results = [
        'Individual Therapy',
        'Family Counseling',
        'Couples Therapy',
        'Group Sessions',
        'Wellness Coaching'
    ].filter(service => 
        service.toLowerCase().includes(query.toLowerCase())
    );
    
    console.log('Search results:', results);
    return results;
}

// Accessibility enhancements
function increaseFontSize() {
    const body = document.body;
    const currentSize = parseInt(window.getComputedStyle(body).fontSize);
    body.style.fontSize = (currentSize + 2) + 'px';
}

function decreaseFontSize() {
    const body = document.body;
    const currentSize = parseInt(window.getComputedStyle(body).fontSize);
    body.style.fontSize = (currentSize - 2) + 'px';
}

function toggleHighContrast() {
    document.body.classList.toggle('high-contrast');
}

// Form enhancement functions
function validateForm(formElement) {
    const inputs = formElement.querySelectorAll('input, textarea, select');
    let isValid = true;
    
    inputs.forEach(input => {
        if (input.hasAttribute('required') && !input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

function resetForm(formElement) {
    formElement.reset();
    const inputs = formElement.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
        input.classList.remove('is-invalid', 'is-valid');
    });
}

// Export functions for use in other scripts
window.WellnessCheck = {
    showAlert,
    formatCurrency,
    validateEmail,
    showLoading,
    hideLoading,
    initializePayment,
    searchServices,
    increaseFontSize,
    decreaseFontSize,
    toggleHighContrast,
    validateForm,
    resetForm
};

// Console welcome message
console.log(`
🌟 Welcome to Wellness Check! 🇰🇪

Frontend features loaded:
✅ Responsive design
✅ Form validation
✅ Accessibility features
✅ Payment integration (placeholder)
✅ Search functionality
✅ Mobile menu support

For support or questions, check the documentation.
`);
