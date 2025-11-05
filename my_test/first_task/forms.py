from django import forms

class Tasksform(forms.Form):
    title = forms.CharField(max_length=200)
    description = forms.CharField(max_length=1000)
    user_id = forms.BigIntegerField
    category = forms.CharField()
    ude_date = forms.DateTimeField(null=True, blank=True)
    created_date = forms.DateTimeField(auto_now_add=True)