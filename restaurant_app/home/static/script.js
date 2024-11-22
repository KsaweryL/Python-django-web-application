document.addEventListener('DOMContentLoaded', () => {
    const popup = document.getElementById('popup');
    const contactButton = document.getElementById('contactButton');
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

    if (window.location.pathname === '/') {
        showPopup();
    }

    if (contactButton) {
        contactButton.addEventListener('click', (event) => {
            event.preventDefault();
            event.stopPropagation();
            showPopup();
        });
    }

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
