/*document.addEventListener('DOMContentLoaded', () => {
    const categoryLinks = document.querySelectorAll('.menu-nav li');
    const menuItemsContainer = document.querySelector('.menu-items');

    categoryLinks.forEach(link => {
        link.addEventListener('click', () => {
            // Remove 'active' class from all and add to the clicked one
            categoryLinks.forEach(item => item.classList.remove('active'));
            link.classList.add('active');

            // Fetch category ID from data attribute
            const categoryId = link.dataset.categoryId;

            // Fetch dishes dynamically via AJAX
            fetch(`/menu/category/${categoryId}/`)
                .then(response => response.json())
                .then(data => {
                    // Clear the container
                    menuItemsContainer.innerHTML = '';

                    // Populate with new data
                    data.forEach(meal => {
                        menuItemsContainer.innerHTML += `
                            <div class="menu-item">
                                <div class="menu-item-title">
                                    <h3>${meal.name}</h3>
                                    <span>${meal.price} zł</span>
                                </div>
                                <div class="menu-item-description">
                                    <p>${meal.description}</p>
                                </div>
                            </div>
                        `;
                    });
                });
        });
    });
});*/
