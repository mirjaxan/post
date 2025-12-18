from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Product, Order
from .forms import ProductForm, OrderForm

class ProductListView(View):
    def get(self, request):
        products = Product.objects.filter(is_active=True)
        return render(request, 'index.html', {'products': products})

class ProductDetailView(View):
    def get(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        order_form = OrderForm()
        return render(request, 'detail.html', {'product': product, 'order_form': order_form})

    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        order_form = OrderForm(request.POST)
        if order_form.is_valid():
            order = order_form.save(commit=False)
            order.product = product
            order.save()
            return redirect('product_detail', slug=slug)
        return render(request, 'detail.html', {'product': product, 'order_form': order_form})

class ProductCreateView(View):
    def get(self, request):
        form = ProductForm()
        return render(request, 'detail.html', {'form': form, 'create': True})

    def post(self, request):
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            return redirect('product_detail', slug=product.slug)
        return render(request, 'detail.html', {'form': form, 'create': True})

class ProductUpdateView(View):
    def get(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        form = ProductForm(instance=product)
        return render(request, 'detail.html', {'form': form, 'update': True, 'product': product})

    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            return redirect('product_detail', slug=product.slug)
        return render(request, 'detail.html', {'form': form, 'update': True, 'product': product})

class ProductDeleteView(View):
    def post(self, request, slug):
        product = get_object_or_404(Product, slug=slug)
        product.delete()
        return redirect('product_list')



def admin_panel(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'admin.html', {'orders': orders})

def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == "POST":
        order.status = request.POST.get('status', order.status)
        order.save()
    return redirect('admin_panel')