from django import forms

class UserForm(forms.Form):
    #first_name = forms.CharField()
    first_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Олег', 'pattern': "[А-Яа-яЁё]{1,}",'title': "Пример: Валерия, Сергей, Ольга", 'class': 'form1style','id': 'name1'}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Поварёшкин', 'pattern': "[А-Яа-яЁё]{1,}", 'title': "Пример: Макарова, Разумовский", 'class': 'form1style','id': 'lname1'}))
    age = forms.IntegerField(widget=forms.TextInput(attrs={'type': 'number', 'placeholder': '30', 'max': "120", 'min': "12", 'title': "Пример: 12, 30, 50",  'class': 'form1style','id': 'age1'}))
    password = forms.CharField(widget=forms.TextInput(attrs={'type': 'password', 'placeholder': 'Минимальная длина - 8', 'pattern': ".{8,15}",'title': "Мнимальная длина пароля символов - 8 символов, максимальная - 15. Пример: AB34#qsB",  'class': 'form1style','id': 'pas1'}))
    email = forms.EmailField(widget=forms.TextInput(attrs={'type': 'email', 'placeholder': 'volkov@gmail.com', 'title': "Пожалуйста, введите действительную почту", 'class': 'form1style','id': 'email1'}))
    message = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Ваше сообщение', 'pattern': "[А-Яа-яЁё]{1,}",'class': 'form1style','id': 'messagestyle'}))
