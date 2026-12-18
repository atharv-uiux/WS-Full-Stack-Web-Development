// Initial dummy products (tumchya screenshot pramane)
const defaultProducts = [
    { id: 1, title: "Hphone", category: "Electronics", price: 345, quantity: 15 },
    { id: 2, title: "T-Shirt", category: "Cloths", price: 500, quantity: 20 },
    { id: 3, title: "Television", category: "Electronics", price: 123, quantity: 11 },
    { id: 4, title: "Why I Am Atheist", category: "Books", price: 200, quantity: 20 },
    { id: 5, title: "Mobile", category: "Electronics", price: 15000, quantity: 21 },
    { id: 6, title: "Headphone", category: "Electronics", price: 1200, quantity: 5 }
];
let products = JSON.parse(localStorage.getItem("products")) || defaultProducts;
let cart = JSON.parse(localStorage.getItem("cart")) || [];

function saveData() {
    localStorage.setItem("products", JSON.stringify(products));
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCartBadge();
}

function updateCartBadge() {
    const cartCountEl = document.getElementById("cartCount");
    if (cartCountEl) {
        cartCountEl.textContent = cart.length;
    }
}
const productForm = document.getElementById("productForm");
const productList = document.getElementById("productList");

if (productForm) {
    renderProducts();

    productForm.addEventListener("submit", function (e) {
        e.preventDefault();

        const title = document.getElementById("title").value.trim();
        const category = document.getElementById("category").value;
        const price = Number(document.getElementById("price").value);
        const quantity = Number(document.getElementById("quantity").value);
        const editIndex = Number(document.getElementById("editIndex").value);

        if (editIndex === -1) {
            // Add New Product
            const newProduct = {
                id: Date.now(),
                title,
                category,
                price,
                quantity
            };
            products.push(newProduct);
        } else {
            products[editIndex].title = title;
            products[editIndex].category = category;
            products[editIndex].price = price;
            products[editIndex].quantity = quantity;
            document.getElementById("editIndex").value = -1;
            document.getElementById("submitBtn").textContent = "Add New Product";
            document.getElementById("formHeading").textContent = "Add New Product";
        }
        saveData();
        productForm.reset();
        renderProducts();
    });
    document.getElementById("clearBtn").addEventListener("click", function () {
        productForm.reset();
        document.getElementById("editIndex").value = -1;
        document.getElementById("submitBtn").textContent = "Add New Product";
        document.getElementById("formHeading").textContent = "Add New Product";
    });
}
function renderProducts() {
    if (!productList) return;
    productList.innerHTML = "";

    products.forEach((product, index) => {
        const col = document.createElement("div");
        col.className = "col-md-4";
        col.innerHTML = `
            <div class="card product-card p-3 shadow-sm h-100">
                <h5 class="fw-bold mb-1">${product.title} (${product.quantity})</h5>
                <div><span class="category-badge">${product.category}</span></div>
                <p class="mb-3">Price : ₹ ${product.price}</p>
                <div class="d-flex gap-2">
                    <button class="btn btn-success btn-sm" onclick="editProduct(${index})">Edit</button>
                    <button class="btn btn-danger btn-sm" onclick="deleteProduct(${index})">Delete</button>
                    <button class="btn btn-primary btn-sm" onclick="addToCart(${index})">Add to Cart</button>
                </div>
            </div>
        `;
        productList.appendChild(col);
    });
}
function editProduct(index) {
    const p = products[index];
    document.getElementById("title").value = p.title;
    document.getElementById("category").value = p.category;
    document.getElementById("price").value = p.price;
    document.getElementById("quantity").value = p.quantity;
    document.getElementById("editIndex").value = index;
    document.getElementById("submitBtn").textContent = "Update Product";
    document.getElementById("formHeading").textContent = "Edit Product";
    window.scrollTo({ top: 0, behavior: "smooth" });
}
function deleteProduct(index) {
    if (confirm("Are you sure you want to delete this product?")) {
        products.splice(index, 1);
        saveData();
        renderProducts();
    }
}
function addToCart(index) {
    const product = products[index];
    const existingItem = cart.find(item => item.id === product.id);

    if (existingItem) {
        existingItem.cartQty += 1;
    } else {
        cart.push({
            id: product.id,
            title: product.title,
            price: product.price,
            cartQty: 1
        });
    }

    saveData();
    alert(`${product.title} added to cart!`);
}
const cartTableBody = document.getElementById("cartTableBody");
if (cartTableBody) {
    renderCart();
}
function renderCart() {
    if (!cartTableBody) return;
    cartTableBody.innerHTML = "";
    let totalAll = 0;
    cart.forEach((item, index) => {
        const amount = item.price * item.cartQty;
        totalAll += amount;
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td class="fw-bold">${index + 1}</td>
            <td class="fw-bold">${item.title}</td>
            <td class="fw-bold">${item.price}</td>
            <td>
                <div class="d-flex align-items-center gap-2">
                    <button class="qty-btn" onclick="changeQty(${index}, -1)">-</button>
                    <span class="fw-bold">${item.cartQty}</span>
                    <button class="qty-btn" onclick="changeQty(${index}, 1)">+</button>
                </div>
            </td>
            <td class="fw-bold">${amount}</td>
            <td>
                <button class="btn btn-light btn-sm border border-dark" onclick="removeFromCart(${index})">Remove</button>
            </td>
        `;
        cartTableBody.appendChild(tr);
    });

    // 5% Discount Calculation (1713 * 0.05 = 85.65)
    const discount = totalAll * 0.05;
    const finalAmount = totalAll - discount;

    document.getElementById("totalPrice").textContent = totalAll;
    document.getElementById("discountAmount").textContent = discount.toFixed(2);
    document.getElementById("finalAmount").textContent = finalAmount.toFixed(2);
}

function changeQty(index, delta) {
    cart[index].cartQty += delta;
    if (cart[index].cartQty <= 0) {
        cart.splice(index, 1);
    }
    saveData();
    renderCart();
}

function removeFromCart(index) {
    cart.splice(index, 1);
    saveData();
    renderCart();
}
updateCartBadge();