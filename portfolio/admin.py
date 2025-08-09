from django.contrib import admin
from .models import Blog, Team, Contact, Category, Sponsor
# Portfolio, PortfolioCategory agar kerak bo‘lsa qo‘shiladi

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name',)
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email")

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'category')
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

# Agar Portfolio va PortfolioCategory modellari mavjud bo‘lsa, ularni ham ro‘yxatdan o‘tkazing:
# @admin.register(Portfolio)
# class PortfolioAdmin(admin.ModelAdmin):
#     list_display = ("title", "category", "date")

# @admin.register(PortfolioCategory)
# class PortfolioCategoryAdmin(admin.ModelAdmin):
#     list_display = ("name",)



@admin.register(Sponsor)
class SponsorAdmin(admin.ModelAdmin):
    list_display = ('name', 'website')