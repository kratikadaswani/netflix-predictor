from django import forms

class BingeForm(forms.Form):
    LANGUAGE_CHOICES = [
        ('', 'Any'),
       
        ('English', 'English'),
    ]
    GENRE_CHOICES = [
        ('', 'Any'),
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Horror', 'Horror'),
    ]

    language = forms.ChoiceField(choices=LANGUAGE_CHOICES, required=False)
    genre = forms.ChoiceField(choices=GENRE_CHOICES, required=False)
    # available_hours = forms.IntegerField(required=False)
    release_year_from = forms.IntegerField(required=False)
    release_year_to = forms.IntegerField(required=False)
