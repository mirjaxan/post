document.getElementById('orderForm').addEventListener('submit', function(e){
    e.preventDefault();

    const order = {
        product: "Elegant Watch", // bu product nomi
        name: document.getElementById('name').value,
        phone: document.getElementById('phone').value,
        address: document.getElementById('address').value,
        quantity: document.getElementById('quantity').value,
        date: new Date().toLocaleString(),
        status: "Pending"
    };

    // oldingi buyurtmalarni olish
    let orders = JSON.parse(localStorage.getItem('orders')) || [];

    // yangi order qo‘shish
    orders.push(order);
    localStorage.setItem('orders', JSON.stringify(orders));

    alert("Buyurtmangiz qabul qilindi!");
    this.reset();
});
