from django import forms
class inputform(forms.Form):
    input1=forms.CharField(max_length=10,label="Enter USN")
    input2=forms.DateField(label="Date of Activation")