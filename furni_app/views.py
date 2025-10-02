from django.shortcuts import render
from django.http import HttpResponse

from furni_app.models import Modern, Explore, Choose, Help, Popular, Testimonial, BlogPost, Shop, Team, Item, Product, \
    About


# Create your views here.
def index(request):
    modern = Modern.objects.all()
    explore = Explore.objects.all()
    choose = Choose.objects.all()
    help = Help.objects.all()
    popular = Popular.objects.all()
    testimonial = Testimonial.objects.all()
    blog = BlogPost.objects.all()
    dic = {
        'modern': modern,
        'explore': explore,
        'choose': choose,
        'help': help,
        'popular': popular,
        'testimonial': testimonial,
        'blog': blog,
        'title': 'Home',
    }
    return render(request, "index.html", context=dic)


def shop(request):
    shop = Shop.objects.all()
    dic = {
        'shop': shop,
        'title': 'Shop',
    }
    return render(request, "shop.html", context=dic)


def shop_detail(request, id):
    shop = Shop.objects.all()
    shop_detail = Shop.objects.get(id=id)
    dic = {
        'shop': shop,
        'shop_detail': shop_detail,
        'title': 'Shop',
    }
    return render(request, "shop_detail.html", context=dic)


def about(request):
    testimonial = Testimonial.objects.all()
    choose = Choose.objects.all()
    team = Team.objects.all()
    about = About.objects.all()
    dic = {
        'team': team,
        'testimonial': testimonial,
        'choose': choose,
        'about': about,
        'title': 'About',
    }
    return render(request, "about.html", context=dic)


def about_detail(request, id):
    team = Team.objects.all()
    about = About.objects.all()
    team_detail = Team.objects.get(id=id)
    dic = {
        'team': team,
        'team_detail': team_detail,
        'about': about,
        'title': 'Team',
    }
    return render(request, "about_detail.html", context=dic)


def service(request):
    explore = Explore.objects.all()
    choose = Choose.objects.all()
    about = About.objects.all()
    dic = {
        'explore': explore,
        'choose': choose,
        'about': about,
        'title': 'Service',
    }
    return render(request, "service.html", context=dic)


def blog(request):
    testimonial = Testimonial.objects.all()
    item = Item.objects.all()
    about = About.objects.all()
    dic = {
        'item': item,
        'testimonial': testimonial,
        'about': about,
        'title': 'Blog',
    }
    return render(request, "blog.html", context=dic)


def blog_detail(request, id):
    testimonial = Testimonial.objects.all()
    item = Item.objects.all()
    item_detail = Item.objects.get(id=id)
    about = About.objects.all()
    dic = {
        'item': item,
        'item_detail': item_detail,
        'testimonial': testimonial,
        'about': about,
        'title': 'Blog',
    }
    return render(request, "blog_detail.html", context=dic)


def contact(request):
    about = About.objects.all()
    dic = {
        'about': about,
        'title': 'Contact',
    }
    return render(request, "contact.html", context=dic)


def cart(request):
    product = Product.objects.all()
    dic = {
        'product': product,
        'title': 'Cart',
    }
    return render(request, "cart.html", context=dic)


def checkout(request):
    return render(request, "checkout.html")


def thankyou(request):
    return render(request, "thankyou.html")

def shop_detail(request, id):
    shop = Shop.objects.all()
    shop_detail = Shop.objects.get(id=id)
    dic = {
        'shop': shop,
        'shop_detail': shop_detail,
        'title': 'Shop',
    }
    return render(request, "shop_detail.html", context=dic)
