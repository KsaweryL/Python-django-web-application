document.addEventListener('DOMContentLoaded', () => {
    const popup = document.getElementById('popup');
    const contactButtons = document.querySelectorAll('.contactButton'); // Target both buttons using class
    const closePopup = document.getElementById('closePopup');
    
    function showPopup() {
        if (popup) {
            popup.style.display = 'flex'; 
        }
    }

    function hidePopup() {
        if (popup) {
            popup.style.display = 'none';
        }
    }

    // Loop through all buttons with class 'contactButton' and add event listener
    contactButtons.forEach(button => {
        button.addEventListener('click', (event) => {
            event.preventDefault();
            event.stopPropagation();
            showPopup();
        });
    });

    if (closePopup) {
        closePopup.addEventListener('click', (event) => {
            event.stopPropagation();
            hidePopup();
        });
    }

    window.addEventListener('click', (event) => {
        if (popup && event.target === popup) {
            hidePopup();
        }
    });
});
