from django import forms
from .models import Uy


class UyForm(forms.ModelForm):
    class Meta:
        model = Uy
        fields = [
            'sarlavha', 'turi', 'tuman', 'manzil',
            'xonalar_soni', 'maydon', 'narx', 'rasm', 'tavsif',
        ]
        labels = {
            'sarlavha': "E'lon sarlavhasi",
            'turi': 'Turi',
            'tuman': 'Tuman',
            'manzil': 'Manzil',
            'xonalar_soni': 'Xonalar soni',
            'maydon': 'Maydon (m²)',
            'narx': "Narx (so'm)",
            'rasm': 'Rasm',
            'tavsif': "Qo'shimcha ma'lumot",
        }