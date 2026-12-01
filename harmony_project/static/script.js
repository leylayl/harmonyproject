// Ждем, пока вся страница загрузится
document.addEventListener("DOMContentLoaded", function() {
    
    // 1. Плавное появление страницы
    // Меняем прозрачность body с 0 на 1
    document.body.style.opacity = "1";

    // 2. Оживляем кнопку "НАЧАТЬ"
    const startButton = document.getElementById("btn-start");
    
    if (startButton) {
        startButton.addEventListener("click", function() {
            // Эффект нажатия: кнопка чуть сжимается
            this.style.transform = "scale(0.95)";
            
            // Через небольшую паузу (150 мс) возвращаем форму и выполняем действие
            setTimeout(() => {
                this.style.transform = "translateY(-3px)";
                // Пока мы выводим сообщение, но позже здесь будет переход на 2-ю страницу
                alert("Дышите глубоко... Мы начинаем путь к гармонии!");
            }, 150);
        });
    }
});
document.addEventListener("DOMContentLoaded", function() {
    document.body.style.opacity = "1";

    const startButton = document.getElementById("btn-start");

    if (startButton) {
        startButton.addEventListener("click", function() {
            this.style.transform = "scale(0.95)";

            setTimeout(() => {
                this.style.transform = "translateY(-3px)";
                window.location.href = "/second";
            }, 150);
        });
    }
});