window.addEventListener('DOMContentLoaded', () => {
    const tbody = document.querySelector('tbody');
    let orders = JSON.parse(localStorage.getItem('orders')) || [];

    orders.forEach((order, index) => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${index+1}</td>
            <td>${order.product}</td>
            <td>${order.name}</td>
            <td>${order.phone}</td>
            <td>${order.address}</td>
            <td>${order.quantity}</td>
            <td><span class="status ${order.status.toLowerCase()}">${order.status}</span></td>
            <td>${order.date}</td>
        `;
        tbody.appendChild(tr);
    });
});
