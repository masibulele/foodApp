from django.shortcuts import render , redirect
from . import models
from .form import ItemForm
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from .models import Item
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.edit import UpdateView
from django.views.generic.edit import DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.models import User



# Create your views here.
@login_required
def index(request):
    fooditems = models.Item.objects.all()
    context = {
        'items_list':fooditems
    }

    return render(request,'foodApp/index.html', context=context)

# class list view
class IndexView(ListView):
    model = Item
    context_object_name = "items_list"
    template_name = 'foodApp/index.html'



# create details view
def details(request,id):
    currentItem =  models.Item.objects.get(pk=id)
    print(currentItem)
    context = {
        'item' : currentItem
    }
    return render(request,'foodApp/details.html', context= context)

#  class details view

class FoodDetailsView(DetailView):
    model = Item
    template_name= 'foodApp/details.html'



# create additional product

def create_item(request):
    # create blank form
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('foodApp:index')

    form = ItemForm()
    context ={
        'form':form
    }
    return render(request,'foodApp/add.html',context)
# add an additional item
class CreateItemView(CreateView):
    model = Item
    fields = ['item_name','item_desc','item_price','item_image']
    template_name = "foodApp/add.html"

    def form_valid(self, form):
        form.instance.user_name = self.request.user
        return super().form_valid(form)



def edit_item(request, id):

    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('foodApp:index')


    currentItem = models.Item.objects.get(id=id)
    form = ItemForm(instance=currentItem)
    context ={
        'form': form
    }


    return render(request, 'foodApp/edit.html',context)

# class edit item
class EditItemView(UpdateView):
    model = Item
    fields = ['item_name','item_desc','item_price','item_image']
    template_name = 'foodApp/edit.html'

    def get_queryset(self):
        return Item.objects.filter(user_name = self.request.user)


def delete_item(request, id):
    if request.method == "POST":
        currentItem = models.Item.objects.get(id=id)
        currentItem.delete()
        return redirect("foodApp:index")

    return render(request, 'foodApp/delete.html')


# class delete item

class DeleteItemView(DeleteView):
    model = Item
    success_url = reverse_lazy("foodApp:index")
    template_name = 'foodApp/delete.html'


