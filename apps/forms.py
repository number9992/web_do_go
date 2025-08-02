from pyexpat import model

from django import forms
from . models import *
from django import forms

class PostForm(forms.ModelForm):
    class Meta:
        model = CustomerReview
        fields = ('rating_star', 'comment')
        widgets = {
            'rating_star': forms.Select(
                attrs={'class': 'danhgia'},
                choices=[(i, f'{i} sao') for i in range(1, 6)]
            ),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Viết bình luận...',
                'rows': 4
})
        }


