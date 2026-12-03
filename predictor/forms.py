from django import forms

class ImageUploadForm(forms.Form):
    image = forms.ImageField()


class URLForm(forms.Form):

    url = forms.URLField(
        label="News URL"
    )