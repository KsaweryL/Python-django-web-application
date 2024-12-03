document.addEventListener('DOMContentLoaded', () => {
    const categoryLinks = document.querySelectorAll('.menu-nav ul li');
    const menuCategories = document.querySelectorAll('.menu-category');

    categoryLinks.forEach((link, index) => {
        link.addEventListener('click', () => {
            categoryLinks.forEach(link => link.classList.remove('active'));
            link.classList.add('active');
            
            menuCategories.forEach((category, catIndex) => {
                category.style.display = catIndex === index ? 'block' : 'none';
            });
        });
    });

    menuCategories.forEach((category, index) => {
        category.style.display = index === 0 ? 'block' : 'none';
    });
});

