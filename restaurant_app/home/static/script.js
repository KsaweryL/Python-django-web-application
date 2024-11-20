document.addEventListener('DOMContentLoaded', () => {
    const popup = document.getElementById('popup');
    const contactButton = document.getElementById('contactButton');
    const closePopup = document.getElementById('closePopup');
    
    function showPopup() {
        popup.style.display = 'flex';
    }

    showPopup();

    if (contactButton) {
        contactButton.addEventListener('click', () => {
            popup.style.display = 'flex';
        });
    }

    if (closePopup) {
        closePopup.addEventListener('click', () => {
            popup.style.display = 'none';
        });
    }

    window.addEventListener('click', (event) => {
        if (event.target === popup) {
            popup.style.display = 'none'; 
        }
    });
});