document.addEventListener('DOMContentLoaded', () => {
    // 1. Логика мобильного меню
    const burger = document.querySelector('.burger-menu');
    const nav = document.querySelector('.nav-menu');

    burger.addEventListener('click', () => {
        nav.classList.toggle('active');
    });

    // 2. Обработка формы поиска
    const searchForm = document.getElementById('searchForm');

    searchForm.addEventListener('submit', (e) => {
        e.preventDefault(); // Чтобы страница не перезагружалась
        const input = searchForm.querySelector('input');

        if (input.value.trim() !== "") {
            alert(`Поиск по запросу: "${input.value}"\n(Здесь будет переход на страницу выдачи)`);
            input.value = ''; // Очистить поле
        } else {
            // Эффект тряски или красной рамки, если пусто
            input.style.border = "1px solid red";
            setTimeout(() => input.style.border = "1px solid #eee", 2000);
        }
    });

    // 3. Активное состояние ссылок (просто для визуализации клика)
    const links = document.querySelectorAll('.nav-link');

    links.forEach(link => {
        link.addEventListener('click', function () {
            // Удаляем класс active у всех
            links.forEach(l => l.classList.remove('active'));
            // Добавляем нажатой
            this.classList.add('active');
        });
    });
});