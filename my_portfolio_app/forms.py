from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Your name"}),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "you@example.com"}),
    )
    subject = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Subject"}),
    )
    message = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 6, "placeholder": "Write your message..."}),
    )

    def clean_message(self):
        msg = self.cleaned_data.get("message", "")
        if len(msg.strip()) < 10:
            raise forms.ValidationError("Message is too short.")
        if len(msg) > 2000:
            raise forms.ValidationError("Message is too long.")
        return msg

