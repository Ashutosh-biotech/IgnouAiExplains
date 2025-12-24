/* IGNOU Notes Hub - Main JavaScript */

document.addEventListener('DOMContentLoaded', function () {
    // Mobile navigation toggle (future enhancement)

    // Smooth scroll for anchor links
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

    // Auto-hide alerts after 5 seconds
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });

    // Add transition styles to alerts
    document.querySelectorAll('.alert').forEach(alert => {
        alert.style.transition = 'opacity 0.3s, transform 0.3s';
    });
});
