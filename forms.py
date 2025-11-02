from django import forms
from .models import NozzleRejection

class NozzleRejectionForm(forms.ModelForm):
    class Meta:
        model = NozzleRejection
        fields = [
            'inspection_no', 'shift', 'qty_check',
            'laser_cut', 'laser_overlap', 'laser_missing', 'rust', 'damage'
        ]
        widgets = {
            'inspection_no': forms.TextInput(attrs={'class': 'form-control'}),
            'shift': forms.Select(attrs={'class': 'form-select'}),
            'qty_check': forms.NumberInput(attrs={'class': 'form-control'}),
            'laser_cut': forms.NumberInput(attrs={'class': 'form-control'}),
            'laser_overlap': forms.NumberInput(attrs={'class': 'form-control'}),
            'laser_missing': forms.NumberInput(attrs={'class': 'form-control'}),
            'rust': forms.NumberInput(attrs={'class': 'form-control'}),
            'damage': forms.NumberInput(attrs={'class': 'form-control'}),
        }
