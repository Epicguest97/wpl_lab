from django import forms

class CaptchaForm(forms.Form):
    user_captcha = forms.CharField(
        max_length=6,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter captcha here',
            'autocomplete': 'off',
            'style': 'width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 5px; font-size: 18px; letter-spacing: 4px; text-align: center; text-transform: uppercase; box-sizing: border-box;'
        }),
        label='Enter the Captcha'
    )
