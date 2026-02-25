from django import forms

from .models import Responsible, Task


class AddTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('name', 'description', 'priority', 'responsible')

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if Task.objects.filter(name__iexact=name).exists():
            raise forms.ValidationError('Ya existe una tarea con este nombre.')
        return name


class EditTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('name', 'description', 'priority', 'responsible')

    def clean_name(self):
        name = self.cleaned_data.get('name')
        # Excluir la tarea actual que se está editando
        if Task.objects.filter(name__iexact=name).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Ya existe una tarea con este nombre.')
        return name


class ResponsibleForm(forms.ModelForm):
    class Meta:
        model = Responsible
        fields = ('name', 'email')
