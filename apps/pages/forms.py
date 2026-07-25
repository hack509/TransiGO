from django import forms


class ContactForm(forms.Form):
    SUBJECT_CHOICES = [
        ('general', 'Question générale'),
        ('support', 'Support client'),
        ('driver', 'Devenir chauffeur'),
        ('partnership', 'Partenariat'),
    ]

    full_name = forms.CharField(
        label='Nom complet',
        max_length=120,
        widget=forms.TextInput(attrs={'placeholder': 'Votre nom', 'class': 'form-input'}),
    )
    email = forms.EmailField(
        label='Adresse e-mail',
        widget=forms.EmailInput(attrs={'placeholder': 'vous@exemple.com', 'class': 'form-input'}),
    )
    subject = forms.ChoiceField(
        label='Sujet',
        choices=SUBJECT_CHOICES,
        widget=forms.Select(attrs={'class': 'form-input'}),
    )
    message = forms.CharField(
        label='Message',
        widget=forms.Textarea(
            attrs={'rows': 5, 'placeholder': 'Comment pouvons-nous vous aider ?', 'class': 'form-input'}
        ),
    )
