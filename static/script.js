
// Smooth scrolling for navigation
document.querySelectorAll('.menu').forEach(link => {
    link.addEventListener('click', function(event) {
        const target = document.querySelector(this.getAttribute('href'));

        if (target) {
            event.preventDefault();
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Validate form inputs
const form = document.querySelector('form');

if (form) {
    form.addEventListener('submit', function(event) {

        const inputs = form.querySelectorAll('input[type="number"]');

        for (const input of inputs) {

            const value = Number(input.value);

            if (input.value.trim() === '' ||
                value < Number(input.min) ||
                value > Number(input.max)) {

                event.preventDefault();

                alert('Please enter valid student information.');

                input.focus();
                return;
            }
        }

        const button = form.querySelector('button');

        button.textContent = 'Analyzing Student Data...';
        button.disabled = true;
    });
}

// Highlight navigation section
document.querySelectorAll('.menu').forEach(link => {
    link.addEventListener('click', function() {
        document.querySelectorAll('.menu').forEach(item => {
            item.classList.remove('active');
        });

        this.classList.add('active');
    });
});
