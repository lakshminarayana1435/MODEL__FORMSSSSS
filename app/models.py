
from django import forms
from app.models import *
class TopicForm(forms.Form):
    topicname=forms.CharField(max_length=100)



class WebpageForm(forms.Form):
    topicname=forms.ModelChoiceField(queryset=Topic.objects.all(),widget=forms.RadioSelect)
    name=forms.CharField(max_length=100)
    url=forms.URLField()





#ModelForms
class TopicMF(forms.ModelForm):
    class Meta:
        model = Topic
        fields ='__all__'

#


class WebpageMF(forms.ModelForm):
    class Meta:
        model = Webpage
        fields = '__all__'
        fields=['topic_name','name']
        exclude=['email']
        widgets={'name':forms.Textarea,'url':forms.PasswordInput}
        help_texts={'name':'Name should have 5 chars'}


'''
class AccessMF(forms.ModelForm):
    class Meta:
        model= AccessRecord
        fields ='__all__'   
        ''' 