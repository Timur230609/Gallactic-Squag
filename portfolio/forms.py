from django import forms
from .models import Contact, Comment

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 3:
            raise forms.ValidationError("Ism kamida 3 ta belgidan iborat bo‘lishi kerak.")
        return name

    def clean_message(self):
        message = self.cleaned_data.get('message')
        if len(message) < 10:
            raise forms.ValidationError("Xabar kamida 10 ta belgidan iborat bo‘lishi kerak.")
        return message


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'message']

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 3:
            raise forms.ValidationError("Ism kamida 3 ta harfdan iborat bo‘lishi kerak!")
        return name
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email kiritilishi shart.")
        return email

    def clean_description(self):
        description = self.cleaned_data.get('message')
        if len(description) < 5:
            raise forms.ValidationError("Kommentariya kamida 5 ta belgidan iborat bo‘lishi kerak.")
        return description
    
    